#!/usr/bin/env bash
#
# install.sh — install Claude skills into ~/.claude/skills so they are
# available in every Claude Code session (including ephemeral cloud sessions).
#
# Intended to be run from an environment "setup script" so it executes at the
# start of every session, in any repo. It is idempotent: re-running it refreshes
# the skills in place.
#
# Skills installed:
#   - ui-ux-pro-max   (UI/UX design intelligence)        nextlevelbuilder/ui-ux-pro-max-skill
#   - frontend-slides (animation-rich HTML presentations) zarazhangrui/frontend-slides
#
set -euo pipefail

# Pin upstream to known-good commits for reproducibility. Bump these to update.
UIUX_REPO="https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git"
UIUX_SHA="b7e3af80f6e331f6fb456667b82b12cade7c9d35"
SLIDES_REPO="https://github.com/zarazhangrui/frontend-slides.git"
SLIDES_SHA="c28690100a289d979e5e032b44771a7c28a86e40"

SKILLS_DIR="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

log() { printf '\033[1;36m[install-skills]\033[0m %s\n' "$*"; }

clone_at() { # repo sha dest
  git clone --quiet "$1" "$3"
  git -C "$3" checkout --quiet "$2"
}

mkdir -p "$SKILLS_DIR"

# --- ui-ux-pro-max ----------------------------------------------------------
log "Fetching ui-ux-pro-max @ ${UIUX_SHA:0:7}"
clone_at "$UIUX_REPO" "$UIUX_SHA" "$WORK/uiux"
rm -rf "$SKILLS_DIR/ui-ux-pro-max"
cp -r "$WORK/uiux/.claude/skills/ui-ux-pro-max" "$SKILLS_DIR/ui-ux-pro-max"
# Upstream ships data/ and scripts/ as symlinks into src/; replace with real files.
rm -f "$SKILLS_DIR/ui-ux-pro-max/data" "$SKILLS_DIR/ui-ux-pro-max/scripts"
cp -r "$WORK/uiux/src/ui-ux-pro-max/data"    "$SKILLS_DIR/ui-ux-pro-max/data"
cp -r "$WORK/uiux/src/ui-ux-pro-max/scripts" "$SKILLS_DIR/ui-ux-pro-max/scripts"
[ -d "$WORK/uiux/src/ui-ux-pro-max/templates" ] && \
  cp -r "$WORK/uiux/src/ui-ux-pro-max/templates" "$SKILLS_DIR/ui-ux-pro-max/templates" || true

# --- frontend-slides --------------------------------------------------------
log "Fetching frontend-slides @ ${SLIDES_SHA:0:7}"
clone_at "$SLIDES_REPO" "$SLIDES_SHA" "$WORK/slides"
rm -rf "$SKILLS_DIR/frontend-slides"
cp -r "$WORK/slides/plugins/frontend-slides/skills/frontend-slides" "$SKILLS_DIR/frontend-slides"
chmod +x "$SKILLS_DIR/frontend-slides/scripts/"*.sh 2>/dev/null || true

# --- vendored skills (authored in this repo under skills/) -------------------
if [ -d "$SCRIPT_DIR/skills" ]; then
  for src in "$SCRIPT_DIR/skills/"*/; do
    [ -f "${src}SKILL.md" ] || continue
    name="$(basename "$src")"
    log "Installing vendored skill: $name"
    rm -rf "$SKILLS_DIR/$name"
    cp -r "$src" "$SKILLS_DIR/$name"
  done
fi

log "Installed into $SKILLS_DIR:"
for s in ui-ux-pro-max frontend-slides pitch-deck; do
  if [ -f "$SKILLS_DIR/$s/SKILL.md" ]; then
    printf '  \033[1;32m✓\033[0m %s\n' "$s"
  else
    printf '  \033[1;31m✗\033[0m %s (missing SKILL.md)\n' "$s"
  fi
done
