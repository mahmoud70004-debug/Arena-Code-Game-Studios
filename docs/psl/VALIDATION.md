# PSL Validation Report — HyperFrames, Taste-Skill, webapp-testing

Date: 2026-11-27 · Environment: sandbox (Node v22.22.3, Python 3.11, **no Chrome/Chromium**)

## What was installed

| Skill | Upstream | Commit | License | Files |
|-------|----------|--------|---------|-------|
| `/hyperframes` | `heygen-com/hyperframes` `skills/hyperframes` | `b4f47ce` | Apache-2.0 | 56 |
| `/hyperframes-cli` | same, `skills/hyperframes-cli` | `b4f47ce` | Apache-2.0 | 15 |
| `/hyperframes-registry` | same, `skills/hyperframes-registry` | `b4f47ce` | Apache-2.0 | 14 |
| `/media-use` | same, `skills/media-use` | `b4f47ce` | Apache-2.0 | 118 |
| `/taste-skill` | `Leonxlnx/taste-skill` `skills/taste-skill` (tasteskill 2.5.1) | `952435f` | MIT | 1,481 |
| `/webapp-testing` | `anthropics/skills` `skills/webapp-testing` | `main` tip | Apache-2.0 | 6 |

Excluded (documented in each `UPSTREAM.md`): HyperFrames showcase HTML/fonts and
media-use SFX binaries; Taste raster demo photos (151 files, ~26 MB — fetched at
build time via `photos.mjs`). All code assets vendored. Total: 1,684 files, ~15 MB.

## Structural validation — all PASS

- **Frontmatter YAML:** all 5 `SKILL.md` parse; required CCGS fields present
  (`name`, `description`, `argument-hint`, `user-invocable`, `allowed-tools`).
- **`/skill-test static` (7 checks):** `hyperframes`, `hyperframes-cli`,
  `hyperframes-registry`, `media-use`, `taste-skill` — **all COMPLIANT**
  (frontmatter, ≥2 phases, verdict keywords PASS/CONCERNS/FAIL, "May I write",
  next-step handoff, no fork misuse, argument hint).
- **Script syntax:** `node --check` on all 121 vendored `.mjs` — **0 failures**.
- **Repo scripts:** `agent-check.sh` recognizes **79 skills** (was 74);
  `compat-inventory.sh` runs clean on the new skills.
- **Config YAML:** `project.yaml` (`psl:` block) and `studio-tests/catalog.yaml`
  (5 new entries) parse.

## HyperFrames demo (`demo/hyperframes-psl-promo/`, 12s PSL promo)

- **Launcher works:** `plugin-cli.mjs --help` → HyperFrames v0.9.102.
- **Lint:** first run caught a real defect — `missing_gsap_script` (GSAP not
  loaded). Fixed by adding the GSAP script tag; re-run: **0 errors, 0 warnings**.
  The skill's gate did its job.
- **`check --json`:** lint ✅, layout ✅, motion ✅. Runtime validation
  **NOT ASSESSED** — no Chrome/Chromium in this sandbox
  (`chrome-headless-shell` download blocked). Run `check` on desktop/CI for the
  full gate.

## Taste demo (`demo/taste-psl-ui.html`, PSL web UI)

- **Deal works:** `start.mjs deal --page software --trade devtool` dealt
  `forest-pale-lime` + `instrument` (used in the demo).
- **Static pre-flight (12 checks):** page-type/site-kind metas, `data-type`,
  hero entrance, dealt moment, equal edges, RTL Arabic, real SVG icons, no
  SECTION labels, no purple gradients — **all PASS**.
- **Finish gate:** armed and ran. Copy-lint caught a real issue
  (`copy-em-dash` in Arabic copy); fixed; re-run: **no FAIL, no WARN in what
  ran**. Browser checks (`consistency.mjs`, `check.mjs`) **NOT ASSESSED** —
  no Chrome in this sandbox (`GATE: ERROR` = browser missing, not a page defect).

## Added: webapp-testing (Anthropic Playwright skill)

