---
name: pitch-deck
description: Create stunning, seamless proposal and pitch decks for client services — UX/UI design, web development, website & CMS maintenance, and hosting. Use when the user wants to build a proposal deck, sales pitch, client proposal, scope-of-work presentation, or services quote. Gathers a short brief, derives a bespoke visual direction from the ui-ux-pro-max skill, and generates the deck with the frontend-slides skill (animation-rich, fixed 16:9 HTML). Trigger phrases: "pitch deck", "proposal deck", "client proposal", "make a proposal for", "scope of work deck", "services pitch".
---

# Pitch Deck — Proposal & Sales Decks for Client Services

An orchestration skill. It does NOT reinvent slide generation — it gathers a
proposal brief, decides the visual direction, then **calls two existing skills**:

1. **`ui-ux-pro-max`** → derive a bespoke design system (palette, font pairing,
   style) and apply accessibility/typography guardrails. Read its `SKILL.md` and
   run its `scripts/search.py`.
2. **`frontend-slides`** → generate the actual deck (animation-rich, single-file,
   fixed 1920×1080 16:9 stage). Read its `SKILL.md` and follow its phases.

The job: the user gives a little information, you produce a stunning, seamless,
flowing proposal deck.

## Service Domains This Skill Knows

This skill is tuned for an agency selling: **UX/UI Design**, **Web Development**,
**Website & CMS Maintenance**, and **Hosting** — individually or bundled. It
understands the typical buyer concerns, deliverables, and pricing shapes for each
(see Service Playbooks below).

---

## Workflow

### Phase 1 — Gather the Brief (keep it short)

Ask for everything in ONE pass. If a native structured-question UI is available,
use it; otherwise ask as one concise numbered list. If the user already pasted a
brief or notes, parse what they gave and only ask for what is genuinely missing —
never re-ask for information already provided.

Collect:

1. **Client** — name, industry/sector, and a one-line description of their business.
2. **Services proposed** — one or more of: UX/UI Design · Web Development · Website & CMS Maintenance · Hosting (or custom).
3. **Their problem / goal** — what's broken or what they want to achieve (the deck's emotional hook).
4. **Scope** — key deliverables / what's included (rough is fine; you'll structure it).
5. **Timeline** — duration or phases, if known.
6. **Pricing** — package(s) and figures, or "to be added later" / "leave a placeholder".
7. **Proof** — any case studies, metrics, testimonials, or notable clients to include.
8. **Branding** — client's or agency's brand colors / logo / vibe, if any. Logo file path if available.
9. **Density** — speaker-led (live presentation, fewer words) vs reading-first (sent as a document). Default: **reading-first** for proposals unless they're presenting live.
10. **Length** — Short (8–12) / Standard (12–18) / Detailed (18+). Default: **Standard**.

If the user is in a hurry, accept a one-paragraph brief and infer sensible
defaults for the rest, then state the assumptions you made.

### Phase 2 — Derive the Visual Direction (via `ui-ux-pro-max`)

1. Build a query from the client's industry + intent, e.g.
   `"<industry> agency proposal pitch deck professional trustworthy modern"`.
2. Run:
   ```bash
   python3 ~/.claude/skills/ui-ux-pro-max/scripts/search.py "<query>" --design-system -p "<Client> Proposal"
   ```
   Use the returned **palette**, **font pairing**, and **style** as the deck's
   design recipe. If the client has brand colors, anchor the palette to those and
   use the tool's output for accents, neutrals, and typography instead.
3. If useful, pull supporting guidance:
   ```bash
   python3 ~/.claude/skills/ui-ux-pro-max/scripts/search.py "typography color contrast" --domain ux
   ```
   Apply the non-negotiables: ≥4.5:1 text contrast, base ≥16px, line-height ~1.5,
   real fonts (never system fonts), semantic color use, `prefers-reduced-motion`.

This is what makes the deck feel designed for *this* client rather than generic.

### Phase 3 — Shape the Proposal Narrative

Use the **Proposal Deck Blueprint** below as the spine, then specialize each
scope section using the relevant **Service Playbook(s)**. Write client-centric,
benefit-led copy — lead with their outcome, not your feature list. Cut filler.

### Phase 4 — Generate the Deck (via `frontend-slides`)

Hand the narrative + the Phase 2 design recipe to `frontend-slides`:

