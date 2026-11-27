# Upstream — /webapp-testing

- **Source:** `https://github.com/anthropics/skills` → `skills/webapp-testing/`
  (Anthropic's official example skill set, Apache-2.0).
- **License:** Apache-2.0 — full terms in `LICENSE.txt` in this folder.
- **Vendored:** as-is from the `main` tip; no pinned commit (the repo is a moving
  example set). Re-pin by sparse-cloning and diffing if you need reproducibility.
- **What was kept:** `SKILL.md` (frontmatter normalized to CCGS + PSL adapter
  appended), `LICENSE.txt`, `scripts/with_server.py`, `examples/` (3 Python files).
- **Adaptation:** no code changed. Frontmatter gained `argument-hint`,
  `user-invocable`, `allowed-tools`, `model`, `license`; the upstream `license:`
  line was preserved in the body. A `## PSL adapter` section documents the sandbox
  browser limitation and the desktop/CI runtime requirement.
- **Runtime requirement:** Python 3 + Playwright + Chromium. `pip install
  playwright` works from PyPI in this sandbox, but `playwright install chromium`
  fetches the browser from `cdn.playwright.dev`, which this sandbox's egress rules
  block. Therefore the skill's browser runs must happen on a desktop/CI with
  internet. The committed test scripts in `docs/psl/demo/tests/` are syntax-checked
  and ready to run there.
