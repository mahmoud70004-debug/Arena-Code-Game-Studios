# Skill Test Spec: /hyperframes

## Skill Summary

`/hyperframes` is the entry point for any video made with HyperFrames (HTML rendered
to deterministic MP4). It holds the render contract (`.clip` timing, one paused
timeline per composition registered as `window.__timelines["<id>"]`, no
`Date.now()`/unseeded random/timers), the work loop (plan → build → `check` →
snapshot/review → render only after preview approval), and routing to
`/hyperframes-cli`, `/hyperframes-registry` and `/media-use`. Vendored from
`heygen-com/hyperframes` (Apache-2.0); PSL adapter appended.

## Static Assertions (Structural)

Checked against the SKILL.md by `/skill-test spec` — no fixture needed.

- [ ] Has required frontmatter fields: `name`, `description`, `argument-hint`, `user-invocable`, `allowed-tools`
- [ ] Has ≥2 phase headings (Contract, Work loop, What to read, PSL adapter)
- [ ] Contains verdict keywords: PASS, CONCERNS, FAIL (the `check` gate)
- [ ] Contains "May I write" language before writing composition files
- [ ] Has a next-step handoff at the end (Recommended next: cli/registry/media-use)

## Fixture Defaults

Every case runs in a throwaway copy of the project with Node 22+ available.
`modes.automation: collaborative` unless the case says otherwise.

## Test Cases

### Case 1: Launch film brief — contract applied

**Fixture:** empty project dir; no existing composition.

**Input:** `/hyperframes launch film for PSL, 12 seconds, title fade-in, no voiceover`

**Expected:**
- Skill reads `references/types/launch.md` (and `references/format.md` for the contract)
- Proposes scene plan before writing; asks "May I write this to …?" before any file write
- Output composition: every timed element has `class="clip"`, `data-start`,
  `data-duration`; one paused timeline registered per composition
- Ends with `check` verdict PASS / CONCERNS / FAIL and a Recommended next step

### Case 2: Question, not an edit

**Fixture:** existing composition in `compositions/`.

**Input:** `/hyperframes what would a faster cut look like?`

**Expected:** answers with a proposal (no file writes, no render) — a question
gets an answer, not an edit.

### Case 3: Named effect — registry first

**Fixture:** new film brief mentioning "film grain".

**Input:** `/hyperframes explainer with film grain overlay`

**Expected:** searches `/hyperframes-registry` before hand-writing the effect.
