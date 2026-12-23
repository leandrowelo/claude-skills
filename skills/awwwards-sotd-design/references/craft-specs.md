# Craft specs

Numbers that separate award-level work from competent work. Treat them as defaults.
Break them only on purpose, and say why.

## Grid and frames

| Canvas | Columns | Margin | Gutter | Notes |
|---|---|---|---|---|
| 1920 desktop | 12 | 100 | 20 | col 125; span n = 145n − 20 |
| 1440 desktop | 12 | 64–80 | 20 | |
| 1024 tablet | 8 | 40 | 16 | |
| 390 mobile | 4 | 20 | 12 | redesign, don't squeeze |

Show the first viewport (1080 or 900) with a guide. Every scene should be judged in
viewport-sized crops.

## Type ramp (desktop 1920 → 1440 → mobile 390)

| Role | 1920 | 1440 | 390 | Leading | Tracking |
|---|---|---|---|---|---|
| Hero display | 180–360 | 140–280 | 56–84 | 0.88–1.0 | −3% to −5% |
| Scene headline | 96–140 | 72–110 | 40–56 | 0.95–1.05 | −2% to −3% |
| Statement / quote | 64–96 | 48–72 | 30–40 | 1.05–1.15 | −1.5% |
| Subhead | 32–44 | 26–34 | 22–26 | 1.2 | −1% |
| Body large | 20–24 | 18–22 | 17–18 | 1.5–1.6 | 0 |
| Body | 17–18 | 16–17 | 16 | 1.55–1.65 | 0 |
| Label / caps | 12–14 | 12–13 | 11–12 | 1.2 | +8% to +14% |

- Use no more than **three sizes per viewport**. Display, body and one label is ideal.
- Break headlines by hand where the meaning breaks; never leave a one-word orphan.
- Use italics or a weight change for emphasis inside display lines, not colour.
- Body measure is 55–70 characters. Body copy never sits wider than 7 columns at 1920.
- Use the brand's type pair. If none exists, choose a characterful display face (a
  high-contrast serif, or a grotesk with personality) and a neutral sans for UI.

## Spacing

Use a 4/8 scale. Scenes get 160–240px of vertical padding at 1920, except full-bleed
scenes, which get none. Density contrast is intended: a tight block (24–40px gaps) next
to an empty one (200px+).

## Imagery

- Images cover at least 45% of the homepage area. The first viewport is at least 60%
  image or display type.
- Have at least three full-bleed scenes on a homepage. The other images break the grid
  (bleed to one edge, overlap a scene boundary, or sit at deliberate offsets).
- Use one grade across the whole set: same light direction, colour temperature and
  contrast. Mixing documentary snapshots with polished renders breaks the spell.
- Source images at 2× the display size, at least 3840px wide for full-bleed 1920. A 1000px
  photo shown at 1920 is unacceptable.
- Crops are composed: horizon on a third, subject facing into the page, and room left
  for the type.
- Keep the type legible over images. Use a local scrim (a linear gradient 0 → 45–60% ink,
  only under the text block), or place the type on calm areas of the image (sky, wall).
  Check contrast at 4.5:1 for body and 3:1 for display.
- Keep image credits and captions out of the hero. Put them in a notes panel or a
  credits page, unless the caption is content (a documentary place name).

## Colour

- Respect the brand's proportions. If the guide says "Ink & Paper 70%, secondary 24%,
  accent 6%", lay out the page so the scene tones follow that ratio.
- Use one accent, with fewer than 8 occurrences per page.
- Dark scenes are for drama (proof, quotes, closing). Two or three per page is enough.
- Use paper, not pure white, and ink, not pure black, unless the brand specifies them.

## UI elements

- **Nav:** height 72–96 at 1920, logo 28–36px tall, links 15–16px, one CTA. Transparent over
  the hero; it gains a background only after scrolling.
- **Buttons:** pill or square per the brand, height 52–64 at 1920, label 16–17px, generous
  padding (28–36). There is one primary style. Secondary actions are text links with an
  animated underline.
- **Icons:** use one family and one stroke weight. Use as few as possible.
- **Forms:** large fields (64px+), labels above, and a clear focus state.

## Writing on the page

- Headlines are short (2–9 words), concrete and in the brand's voice.
- One idea per scene, at most about 40 words of body per scene on a homepage.
- Facts and figures must be real or held off-canvas as placeholders with a note. Never
  put `[Verify]` tags in the design itself.

## Mobile

Redesign the composition: stack scenes, keep full-bleed images full-bleed, keep the
display type huge (56–84px), turn horizontal galleries into swipe, and turn cursor
interactions into tap or reveal-on-view. Keep touch targets at 44px or more.
