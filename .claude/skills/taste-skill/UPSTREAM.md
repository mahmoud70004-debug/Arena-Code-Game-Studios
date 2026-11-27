# Upstream — taste-skill

- **Source:** https://github.com/Leonxlnx/taste-skill (`skills/taste-skill`,
  upstream skill name `design-taste-frontend`, tasteskill 2.5.1)
- **Commit:** `952435f` (main, 2026-11-27)
- **License:** MIT (see upstream `LICENSE`)
- **Vendored:** `SKILL.md`, `references/*.md` (22 files), `scripts/*.mjs` (12 files),
  `library/*.json`, `assets/**` code only — `*.css`, `*.js`, `*.mjs`, `*.html`,
  `*.json`, `*.md`, `*.svg` (1,443 files)
- **Excluded:** 151 raster demo photographs (`*.webp`/`*.png`/`*.jpg`, ~26 MB) —
  the skill fetches real photographs at build time via `scripts/photos.mjs`.
- **Adaptation:** folder `taste-skill`, frontmatter `name: taste-skill` (upstream
  `design-taste-frontend`), CCGS fields added, Stop-hook paths rewritten to
  `.claude/skills/taste-skill/scripts/gate.mjs`, PSL adapter appended.
  Upstream body preserved. Finish gate needs Chrome/Edge/Chromium; without a
  browser it reports `GATE: OFF` and the static pre-flight applies.
