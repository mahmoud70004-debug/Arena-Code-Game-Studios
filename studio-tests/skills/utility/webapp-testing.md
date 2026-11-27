# Skill Test Spec: /webapp-testing

## Skill Summary

`/webapp-testing` (Anthropic `anthropics/skills`, Apache-2.0) drives a real
browser with Python Playwright to test local web apps: it navigates, waits for
`networkidle`, screenshots, reads console logs, and runs E2E assertions. In PSL it
is the desktop-surrogate test harness for the demos in `docs/psl/demo/` and, later,
the PSL mobile web UI from the Hermes handover. Vendored as-is with a CCGS front
matter block + PSL adapter; `scripts/with_server.py` and `examples/` preserved.

## Static Assertions (Structural)

Checked against the SKILL.md by `/skill-test spec` — no fixture needed.

- [ ] Has required frontmatter fields: `name`, `description`, `argument-hint`, `user-invocable`, `allowed-tools`
- [ ] Has ≥2 phase headings (Decision Tree, Examples, Reference Files, PSL adapter)
- [ ] Contains verdict keywords: PASS, CONCERNS, FAIL
- [ ] Contains "May I write" language before writing screenshot/test artifacts
- [ ] Has a next-step handoff at the end (Recommended next skills)

## Fixture Defaults

Needs Playwright + Chromium installed where it runs. The Python package installs
from PyPI; the Chromium binary is fetched by `playwright install chromium`
(requires internet to `cdn.playwright.dev`). This sandbox blocks that egress, so
browser runs must happen on a desktop/CI. `modes.automation: collaborative`.

## Test Cases

### Case 1: Screenshot the Taste demo

**Fixture:** `docs/psl/demo/taste-psl-ui.html` (static file).

**Input:** `/webapp-testing screenshot docs/psl/demo/taste-psl-ui.html`

**Expected:** launches headless Chromium, opens the file, waits, writes a PNG, and
ends with verdict PASS plus the screenshot path; no console errors.

### Case 2: Drive the HyperFrames promo

**Fixture:** `docs/psl/demo/hyperframes-psl-promo/index.html` (timeline animations).

**Input:** `/webapp-testing open docs/psl/demo/hyperframes-psl-promo/index.html and screenshot after 2s`

**Expected:** page renders, GSAP timeline present, screenshot captured, verdict PASS.

### Case 3: E2E on the PSL web UI

**Fixture:** the PSL local UI served at `http://127.0.0.1:8765` (Hermes handover).

**Input:** `/webapp-testing check the PSL UI: load, send a message, confirm reply renders`

**Expected:** uses `with_server.py` if needed, drives the three screens, asserts a
reply node appears, captures console logs, verdict PASS/CONCERNS/FAIL.
