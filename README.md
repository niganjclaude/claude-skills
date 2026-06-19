# claude-skills

Personal Claude Code skills, installed into `~/.claude/skills` so they're
available in **every session and every repo** — including ephemeral cloud
sessions where the home directory is wiped each time.

## Skills

| Skill | What it does | Upstream |
|-------|--------------|----------|
| `ui-ux-pro-max` | UI/UX design intelligence: 50+ styles, 161 color palettes, 57 font pairings, UX guidelines, charts across 10 stacks. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| `frontend-slides` | Zero-dependency, animation-rich HTML presentations; convert PPT/PPTX to web. | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) |
| `pitch-deck` | Orchestration skill: turns a short brief into a stunning proposal/pitch deck for UX/UI, web dev, CMS maintenance & hosting. Calls `ui-ux-pro-max` (visual direction) + `frontend-slides` (generation). | vendored in this repo (`skills/pitch-deck`) |

`install.sh` clones the upstreams pinned to known-good commits and installs them
(resolving `ui-ux-pro-max`'s symlinked `data/`+`scripts/` into real files), then
installs any skills vendored in this repo's `skills/` directory (e.g. `pitch-deck`).
It is idempotent — re-running refreshes the skills in place.

## Use as an environment setup script (recommended)

In Claude Code on the web, set your environment's **setup script** to:

```bash
git clone --depth 1 https://github.com/niganjclaude/claude-skills.git /tmp/claude-skills \
  && bash /tmp/claude-skills/install.sh
```

Every new session in that environment then has both skills ready. See
<https://code.claude.com/docs/en/claude-code-on-the-web> for where to configure
setup scripts.

## Manual / local install

```bash
git clone https://github.com/niganjclaude/claude-skills.git
bash claude-skills/install.sh
# Override the target dir if needed:
CLAUDE_SKILLS_DIR=~/.claude/skills bash claude-skills/install.sh
```

## Updating

Bump `UIUX_SHA` / `SLIDES_SHA` in `install.sh` to the desired upstream commits.
