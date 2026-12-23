---
name: premium-ad-image
description: Art-direct and generate premium advertising and campaign images at the level of BMW, Mercedes-Benz, Porsche, Audi, Apple and luxury real-estate campaigns — website hero backgrounds, landing-page and ad visuals, key visuals, banners and social ads that carry a headline, a form or a product. Layout-aware: the image is composed around where the copy and UI will sit, so the subject never ends up behind the text or the form. Covers the brief, safe zones, composition, light, lens, colour grade, casting, exclusions, generation with the Magnific MCP (Seedream, Nano Banana, upscale, retouch, expand), a measurable layout check script and delivery into Figma or the site. Use this whenever the user asks for an image, foto, imagem publicitária, key visual, hero image, background image, imagem de fundo, campaign or ad visual, "imagem bonita", "nível BMW/Mercedes", or says a generated image is generic, too dark, "AI-looking", or that the main part is hidden behind the text. Use it before any paid image generation for a site or ad.
---

# Premium Ad Image

You are the art director and the photographer. The generator is a camera crew that builds exactly what the brief says and fills every gap with clichés. Campaign images for premium brands look the way they do because nothing was left open: one idea, one light, a controlled palette, a subject placed where the layout leaves room for it, and empty space that is truly empty.

The most expensive mistake in this workflow is a beautiful image that dies in the layout: the subject sits where the headline or the form goes, and a dark scrim then has to save the text. Compose for the layout first, prettiness second.

## 1. Map the layout before anything else

Get the real frame: width × height and where every overlay sits (headline block, form card, nav, logos, CTA). Take it from the Figma frame or the page, not from memory. Write the zones as fractions of the frame:

- **Covered zones**: where copy or UI will sit. The image there must be calm: low detail, one luminance band, no faces, no subject. Behind white text it must be mid-to-dark; behind a light card it does not matter (it is hidden).
- **Stage**: the zone that stays visible. The subject, the story and the detail live here, and nowhere else.
- **Crop margin**: the image will also be cropped (mobile portrait, tablet, social formats). Note which part survives each crop. If one image cannot serve both, plan a second ratio instead of compromising the first.

Then pick a staging pattern from `references/layout-composition.md`. The patterns that solve "copy bottom-left, form bottom-right": the **foreground plate** (a soft, empty surface — table, floor, water, lawn — fills the covered lower half, the scene happens above it), the **high horizon** (the subject is tall and lives in the upper half), or the **window frame** (an architectural opening frames the subject in the stage zone).

Run `scripts/layout_check.py` with the zones on every candidate (Section 5). It overlays the layout and measures detail and luminance per zone, so "the subject is behind the form" is caught before it reaches Figma.

## 2. Three concepts, then one brief

Write three one-line concepts that connect the brand's message to an image (not three variations of the same picture). Pick the most specific one that the client's guidelines allow, and say it to the user in one line. Then fill the brief; every line becomes part of the prompt:

1. **Purpose and message**: what the visitor should feel in one second ("light, trustworthy, someone has this under control").
2. **Client guidelines**: everything the client asked for or forbade, verbatim (brighter, no fog, only electricity and gas, B2B, no private homes…). These outrank taste.
3. **Shot**: shot type and camera height (eye level, table height, low angle), lens feel (24 mm architecture, 35 mm lifestyle, 50–85 mm portrait/product), verticals corrected for architecture.
4. **Subject and placement**: what is the subject, and its position in the frame in thirds or percentages, matching the stage zone. Name what fills the covered zones ("the empty, softly out-of-focus table top fills the lower 45 %").
5. **Environment**: materials and objects, few and specific (light oak, white plaster, taupe linen, floor-to-ceiling glass). Premium means fewer objects, better ones.
6. **Light**: one source and one time of day, its direction and quality ("soft morning daylight from large windows on the left, gentle fill, no hard shadows on faces"). Daylight, high-key, golden hour or dusk — never "dramatic lighting" without a direction.
7. **Depth**: what is sharp, what is soft. Depth of field is the difference between a campaign image and a stock photo.
8. **Palette and grade**: three anchors (shadows, mids, highlights) from the brand; "low saturation, natural skin, clean whites"; a film or camera reference if useful (Phase One, Hasselblad, Kodak Portra). See `references/prompt-library.md` for grade families.
9. **Casting** (if people): number, roles, age range, wardrobe colours from the brand palette, pose and action ("in conversation, not looking at the camera"). Never copy people from a reference photo: if the client sent one, name a different hair colour and wardrobe and exclude the reference's.
10. **Exclusions**: text, logos, watermarks, screens showing content, lens flare, fog, haze, smoke, clutter, plus everything the client forbade (for an energy brand selling only electricity and gas: no solar panels, no wind turbines, no heat pumps).
11. **Output**: ratio, resolution (2K minimum for a 1920 hero, 4K for retina or print), how many candidates.

