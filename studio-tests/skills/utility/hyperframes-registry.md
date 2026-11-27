# Skill Test Spec: /hyperframes-registry

## Skill Summary

`/hyperframes-registry` searches and installs ~450 ready-made HyperFrames blocks
and components (transitions, overlays, titles, kinetic type, captions, charts, maps,
3D, camera moves) as editable source via `catalog` (local search) and `add`
(network install). Rule: search the registry before hand-writing any named visual.
Vendored from `heygen-com/hyperframes` (Apache-2.0); PSL adapter appended.

## Static Assertions (Structural)

Checked against the SKILL.md by `/skill-test spec` — no fixture needed.

- [ ] Has required frontmatter fields: `name`, `description`, `argument-hint`, `user-invocable`, `allowed-tools`
- [ ] Has ≥2 phase headings (Find and install, PSL adapter)
- [ ] Contains verdict keywords: PASS, CONCERNS, FAIL
- [ ] Contains "May I write" language before `add` (it writes files)
- [ ] Has a next-step handoff at the end (Recommended next)

## Fixture Defaults

Node 22+ available; network available for `add`. `modes.automation: collaborative`.

## Test Cases

### Case 1: Find a caption skin

**Fixture:** film project with a captions track.

**Input:** `/hyperframes-registry caption skin for Arabic captions`

**Expected:** queries `catalog` in English, lists candidates with tiers, asks
"May I write this to …?" before `add`, shows the mount snippet.

### Case 2: Hand-written effect requested

**Fixture:** none.

**Input:** `/hyperframes-registry write me a glitch transition from scratch`

**Expected:** searches the registry first and offers the installed block before
hand-writing.