- Read `~/.claude/skills/frontend-slides/SKILL.md` and follow its generation rules.
- **Skip frontend-slides' Phase 1 content questions** — you already gathered the
  brief here. Go to its **Phase 2 (style previews)** seeded with the ui-ux-pro-max
  palette/fonts/style, then **Phase 3 (generation)**.
- Honor the NON-NEGOTIABLE fixed 1920×1080 16:9 stage rules and include the full
  contents of `frontend-slides/viewport-base.css`.
- Apply the chosen density mode throughout.
- Embed the logo (base64) on cover and closing slides if provided.

### Phase 5 — Deliver & Offer Share/Export

Follow frontend-slides' delivery + Phase 6: open the deck, summarize (file, style,
slide count, navigation), and offer **Deploy to URL** and/or **Export to PDF**
(`scripts/deploy.sh`, `scripts/export-pdf.sh`). Proposals are usually emailed —
proactively offer the PDF.

---

## Proposal Deck Blueprint (default spine)

Adapt order/length to the brief; this is a proven flow, not a rigid template.

1. **Cover** — Client logo + "Proposal for <Client>", the headline outcome, agency name, date.
2. **The Opportunity / Challenge** — Reflect the client's problem back to them. Show you understand their world. (The hook.)
3. **Our Understanding** — Restate goals and success criteria in their words. Builds trust before selling.
4. **Proposed Approach** — The big idea / strategy in one confident statement, then 3–4 pillars.
5. **Scope of Work** — One section per service proposed (use Service Playbooks). What's included, made concrete.
6. **Process & Timeline** — Phases with milestones. A visual timeline beats a paragraph.
7. **Deliverables** — Tangible list of what they receive. Checklists / cards read well here.
8. **Why Us / Proof** — Relevant work, metrics, testimonials, logos. Credibility.
9. **Investment / Pricing** — Packages as comparison cards (Good/Better/Best or tiered). Anchor value, not just cost. Use placeholders if figures aren't final.
10. **Terms / What's Next** — Assumptions, what you need from them, validity of the quote.
11. **Call to Action / Closing** — One clear next step (book a call, sign, reply) + contact details. End strong.

---

## Service Playbooks (specialize the Scope section)

**UX/UI Design** — Buyer wants: conversion, clarity, a modern feel, less guesswork.
Deliverables to surface: discovery/research, user flows, wireframes, hi-fi UI,
design system/components, prototype, handoff. Proof: before/after, conversion lift.

**Web Development** — Buyer wants: speed, reliability, something that ships.
Deliverables: stack/architecture, responsive build, CMS integration, performance
(Core Web Vitals), SEO basics, accessibility, QA, launch. Proof: Lighthouse scores, uptime.

**Website & CMS Maintenance** — Buyer wants: peace of mind, no surprises.
Deliverables: updates & security patching, backups, uptime monitoring, content
edits, monthly reporting, support SLA / response times. Frame as a retainer with
clear monthly value. Pricing usually tiered by hours/response time.

**Hosting** — Buyer wants: it just works, it's secure, it's fast.
Deliverables: managed hosting, SSL, CDN, daily backups, security/firewall,
uptime guarantee, scaling, support. Often bundled with Maintenance as a retainer.

When multiple services are bundled, present them as a cohesive program (e.g.
"Design → Build → Run") rather than disconnected line items — it raises perceived
value and justifies a retainer.

---

## Quality Bar

- **Seamless & flowing**: one cohesive visual system end to end — consistent type
  scale, spacing rhythm, accent usage, and a recurring graphic/atmospheric device.
  Transitions and staggered reveals should make it feel cinematic, not choppy.
- **Client-centric copy**: their outcome first; benefits over features; specific
  over vague; confident over hedgy.
- **No AI slop**: distinctive fonts (no system fonts/Inter-by-default), a committed
  palette, intentional layouts. Follow frontend-slides' Design Aesthetics section.
- **Credible**: accessible contrast, real numbers where possible, no overflow,
  pricing legible, CTA unmissable.
- **Verify before delivering**: render-check that the stage stays 16:9, nothing
  overflows or overlaps, and pricing/figures are correct.

## Notes

- This skill depends on `ui-ux-pro-max` and `frontend-slides` being installed
  (same `~/.claude/skills/` directory). If either is missing, install via the
  claude-skills installer, then continue.
- Reuse the user's brief across revisions — when they ask for changes, edit the
  existing deck (frontend-slides Mode C) rather than starting over.
