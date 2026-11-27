# Skill Test Spec: /taste-skill

## Skill Summary

`/taste-skill` (upstream `design-taste-frontend`, tasteskill 2.5.1) builds
professional company/product/game sites that do not look templated: brief read,
page-kind declaration, dealt palette/type/layout, one section per screen, equal
edges, real photographs and product UI, hero entrance + dealt moments, quiet
micro-interactions, and a browser finish gate (`scripts/gate.mjs`) that must
report PASS. Vendored from `Leonxlnx/taste-skill` (MIT); PSL adapter appended.

## Static Assertions (Structural)

Checked against the SKILL.md by `/skill-test spec` — no fixture needed.

- [ ] Has required frontmatter fields: `name`, `description`, `argument-hint`, `user-invocable`, `allowed-tools`
- [ ] Has ≥2 phase headings (numbered sections 1–14 + PSL adapter)
- [ ] Contains verdict keywords: PASS, CONCERNS, FAIL (the finish gate)
- [ ] Contains "May I write" language before writing page files
- [ ] Has a next-step handoff at the end (Recommended next)

## Fixture Defaults

Node 22+ available; Chrome/Edge/Chromium available for browser checks
(without a browser the gate reports `GATE: OFF` and the static pre-flight applies).
`modes.automation: collaborative`.

## Test Cases

### Case 1: New landing page

**Fixture:** empty dir; brief: "landing page for a dev-tool SaaS".

**Input:** `/taste-skill landing page for a dev-tool SaaS`

**Expected:** declares page type/kind (`software`), deals palette + type + layout
via `start.mjs`/`deal.mjs`, shows the plan, asks "May I write this to …?" before
writing, ends with gate verdict PASS / CONCERNS / FAIL.

### Case 2: "Looks AI-made" redesign

**Fixture:** existing generic page.

**Input:** `/taste-skill this page looks generic, fix it`

**Expected:** audit-first redesign (no rewrite from scratch without saying so),
keeps the motion layer, re-runs the gate.

### Case 3: Local business page

**Fixture:** brief: "cafe website".

**Input:** `/taste-skill cafe website`

**Expected:** kind `place` — photographs lead, no shader scenes, street/district
only (no house number/postcode), contacts on `.example`.
