# PSL Brand & Visual Identity

The studio identity for **Pottsfield Studio Lab (PSL)**, derived from three
reference images supplied for the project. (I can't *see* images — the palette
below was extracted programmatically: dimensions, dominant colours, brightness,
and hue distribution.)

## Source assets

Located in `docs/psl/demo/assets/brand/`:

| File | Dimensions | Notes (measured) |
|------|-----------|------------------|
| `banner-4k.png` | 3840×2160 (16:9) | YouTube banner. Near-black background, red accent. |
| `mark-dark.png` | 1254×1254 (1:1) | Square mark. Dark background with a red (+ faint magenta) touch. |
| `mark-orange.png` | 1254×1254 (1:1) | Square mark. Prominent red on a dark background. |

All three are dark-themed; corner/background samples read near `#000000`–`#100503`.

## Palette

| Token | Hex | Role |
|-------|-----|------|
| Background | `#07080a` | Page / film base (near-black) |
| Surface | `#12151a` | Cards, panels |
| Surface-2 | `#181c22` | Nested surfaces |
| Ink | `#eef2f7` | Primary text (cool white) |
| Muted | `#8a93a3` | Secondary text |
| Line | `#232830` | Borders |
| **Accent** | **`#ff3b30`** | Primary brand highlight (red) |
| Accent-2 | `#d92b22` | Pressed/active red |

Red range across the assets: `#d92b22`–`#ff7a45` (the brand mark leans red→warm).
The `mark-dark` asset also shows a faint magenta/pink (hue ≈ 330°) — keep red
primary; treat any pink as a rare accent only if the real artwork uses it.

## Usage

- **App interface** `docs/psl/demo/index.html` (= `app/psl_ui.html`) uses this
  palette: near-black `#07080a` base, surfaces `#12151a`/`#181c22`, red accent
  `#ff3b30`. It is the official-style chat UI that replaced the old explanatory hub.
- **HyperFrames promo** `docs/psl/demo/hyperframes-psl-promo/` was re-skinned from
  the Taste-dealt green to this dark+red brand so the studio launch film matches
  the identity.
- **Taste demo** `docs/psl/demo/taste-psl-ui.html` intentionally keeps the
  Taste-dealt `forest-pale-lime` palette — it is a demonstration of the Taste
  skill's output, not the production brand. Production PSL UI should adopt the
  dark+red palette above.

## Hard rules

- Don't introduce off-brand greens/blues into PSL-branded surfaces; the brand is
  dark + red.
- Keep backgrounds near-black; reserve red for highlights, CTAs, and the wordmark.
- These are the studio's own assets — keep them in the repo; Pages serves them from
  `…/psl/demo/assets/brand/`.
