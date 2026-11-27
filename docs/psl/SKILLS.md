# PSL Skills Guide — HyperFrames & Taste-Skill

How the two new skill families are used inside Pottsfield Studio Lab.
Each skill's `SKILL.md` carries its own contract; this file is the PSL map.

## When to use which

| You want… | Use | Why |
|-----------|-----|-----|
| A launch/promo film, game trailer, explainer, captioned clip | `/hyperframes` | HTML → deterministic MP4; holds the render contract |
| Scaffold, check, snapshot, preview, render, timeline edits | `/hyperframes-cli` | The CLI loop (`check` is the gate) |
| A title, caption skin, chart card, transition, overlay | `/hyperframes-registry` | ~450 editable blocks; search before hand-writing |
| Music, SFX, voiceover, images, color grade | `/media-use` | Resolves media to local files with a ledger |
| PSL web UI, landing/company/game site, "looks AI-made" fix | `/taste-skill` | Anti-slop frontend design + finish gate |
| Open a demo/UI in a real browser, screenshot, read console, run E2E | `/webapp-testing` | Desktop-surrogate Playwright harness; the browser this sandbox lacks |

## PSL workflows

### 1. PSL web UI redesign (`/taste-skill`)
PSL is a **software** page (kind `software`; site-kind `gaming` for a game launch).
Dark RTL Arabic, mobile-first (390px is a first-class size), one section per screen,
equal edges, real product UI (the actual chat/workspace screens), quiet
micro-interactions, one dealt moment. The finish gate (`scripts/gate.mjs`) must
report `PASS` before shipping; without Chrome it reports `GATE: OFF` and the
static pre-flight in `references/gate.md` applies.
Demo: [`demo/taste-psl-ui.html`](demo/taste-psl-ui.html).

### 2. PSL launch film (`/hyperframes`)
1920×1080 @ 30fps, one scene per sub-composition, every timed element a `.clip`
with `data-start`/`data-duration`, one paused GSAP timeline per composition
registered as `window.__timelines["<id>"]`. No voiceover/captions/aspect change
unless asked; a film over ~15s that tells something gets music + sound on visible
actions. `check` → `snapshot --review` → render only after preview approval.
Demo: [`demo/hyperframes-psl-promo/`](demo/hyperframes-psl-promo/).

### 3. Game trailer for a PSL title
`/hyperframes` (launch type) + `/hyperframes-registry` (title/caption blocks) +
`/media-use` (music/SFX/voice) + `/taste-skill` (the landing page the trailer
points to). Registry queries are in English even for Arabic films.

### 4. Browser test of the demos / web UI (`/webapp-testing`)
After authoring a demo or the PSL web UI, drive it headless with Playwright:
screenshot, capture console errors, assert the contract. The two committed scripts
(`demo/tests/test_taste_demo.py`, `test_hyperframes_promo.py`) do exactly this and
print `PASS`/`FAIL`. Needs `pip install playwright && playwright install chromium`
on a desktop/CI — the sandbox blocks the browser download, so it runs where a
browser exists. This is the closest thing to "testing as on a desktop" available
here.

## Brand palette (apply to PSL surfaces)

PSL is **dark + orange** — see [`BRAND.md`](BRAND.md). Background `#0b0b0b`,
surface `#15110d`, ink `#f5ece4`, **accent `#ff7501`**. The HyperFrames promo and
the demo landing hub already use it. The Taste demo keeps its dealt
`forest-pale-lime` palette *as a demonstration of the skill*; production PSL UI
should use the dark+orange brand.

## Hard rules (both families)

- **Ask before writing:** "May I write this to [filepath]?" — every skill, every time.
- **Gates decide:** HyperFrames `check` and Taste `gate.mjs` report
  `PASS` / `CONCERNS` / `FAIL`. Never claim done while either says `FAIL`.
- **Mobile core limits:** HyperFrames CLI and the Taste gate need Node 22+ and a
  browser — they run on desktop/CI, not on Pydroid 3. Author HTML on the phone,
  render/check on desktop.
- **Free first:** prefer free media and local tools; spend HeyGen credits only
  when the person asks.

## Verify the skills

```bash
# Static structure (7 checks per skill)
/skill-test static hyperframes
/skill-test static taste-skill

# HyperFrames launcher (needs Node 22+; downloads the CLI on first run)
node .claude/skills/hyperframes/scripts/plugin-cli.mjs --help

# Taste gate (needs Chrome/Edge/Chromium for browser checks)
node .claude/skills/taste-skill/scripts/gate.mjs --help
```

Full results: [`VALIDATION.md`](VALIDATION.md).
