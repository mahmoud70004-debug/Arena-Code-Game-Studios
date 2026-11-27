# Skill Test Spec: /hyperframes-cli

## Skill Summary

`/hyperframes-cli` is the HyperFrames CLI by job: scaffold (`init`), read a project
(`info`, `timeline --json`), gate (`check --json`), look (`snapshot`, `keyframes`),
edit the timeline, reuse blocks (`catalog`, `add`), preview and render. Every
`npx hyperframes` command means the vendored launcher
`node .claude/skills/hyperframes/scripts/plugin-cli.mjs`. Vendored from
`heygen-com/hyperframes` (Apache-2.0); PSL adapter appended.

## Static Assertions (Structural)

Checked against the SKILL.md by `/skill-test spec` — no fixture needed.

- [ ] Has required frontmatter fields: `name`, `description`, `argument-hint`, `user-invocable`, `allowed-tools`
- [ ] Has ≥2 phase headings (Commands by job, PSL adapter)
- [ ] Contains verdict keywords: PASS, CONCERNS, FAIL (the `check` gate)
- [ ] Contains "May I write" / "May I run" language before writes and renders
- [ ] Has a next-step handoff at the end (Recommended next)

## Fixture Defaults

Node 22+ and FFmpeg available. `modes.automation: collaborative`.

## Test Cases

### Case 1: Gate a composition

**Fixture:** a composition with one contract violation (e.g. missing `data-duration`).

**Input:** `/hyperframes-cli check`

**Expected:** runs the launcher `check --json`, reports `FAIL` with the `Fix:` line,
never claims the render is done.

### Case 2: Scaffold a new project

**Fixture:** empty dir.

**Input:** `/hyperframes-cli init psl-promo --skip-skills`

**Expected:** asks "May I write this to …?" before running `init`; reports the
scaffolded files; Recommended next points to `/hyperframes`.
