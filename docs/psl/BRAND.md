# PSL Brand & Visual Identity

The studio identity for **Pottsfield Studio Lab (PSL)**, derived from three
reference images supplied for the project. (I can't *see* images — the palette
below was extracted programmatically: dimensions, dominant colours, brightness,
and hue distribution.)

## Source assets

Located in `docs/psl/demo/assets/brand/`:

| File | Dimensions | Notes (measured) |
|------|-----------|------------------|
| `banner-4k.png` | 3840×2160 (16:9) | YouTube banner. Near-black background, orange accent. |
| `mark-dark.png` | 1254×1254 (1:1) | Square mark. Dark background with an orange (+ faint magenta) touch. |
| `mark-orange.png` | 1254×1254 (1:1) | Square mark. Prominent orange on a dark background. |

All three are dark-themed; corner/background samples read near `#000000`–`#100503`.

## Palette

| Token | Hex | Role |
|-------|-----|------|
| Background | `#0b0b0b` | Page / film base |
| Surface | `#15110d` | Cards, panels (warm dark) |
| Surface-2 | `#1c1712` | Nested surfaces |
| Ink | `#f5ece4` | Primary text (warm white) |
| Muted | `#b9a99c` | Secondary text |
| Line | `#2a211a` | Borders |
| **Accent** | **`#ff7501`** | Primary brand highlight (orange) |
| Accent-2 | `#fb6d00` | Secondary orange |

Orange range across the assets: `#fb6d00`–`#ff7701`. The `mark-dark` asset also
shows a faint magenta/pink (hue ≈ 330°) — keep orange primary; treat any pink as
a rare accent only if the real artwork uses it.

## Usage

- **Landing hub** `docs/psl/demo/index.html` uses this palette and features all
  three assets (banner as hero, the two squares in the brand gallery).
- **HyperFrames promo** `docs/psl/demo/hyperframes-psl-promo/` was re-skinned from
  the Taste-dealt green to this dark+orange brand so the studio launch film matches
  the identity.
- **Taste demo** `docs/psl/demo/taste-psl-ui.html` intentionally keeps the
  Taste-dealt `forest-pale-lime` palette — it is a demonstration of the Taste
  skill's output, not the production brand. Production PSL UI should adopt the
  dark+orange palette above.

## Hard rules

- Don't introduce off-brand greens/blues into PSL-branded surfaces; the brand is
  dark + orange.
- Keep backgrounds near-black; reserve orange for highlights, CTAs, and the wordmark.
- These are the studio's own assets — keep them in the repo; Pages serves them from
  `…/psl/demo/assets/brand/`.
