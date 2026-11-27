# PSL Validation Report — HyperFrames & Taste-Skill

Date: 2026-11-27 · Environment: sandbox (Node v22.22.3, Python 3.11, **no Chrome/Chromium**)

## What was installed

| Skill | Upstream | Commit | License | Files |
|-------|----------|--------|---------|-------|
| `/hyperframes` | `heygen-com/hyperframes` `skills/hyperframes` | `b4f47ce` | Apache-2.0 | 56 |
| `/hyperframes-cli` | same, `skills/hyperframes-cli` | `b4f47ce` | Apache-2.0 | 15 |
| `/hyperframes-registry` | same, `skills/hyperframes-registry` | `b4f47ce` | Apache-2.0 | 14 |
| `/media-use` | same, `skills/media-use` | `b4f47ce` | Apache-2.0 | 118 |
| `/taste-skill` | `Leonxlnx/taste-skill` `skills/taste-skill` (tasteskill 2.5.1) | `952435f` | MIT | 1,481 |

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

## Honest limits

Browser-dependent checks need a desktop/CI machine with Chrome/Edge/Chromium:
HyperFrames `check` runtime + `snapshot`/`render`, Taste `consistency`/`check`.
Everything else (structure, lint, copy, scripts, contracts) is verified here.

## Re-verify on desktop

```bash
cd docs/psl/demo/hyperframes-psl-promo
node ../../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs check --json
node ../../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs snapshot --review

cd ../..
node ../../../.claude/skills/taste-skill/scripts/gate.mjs --start taste-psl-ui.html
node ../../../.claude/skills/taste-skill/scripts/gate.mjs   # expect GATE: PASS
```
