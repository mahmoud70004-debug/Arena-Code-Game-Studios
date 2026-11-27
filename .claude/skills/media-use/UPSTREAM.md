# Upstream — media-use

- **Source:** https://github.com/heygen-com/hyperframes (`skills/media-use`)
- **Commit:** `b4f47ce` (main, 2026-11-27)
- **License:** Apache-2.0 (see upstream `LICENSE`)
- **Vendored:** `SKILL.md`, `references/**/*.md`, `scripts/**/*.mjs`, `scripts/**/*.py`,
  `audio/scripts/**`, `audio/references/**`, `luts/**` (text only)
- **Excluded:** `audio/assets/sfx/*.mp3` (19 bundled SFX files) — resolve SFX through
  the CLI (`media-use resolve`) instead of shipping binaries in git.
- **Adaptation:** CCGS frontmatter + PSL adapter appended. Upstream body preserved.
