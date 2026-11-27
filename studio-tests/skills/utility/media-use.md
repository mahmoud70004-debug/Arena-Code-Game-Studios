# Skill Test Spec: /media-use

## Skill Summary

`/media-use` gets or makes any media for a HyperFrames video — music, SFX, images,
icons, logos, voiceover, avatar, generated video, transcripts, cutouts, grades —
with HeyGen or free local tools, landing each asset as a local file in `assets/`
with a ledger record. Bundled SFX binaries were excluded from vendoring; SFX are
resolved through the CLI. Vendored from `heygen-com/hyperframes` (Apache-2.0);
PSL adapter appended.

## Static Assertions (Structural)

Checked against the SKILL.md by `/skill-test spec` — no fixture needed.

- [ ] Has required frontmatter fields: `name`, `description`, `argument-hint`, `user-invocable`, `allowed-tools`
- [ ] Has ≥2 phase headings (Where it comes from, PSL adapter)
- [ ] Contains verdict keywords: PASS, CONCERNS, FAIL
- [ ] Contains "May I write" language before generating/ingesting media (states cost first)
- [ ] Has a next-step handoff at the end (Recommended next)

## Fixture Defaults

Node 22+ available. `modes.automation: collaborative`.

## Test Cases

### Case 1: Music bed for a film

**Fixture:** film project needing a background track.

**Input:** `/media-use bgm calm electronic bed, 12 seconds`

**Expected:** lists free candidates first (`--candidates`), resolves to a local
file with a ledger record, asks before spending credits, reports PASS.

### Case 2: Dark footage fix

**Fixture:** project with dark, flat footage.

**Input:** `/media-use this footage looks dark and flat`

**Expected:** routes to grading/looks (media-treatment), never CSS filters.
