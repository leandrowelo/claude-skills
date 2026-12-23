# Color, light, and texture

## Building the palette

Start with three values and earn any others:

- **Ground** — the surface everything sits on. Almost never pure white or pure
  black. Warm it (#FBFAF7, #F5F2EC) or cool it (#0A0B0C, #0E1013). The tiny shift
  is most of the difference between "designed" and "default".
- **Ink** — text and structure. Not the exact inverse of the ground; a warm
  ground wants a warm-black ink (#141210), a cool ground a blue-black (#0C0E12).
- **Accent** — one color, used sparingly, that carries the brand's temperature.
  If it appears more than five or six times on a page it stops being an accent.

Then, only as needed: a muted ink (60–70% of the ink for secondary text), one or
two surface elevations, and semantic states (success/warning/error) which should
be *tuned to the palette*, not lifted from Tailwind defaults.

**Deriving from concept, not trend.** A coffee roaster's palette comes from
roast levels; an archive's from paper and silver gelatin; a climate tool's from
soil and sky. Naming the source of the palette out loud usually produces
something better than picking hexes.

**Colors to avoid by default** (the AI tells): `#6366F1`→`#8B5CF6` gradients,
`#0F172A` navy grounds, pure `#000`/`#FFF` pairs, and any palette where every
color sits at the same saturation and lightness.

## Contrast, actually

- Body text ≥ 4.5:1 against its background; large text (24px+ or 19px bold) ≥ 3:1.
  UI borders and icons that carry meaning ≥ 3:1.
- Design the dark mode separately. Inverting a light palette produces glaring
  whites and muddy accents. Dark mode wants: lower-saturation accents, lighter
  text at ~90% not 100%, and elevation expressed by *lighter surfaces* rather
  than shadows.
- Check the accent on both grounds before committing. Accents that work on white
  frequently vibrate on black.
- Never carry information by color alone — pair it with an icon, a label, or a
  position.

## Light logic

Dark and glossy directions live or die on this: **pick one light source and obey
it everywhere.** If light comes from the top-left, every shadow falls
bottom-right, every top edge catches a highlight, and every recessed element
darkens at the top. Two conflicting light sources make an interface look
synthetic, and it is the fastest way to look amateur next to a real award-winning
site.

Shadows: either commit to real, soft, layered shadows or use none at all. A
credible shadow is two or three stacked layers —

```
0 1px 2px rgba(0,0,0,.06),
0 8px 24px rgba(0,0,0,.08),
0 32px 64px rgba(0,0,0,.10)
```

— with the color tinted toward the ground's hue, never neutral gray on a warm
palette. The generic single `0 4px 6px rgba(0,0,0,.1)` is a tell.

## Gradients that don't look default

- **Two stops of the same hue** at different lightness reads expensive; two
  different hues reads cheap unless they're analogous.
- **Add grain over every gradient.** Banding is what makes a gradient look flat
  and digital; noise fixes it and adds material.
- **Radial glows behave like light**, linear gradients behave like paper. Use
  radial when something should feel emissive.
- **Mesh gradients** need at least one dark anchor point or they turn into pastel
  soup.
- In Figma, verify the `gradientTransform` visually — see `figma-build.md` §9 for
  known-good matrices.

## Texture

Texture is the cheapest way to escape the flat-vector look:

- **Grain / noise** at 4–10% opacity, `overlay` or `soft-light` blend, on the
  section or over the whole page. Almost always an improvement.
- **Paper, canvas, concrete** photographic textures at low opacity for warm
  directions.
- **Halftone and duotone** treatments on photography — instantly editorial.
- **Blend modes** as a design tool: `multiply` for ink on paper, `screen` for
  light on dark, `difference` for a headline crossing an image, `overlay` for
  texture.
- **Chromatic edges** — a 1px offset of a hue-shifted copy — give type and images
  a printed feel. Use with restraint.

## Imagery

The image choice is a design decision, not a placeholder step. Generic stock
photography undoes good typography instantly.

- Prefer one strong image over four mediocre ones.
- Crop hard. A tight crop of a detail is almost always stronger than the full
  scene.
- Treat images consistently: the same grade, grain, or duotone across the page
  makes mixed sources look art-directed.
- Give images a consistent aspect ratio system (3:2, 4:5, 16:9) and stick to it.
- When there's no real imagery yet, say so and use an abstract, generated, or
  typographic solution rather than stock — a page built on placeholder stock will
  be judged on the stock.

## In Figma specifically

- Put color in variables with Light/Dark modes from the start if dark mode is in
  scope; retrofitting is painful.
- Name semantically: `surface/base`, `surface/raised`, `text/primary`,
  `text/muted`, `accent/default`, `accent/hover`, `border/subtle`.
- Document the palette on the Foundations page with swatches, hexes, and the
  contrast pairs that are approved — it's what makes the file usable by someone
  else.