- **Source:** `anthropics/skills` `skills/webapp-testing` (Apache-2.0). Vendored
  into `.claude/skills/webapp-testing/` with `scripts/with_server.py` + `examples/`
  preserved, CCGS frontmatter + PSL adapter appended.
- **`skill-test static`: COMPLIANT** (frontmatter, ≥2 phases, PASS/CONCERNS/FAIL,
  "May I write", next-step handoff).
- **`with_server.py --help`: runs** (black-box helper loads).
- **Browser runtime: NOT ASSESSED here.** `pip install playwright` works (PyPI
  allowed) and the package imports, but `playwright install chromium` must fetch
  the browser from `cdn.playwright.dev` — **blocked** in this sandbox (egress to
  non-allowlisted hosts fails with SSL_ERROR_SYSCALL). So the scripts cannot run a
  real browser here; they are written and syntax-checked, ready to run on a
  desktop/CI.
- **Test scripts committed:** `docs/psl/demo/tests/test_taste_demo.py` and
  `test_hyperframes_promo.py` (both `py_compile`-clean) — they open each demo,
  assert the key contract (Taste `data-enter`/pulse/attach; HyperFrames GSAP +
  paused `__timelines['main']` + seek), screenshot, and print PASS/FAIL.

## GitHub Pages (demo hosting)

The demos live under `docs/psl/demo/` with a landing hub at
`docs/psl/demo/index.html`. The repo is public, so Pages can serve them. Enabling
Pages via the API returned **403** (the integration token lacks `pages:write`), so
it was **enabled manually in repo Settings** (one click):

> Settings → Pages → Build and deployment → Source: **Deploy from a branch** →
> Branch: **`arena/57222b85-arena-code-game-studios`**, folder **`/docs`** → Save.

**Tested live on 2026-11-27:** `fetch` of the landing page returned HTTP 200 with
the rendered Arabic hub ("معرض عروض المهارات") and correct links to both demos.
URL: `https://mahmoud70004-debug.github.io/Arena-Code-Game-Studios/psl/demo/`.

## Brand integration (visual identity)

Three reference images were supplied for the studio identity. Extracted programmatically
(no vision): all dark-themed; primary accent **orange `#ff7501`** (range `#fb6d00`–
`#ff7701`); one square mark also shows a faint magenta (~hue 330°). Assets copied to
`docs/psl/demo/assets/brand/` (`banner-4k.png` 3840×2160, `mark-dark.png` 1254×1254,
`mark-orange.png` 1254×1254).

- **Landing hub** re-skinned to dark+orange (`#0b0b0b` / `#15110d` / `#ff7501`) and
  now features all three assets (banner as hero, squares in a brand gallery) + palette swatches.
- **HyperFrames promo** re-skinned from the Taste-dealt green to the PSL dark+orange
  brand (backgrounds `#0c0a08`/`#15110d`, accent `#ff7501`). Contract unchanged.
- **Taste demo** intentionally keeps `forest-pale-lime` as a *skill showcase*; production
  PSL UI should adopt the dark+orange brand (see `docs/psl/BRAND.md`).
- Re-ran `plugin-cli.mjs lint` on the promo after re-skin: **0 errors, 0 warnings**
  (GSAP still loaded, contract intact). See below.

## Honest limits

Browser-dependent checks need a desktop/CI machine with Chrome/Edge/Chromium:
HyperFrames `check` runtime + `snapshot`/`render`, Taste `consistency`/`check`,
and the Playwright `webapp-testing` scripts. Everything else (structure, lint, copy,
scripts, contracts, Python syntax) is verified here. GitHub Pages needs a one-time
manual enable because the automation token can't write Pages.

## Re-verify on desktop

```bash
cd docs/psl/demo/hyperframes-psl-promo
node ../../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs check --json
node ../../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs snapshot --review

cd ../..
node ../../../.claude/skills/taste-skill/scripts/gate.mjs --start taste-psl-ui.html
node ../../../.claude/skills/taste-skill/scripts/gate.mjs   # expect GATE: PASS

# Playwright (needs: pip install playwright && playwright install chromium)
python3 docs/psl/demo/tests/test_taste_demo.py
python3 docs/psl/demo/tests/test_hyperframes_promo.py
```
