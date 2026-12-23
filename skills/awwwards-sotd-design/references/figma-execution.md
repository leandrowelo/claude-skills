# Figma execution recipes

Mechanics live in `figma-use` (mandatory before every `use_figma`), plus
`figma-generate-design` and `figma-use-motion`. This file covers what those skills
don't: how to get award-level visual results through the Plugin API.

## Contents
1. File setup
2. Brand assets into Figma
3. Images: upload, full-bleed, crops, scrims
4. Masks and windows
5. Type at display scale
6. Scenes, stickiness and prototypes
7. Motion timeline
8. Verification crops

---

## 1. File setup

- Put scenes and explorations on the design page, components on a UI page, and source
  images on an Images page.
- If the file already has old tokens from another project, create a new prefixed
  collection (`<Brand> / Color`, etc.) and never mix the two.
- Make the brand palette variables first, with the exact hex values from the guide,
  then the semantic layer (`bg/paper`, `text/ink`…). Create text styles from the brand
  type scale.

## 2. Brand assets into Figma

- **Logo SVG:** `upload_assets` with `image/svg+xml` imports editable vectors onto the page.
  Then `createComponentFromNode` → `Logo / Primary` and bind fills to `text/ink` (or
  paper for the inverse variant). Never retype the wordmark in a font.
- **Brand photography:** upload at full resolution (PNG or JPG, at most 10MB each, and at
  most 60 per `upload_assets` call). Record each returned `imageHash` in your notes;
  later scripts set `fills = [{type:'IMAGE', imageHash, scaleMode:'FILL'}]`.
- Downscale anything over 10MB locally first (Pillow, quality 90, long edge 3840).
- **Slides or presentation SVGs** are references, not assets. Render them to PNG to look
  at them.

## 3. Images: upload, full-bleed, crops, scrims

- Full-bleed: make the scene a frame 1920 wide with `clipsContent = true`, and put the
  image rectangle at x=0, y=0 at the frame size, or larger for parallax room (+10%).
- To control the crop: `scaleMode:'CROP'` with `imageTransform` (a 2×3 affine matrix in
  0–1 space). For example `[[0.8,0,0.1],[0,0.8,0.05]]` zooms 125% and shifts.
  `FILL` centre-crops.
- Scrim for legibility: add a rectangle above the image with a `GRADIENT_LINEAR` fill,
  ink at 0 opacity → ink at 0.55, covering only the text area plus about 200px.
  Gradient transform for bottom-up: `[[0,1,0],[-1,0,1]]`.
- Grade consistency: put a `SOLID` overlay with `blendMode:'MULTIPLY'` or `'COLOR'` at
  6–12% in the brand's warm tone on top of the images to unify mixed sources.
- Monochrome version of a photo: duplicate the rectangle and set the image paint
  `filters: {saturation: -1, contrast: 0.1}`.

## 4. Masks and windows

- A shape mask: put the vector (for example the logo symbol, scaled to 600px) and the
  image in a group or frame, then set the vector `isMask = true`. The mask must be the
  bottom-most child, and the content sits above it.
- For a mask "window" over a monochrome photo, stack three layers in one frame:
  monochrome full-bleed, then the mask group (symbol mask + colour image aligned to the
  same coordinates), then the type.
- To animate the window, keyframe `SCALE_XY` on the mask group (1 → 4) with
  `figma-use-motion`. Prototype version: two variants (small and full) with Smart
  Animate on scroll or click.

## 5. Type at display scale

- Load the font, then set `fontSize` 180–360. Resize the text box to the column span
  with `textAutoResize = 'HEIGHT'`, and break lines manually with `\n`.
- Mixed styles in one headline: `setRangeFontName(start, end, {family, style:'Italic'})`.
- Tracking at display size: `letterSpacing: {unit:'PERCENT', value:-3}`. Leading:
  `lineHeight: {unit:'PERCENT', value:92}`.
- Type over an image: set text fill to paper, add a scrim (section 3) and check the
  screenshot at 1:1.
- To let type cross an image (in front of some parts, behind others): duplicate the text,
  put one copy above and one below the image, and mask the top copy with a shape that
  follows the subject.

## 6. Scenes, stickiness and prototypes

- Build each scene as a direct child frame of the page frame (vertical auto layout, item
  spacing 0). Name them `Scene 01 / Hero — Window`, and so on.
- Fixed nav: make it the last child, absolutely positioned, with
  `pageFrame.numberOfFixedChildren = 1` (re-append it after adding scenes).
- Interactive components (hover, press, tabs, toggles): build variants with identical
  layer names, then `setReactionsAsync` with `CHANGE_TO` + `SMART_ANIMATE`.
  - `ON_HOVER` for hover.
  - `AFTER_TIMEOUT` for auto-advance. Chain Start → Run phases to animate a progress bar
    over N seconds.
  - Nested-layer `ON_CLICK` to jump between variants.
- When a variant is cloned, `componentPropertyReferences` are lost: rebind TEXT and BOOLEAN
  properties on the clones.
- Swapping an instance's variant resets text bound to a property: re-apply
  `setProperties` with the label after the swap.
- Page-to-page and language switches: `NAVIGATE` with `DISSOLVE` 0.4s. Set
  `page.flowStartingPoints`.

## 7. Motion timeline

- `figma-use-motion`: keyframes on descendants of the top-level frame only. The page
  frame shares one timeline, so use it for the hero intro.
- `TextStagger` on the hero headline: WORD grouping, from bottom 28–40px, opacity 0 and
  blur 8–12, overlap 50–60%, about 1s.
- The image settles with `SCALE_XY` 1.12 → 1 over about 1.6s with a custom bezier
  (0.16, 1, 0.3, 1).
- Write a separate motion spec (text or a notes frame) for scroll-linked behaviour,
  since Figma can't scrub timelines on scroll.

## 8. Verification crops

- After each scene, `get_screenshot` that scene at `maxDimension` 1920 (1:1) and look at
  it as a viewer: legibility, crop, scale, noise.
- For the full page, screenshot it in viewport slices. One tall screenshot at 400px wide
  hides every defect.
- Before declaring done, read back the font families used, the count of image fills and
  their sizes, and confirm that no placeholder or `[Verify]` text is on the canvas.
- **Re-shoot every scene you touched after a fix.** Common regressions:
  - Resizing a text node inside an auto-layout row can lock the *row* to a fixed width,
    so siblings get clipped. Re-set the row to `FILL` and check its width.
  - A FILL text inside a HUG column collapses to a sliver. Give the column a fixed width
    first.
  - Glyphs missing from the display font fall back to emoji. "↗" in Newsreader is an
    example. Use arrows from the UI font, or plain "→".
- Absolute "hover preview" images inside auto-layout rows are clipped by default. Set
  `clipsContent = false` on the row and its scene, and keep the preview in a gutter
  where it doesn't cover text.
