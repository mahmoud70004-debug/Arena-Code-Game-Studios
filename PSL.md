# Pottsfield Studio Lab (PSL)

> **Hermes Studio → Pottsfield Studio Lab.** The project formerly known as
> **Hermes Studio** is now **Pottsfield Studio Lab (PSL)**. `Hermes` remains a
> legacy alias for migration only (old `.hermes_data/` folders, old docs).

## What PSL is

PSL is a game-and-app development studio with two layers:

| Layer | What it is | Where it lives |
|-------|-----------|----------------|
| **Studio layer** (this repo) | 49 coordinated agents + 80 skills for game design, architecture, stories, QA, release — plus HyperFrames video, Taste design, and a Playwright browser-test harness | `.claude/agents/`, `.claude/skills/` |
| **Mobile core** (Hermes, renamed) | Python platform on Android (Pydroid 3, Python 3.13) with free-form AI chat, local web UI at `http://127.0.0.1:8765`, atomic persistence in `.hermes_data/` | Phone (Pydroid 3); spec in `docs/psl/HANDOVER.md` |

The mobile core talks to TokenRouter (`https://api.tokenrouter.com/v1`, OpenAI-compatible)
with model `deepseek/deepseek-v4.1-flash-1017-free`, using **httpx only** (the `openai`
package does not build on Pydroid 3). GitHub sync goes through the REST API
(`GITHUB_TOKEN` / `GITHUB_REPO` / `GITHUB_BRANCH`) — no `git` binary needed on the phone.

## New skills (this change)

| Skill | Upstream | Use in PSL |
|-------|----------|------------|
| `/hyperframes` | `heygen-com/hyperframes` (Apache-2.0) | PSL launch/promo films, game trailers, explainers — HTML → deterministic MP4 |
| `/hyperframes-cli` | same (core set) | scaffold / check / snapshot / render loop |
| `/hyperframes-registry` | same (core set) | ~450 ready-made blocks (titles, captions, charts, transitions) |
| `/media-use` | same (core set) | music, SFX, voiceover, images, grades for films |
| `/taste-skill` | `Leonxlnx/taste-skill` (MIT, tasteskill 2.5.1) | anti-slop frontend design — PSL web UI, landing/company/game sites |
| `/webapp-testing` | `anthropics/skills` (Apache-2.0) | desktop-surrogate browser test harness — drive the demos/UI headless, screenshot, read console |

Usage guide: [`docs/psl/SKILLS.md`](docs/psl/SKILLS.md) ·
Handover context: [`docs/psl/HANDOVER.md`](docs/psl/HANDOVER.md) ·
Branch plan: [`docs/psl/BRANCH.md`](docs/psl/BRANCH.md) ·
Validation report: [`docs/psl/VALIDATION.md`](docs/psl/VALIDATION.md) ·\nVisual identity: [`docs/psl/BRAND.md`](docs/psl/BRAND.md)

## Visual identity (brand)

PSL brand = **near-black + red**. Palette: background `#07080a`, surface
`#12151a`, ink `#eef2f7`, **accent `#ff3b30`** (red range `#d92b22`–`#ff7a45`),
accent-2 `#d92b22`. Three reference assets live in
`docs/psl/demo/assets/brand/` (a 4K YouTube banner + two square marks). The
HyperFrames promo and the chat UI were re-skinned to this brand; the Taste demo
keeps its dealt `forest-pale-lime` palette as a skill showcase. Full spec in
`docs/psl/BRAND.md`.

## Hermes → PSL migration map

| Hermes (old) | PSL (new) | Notes |
|-------------|-----------|-------|
| Hermes Studio | Pottsfield Studio Lab (PSL) | Display name everywhere |
| `.hermes_data/` | `.psl_data/` (new installs) | Old folders keep working; rename on next save, keep a `.hermes_data` backup until verified |
| `hermes_studio_handover.txt` | `docs/psl/HANDOVER.md` | Canonical context, this repo |
| Hermes web UI (`127.0.0.1:8765`) | PSL web UI | Same port; redesigned with `/taste-skill` (dark RTL Arabic, mobile-first) |
| Hermes tools (`list_files`, `run_python`, …) | PSL tools (same names) | No rename — tool names are API surface |

## Hard rules (unchanged from Hermes)

1. **Free-form conversation, always.** No command menus, no forced task lists.
   The model understands natural language and calls tools itself.
2. **Stdlib + httpx only** on the mobile core. No heavy dependencies that fail
   to build on Pydroid 3.
3. **Atomic writes** for all persistent state (temp file + rename) so Android
   killing the app never corrupts state.
4. **Ask before writing.** Every skill asks "May I write this to [filepath]?"
   before touching files.

## ملخص عربي

المشروع الذي كان يُعرف باسم **Hermes Studio** أصبح الآن **Pottsfield Studio Lab (PSL)**.
هذه الطبقة (المستودع الحالي) هي طبقة الاستوديو: ٤٩ وكيلًا و٧٩ مهارة. النواة المحمولة
(بايثون على Pydroid 3) موثّقة في `docs/psl/HANDOVER.md`. أُضيفت مهارتا **HyperFrames**
للفيديو و**Taste-Skill** للتصميم، مع دليل استخدام وتقرير تحقق.