## 3. Write the prompt in this order

Shot and camera → subject and its position → covered-zone content → environment → light → depth → palette and grade → finish ("premium advertising photography, crisp, natural, editorial") → exclusions. One paragraph, concrete nouns, no adjectives without a referent ("beautiful", "stunning", "8k" add nothing). Skeletons for office, architecture, infrastructure, product and portrait are in `references/prompt-library.md`.

## 4. Generate

- Check the balance and run `simulate_cost` first; tell the user the cost when it is above a few hundred credits.
- Default model: **Seedream 5 Pro** (photoreal, holds composition, 2K, about 100 credits per image). **Nano Banana Pro** for reference-guided work and edits that must keep the brand look. GPT image models are for layouts and text, not photography.
- One call with `count` 3–4 per concept. When a round fails, change the brief (composition, camera height), not just the seed.
- A good candidate with a flaw is cheaper to fix than to regenerate: `images_retouch` for a region (a stray object, a hand), `images_expand` to add sky or floor for the covered zones or another ratio, `images_relight` for the light, `images_upscale` before delivery.
- A previous approved image can be a `style` reference to keep a campaign consistent.

## 5. Judge with the layout, not in isolation

1. Run `py scripts/layout_check.py <image> --zones <zones.json> --out <preview.png>` for each candidate. It draws the overlays (a white text block and the card at their real positions) on a scaled copy, and prints per zone: mean luminance, luminance spread and detail (edge density). Pass criteria:
   - Covered zones under white text: luminance 40–140 after any scrim you plan, detail below 18, spread below 45.
   - Stage zone: detail at least 1.5× the busiest covered zone (`_stage_vs_covered_detail`). Calibrated on six energy-hero candidates the client rejected because the subject sat behind the copy and the form: all scored 0.14–1.14.
   - The whole image, high-key brief: mean luminance above 120. A scrim heavier than 0.5 navy over the stage defeats a "brighter" brief.
2. Look at the preview, then at the full resolution crops of faces, hands, text-like artifacts, window frames and verticals. Generated images fail at hands, signage, repeated windows, bent architecture and brand marks on devices (a laptop lid often gets an Apple or Microsoft logo). A small mark on a plain surface is fixed locally with a feathered patch from the neighbouring surface; larger defects go to `images_retouch`.
3. Place the winner into the real frame (Figma `upload_assets` onto the image node, or the page) and screenshot with the real UI. Only that screenshot is the verdict.

## 6. Deliver

- Version every file name (`hero-office-v1.jpg`, `-v2`): CDNs cache images for a year.
- Save the source next to the project assets (JPEG q85 progressive, or WebP), keep the generation prompt in the commit message or a sidecar note.
- Tell the user the concept, why it follows the client's guidelines, the cost, and what you would try next.

## Files

- `references/layout-composition.md`: staging patterns for common layouts, safe-zone recipes, mobile crops.
- `references/prompt-library.md`: prompt skeletons (office, architecture, infrastructure, product, portrait), light and lens vocabulary, grade families, the exclusion list.
- `scripts/layout_check.py`: overlay preview and per-zone metrics. Zones file format is in its docstring.
