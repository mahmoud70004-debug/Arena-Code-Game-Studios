# PSL Promo — HyperFrames demo (12s, 1920×1080 @ 30fps)

Built with `/hyperframes` (launch type, under 15s so no story/SPEC gate).
Three scenes: title → product UI → end card. No voiceover, captions, or audio
(added via `/media-use` only when asked). Palette/type match the Taste demo
(`forest-pale-lime` + instrument).

## Validate / render (desktop, Node 22+ + FFmpeg + Chrome)

```bash
cd docs/psl/demo/hyperframes-psl-promo
node ../../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs lint
node ../../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs check --json
node ../../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs snapshot --review
node ../../../../.claude/skills/hyperframes/scripts/plugin-cli.mjs render
```

Production note: scene 02 recreates the PSL chat UI in HTML for this demo.
A shipping film should use captured screens (`capture` / real screenshots)
per `references/types/launch.md` ("Real UI, never a mockup").
