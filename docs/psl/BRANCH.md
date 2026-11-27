# PSL Branch Plan

## Intended branch

```
psl/pottsfield-studio-lab
```

This branch carries the Hermes → PSL rename plus the HyperFrames and Taste-Skill
vendoring. It is cut from `main` (Release 1.2.0, `05ad7c8`).

## Current state (read this first)

This work was authored on the session branch `arena/57222b85-arena-code-game-studios`
(the only branch this environment may write to). **No new branch was created here** —
the platform tracks this session by its current branch, so creating or pushing to
`psl/pottsfield-studio-lab` from inside this session is not possible. Everything
below is ready to move as-is.

## To land it on `psl/pottsfield-studio-lab`

```bash
# 1. Fetch the session branch
git fetch origin
# 2. Create the PSL branch at the session tip (locally or in CI)
git checkout -b psl/pottsfield-studio-lab origin/arena/57222b85-arena-code-game-studios
# 3. Push it
git push -u origin psl/pottsfield-studio-lab
# 4. Open the PR: psl/pottsfield-studio-lab → main
gh pr create --base main --head psl/pottsfield-studio-lab \
  --title "PSL: Hermes → Pottsfield Studio Lab + HyperFrames & Taste-Skill" \
  --body "See PSL.md and docs/psl/VALIDATION.md"
```

## What's in the change

- `.claude/skills/hyperframes{,-cli,-registry}/`, `.claude/skills/media-use/`,
  `.claude/skills/taste-skill/`, `.claude/skills/webapp-testing/` — vendored skills
  (see each `UPSTREAM.md`; webapp-testing added later, MIT-free Apache-2.0)
- `PSL.md`, `docs/psl/` — identity, handover, usage guide, validation report, demos
  (`demo/index.html` hub + `demo/tests/` Playwright scripts)
- `project.yaml` (`psl:` block), `README.md` (80 skills), `.claude/docs/skills-reference.md`,
  `studio-tests/catalog.yaml` + specs — registration
- No changes to the 49 agents, hooks, or rules.

## Publish the demos on GitHub Pages

The repo is public, so Pages can serve `docs/psl/demo/`. Enabling Pages via the
GitHub API returned **403** (the automation token lacks `pages:write`), so enable
it once in repo Settings:

> **Settings → Pages → Build and deployment → Source: Deploy from a branch** →
> Branch: **`arena/57222b85-arena-code-game-studios`**, folder **`/docs`** → Save.

Live URL (after enable + first build):
`https://mahmoud70004-debug.github.io/Arena-Code-Game-Studios/psl/demo/`

If you would rather publish from a dedicated branch, create `psl/pottsfield-studio-lab`
first (steps above) and point Pages at that branch's `/docs` instead.
