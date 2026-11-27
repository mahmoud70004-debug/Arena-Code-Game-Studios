# Upstream — hyperframes

- **Source:** https://github.com/heygen-com/hyperframes (`skills/hyperframes`)
- **Commit:** `b4f47ce` (main, 2026-11-27)
- **License:** Apache-2.0 (see upstream `LICENSE`)
- **Vendored:** `SKILL.md`, `references/**/*.md`, `scripts/**/*.mjs`, `assets/**/FRAME.md`
- **Excluded:** `assets/**/frame-showcase.html`, `caption-skin.html`, `*.woff2` (showcase
  presets and fonts; the CLI bundles what a render needs — see `references/format.md`).
- **Adaptation:** CCGS frontmatter (`argument-hint`, `user-invocable`, `allowed-tools`,
  `model`) + PSL adapter section appended to `SKILL.md`. Upstream body preserved.
  In this repo `<SKILLS>` = `.claude/skills`; standalone install (no `plugin.json`).

Core set (installed together): `/hyperframes`, `/hyperframes-cli`,
`/hyperframes-registry`, `/media-use`. On-demand upstream skills
(`/figma`, `/slideshow`, `/remotion-to-hyperframes`, `/reverse-any-video`,
`/style-sampling`) are **not** vendored — install with
`node .claude/skills/hyperframes/scripts/plugin-cli.mjs skills update <name>` when needed.
