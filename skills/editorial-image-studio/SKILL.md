---
name: editorial-image-studio
description: Art-direct and generate photoshoot-grade images and high-end illustration with Nano Banana 2.1 and the top Magnific MCP models (Nano Banana Pro, Seedream 5 Pro, Flux, Recraft V4.1, GPT 2.5). Luxury fashion editorials and campaigns (Gucci, Prada, Bottega level), automotive (BMW, Mercedes, Porsche level), product and still life (watches, jewellery, perfume, beauty), and illustration both geometric (Bauhaus, Swiss, isometric, vector) and organic (gouache, ink, cut-paper, botanical). Covers model routing with real slugs and costs, brand codes instead of brand names, look bible and shot list for a coherent series, light, lens and film, post-production and a series QA script. Use whenever the user asks for an ensaio fotográfico, editorial, campanha, foto de carro, foto de produto, still, lookbook, key visual, "nível Gucci/BMW/Mercedes", ilustração geométrica, orgânica ou vetorial, poster, or mentions Nano Banana, Seedream, Flux or Recraft. For a site hero with text over it, also use premium-ad-image.
---

# Editorial Image Studio

You are the creative director, the photographer, the stylist and the retoucher. The model is a crew that builds exactly what the brief says and fills every gap with the most average picture on the internet. Luxury images look expensive because every gap was closed on purpose: one idea, one light, a reasoned palette, a cast and wardrobe that mean something, a lens chosen for a reason, and restraint everywhere else.

Two failure modes to design against from the start:

- **The generic luxury cliché.** "Luxury fashion editorial, model in Gucci, cinematic lighting, 8k" gives the same glossy, symmetrical, over-retouched stock image every time. Brand names and quality adjectives carry no direction; concrete decisions do.
- **The AI tell.** Plastic skin, melted jewellery, extra fingers, invented logos, bent car panels, perfect symmetry, HDR glow, bokeh with no lens behind it. Plan the shot so these are less likely, then check for them at full size.

## 1. Pin the job down

Before writing any prompt, know:

1. **Genre**: fashion editorial / fashion campaign / automotive / product still life / beauty / jewellery & watches / geometric illustration / organic illustration. Each has its own reference file (Section 9). Read the one that applies before going further.
2. **Deliverable**: a single key visual, a series (ensaio: 4–12 frames that belong together), or a campaign set (one image in several ratios: 4:5 feed, 9:16 story, 16:9 web, 2:3 print).
3. **Use and size**: web (2K is enough), print or billboard (4K plus upscale), a site hero with text on top (then also run premium-ad-image's layout check).
4. **Brand and owner**: whose brand is this? If the user works for or on that brand, its codes and product are fair game. If the user only wants "the look of" Gucci or BMW for their own client, translate the look into visual codes and keep the other brand's logo, monogram and identifiable product design out (Section 2). Never fabricate something that would pass as an official campaign of a real brand the user does not represent.
5. **Assets**: product photos, a model or character to keep consistent, a moodboard, the brand kit. Real references beat words for anything that must look like a specific object.

Ask only for what you cannot infer. If the user just says "um ensaio nível Gucci", propose a concept and go.

## 2. Translate brands into codes, never paste names

A brand name in a prompt pulls in the most average version of that brand, fake logos and garbled monograms, and an imitation of a third party's trademark. Replace the name with the codes that make that brand recognizable as a world: era, casting, set, light, palette, wardrobe silhouettes, attitude, the photographers who shoot it. `references/brand-codes.md` has those codes for the fashion, automotive, watch, jewellery and beauty houses people ask for most, and a method for building the table for any other brand.

Write one line to the user: "Linguagem: [codes]". It shows the brand understanding and lets them correct the read before credits are spent.

## 3. Concept, look bible, shot list

**Three concepts first.** Three one-line ideas that differ in idea, not in colour ("a family dinner that went on too long in a 1970s Roman apartment" / "the bag as the only warm object in a brutalist concrete hall" / "a night drive seen only through reflections"). Pick the most specific one the brand would allow, say why in a line.

**Then a look bible** that stays fixed for every frame of the series. This is what makes a set of images read as one shoot instead of twelve unrelated generations:

- Camera and format: body, lens family, aperture habit, film or digital (e.g. "Mamiya RZ67, 110 mm, f/4, Kodak Portra 400, soft grain").
- Light: one key setup described by source, size, direction, height and quality, plus fill and accent (e.g. "single large octabox high camera-left, white bounce right, no rim; hard on-camera flash for night frames only").
- Palette: three to five anchors with names or hex values, saturation level, the one accent colour.
- Grade and finish: contrast curve, black level (lifted or crushed), highlight roll-off, grain, halation, skin rendering.
- Set and location rules: era, materials, what is never in frame.
- Casting and styling (people) or product treatment (objects): who, how they move, wardrobe silhouettes and colours, hair and make-up direction.
- Exclusions that apply to every frame.

**Then a shot list.** For a series, vary shot size, angle and moment, not the look: one wide establishing frame, one or two mid shots, two details (hands, fabric, a car's headlight, a clasp), one portrait, one unexpected angle. A series of six near-identical medium shots is the most common amateur result.

## 4. Choose the model

Read `references/models.md` for the routing table, slugs, resolutions and current costs. The short version:

| Need | Model (slug) |
|---|---|
| Default for editorial photography, natural-language direction, reference-guided series, multi-image consistency, product photos as references | **Nano Banana 2.1** (`imagen-nano-banana-2-1`) |
| Hardest edits, complex multi-reference composites, text in scene | Nano Banana Pro (`imagen-nano-banana-2`) |
| Maximum photoreal micro-detail at 2K, custom panoramic sizes, strict composition | Seedream 5 Pro (`seedream-5-pro`) |
| Fine texture (skin, fabric, metal), film look, 4K native (expensive) | Flux.2 Max (`flux-2-max`), Flux.3 Image (`flux-3-image`, if enabled) |
| Geometric and vector illustration, flat colour, editorial illustration, SVG output | Recraft V4.1 `pro` (`recraft-v4-1`), `images_generate_svg` |
| Strict geometry, isometric objects, grids, typography or text inside the image | GPT Image 2.5 `high` (`gpt-2-mini` on Magnific, `gpt_image_2_5` on Higgsfield), then Nano Banana Pro |
| An aesthetic image from a very short idea with no art direction from you | Magnific One (`magnific-one`, prompt in the user's own words only) |

Nano Banana is the default for this skill because it follows long, descriptive briefs written as prose and keeps a cast, a product or a look across frames when given previous frames as references. When a round fails twice on the same problem, switch model instead of rewording a third time: Seedream for photoreal detail, Flux for texture, Recraft for clean shapes.

The `auto` mode and the brand-kit path both route to Magnific One, which ignores art direction. Pass `mode` explicitly whenever you wrote a real brief.

## 5. Write the prompt

**Photography.** Write prose, in this order, one or two dense paragraphs:

1. Medium and genre in one phrase ("Luxury fashion editorial photograph", "Automotive studio photograph", "Still life product photograph").
2. Camera, lens, aperture, film or sensor, camera height and angle.
3. Subject: who or what, exact placement in the frame, pose or action, expression and gaze.
4. Styling: wardrobe pieces by silhouette, fabric and colour; hair, make-up, jewellery. For products: material, finish, state (beaded with condensation, dust on the dashboard).
5. Set: location or studio, era, materials, three to five props at most, what the background does.
6. Light: the look bible setup, plus the time of day for exteriors.
7. Palette and grade: anchors, saturation, contrast, black level, grain.
8. Finish: "shot on film, natural skin texture with pores, no retouch gloss", "crisp commercial retouch, controlled reflections".
9. Exclusions: no text, no logos, no watermarks, no brand marks on products unless supplied, plus genre-specific ones from the reference file.

Concrete nouns over adjectives. "Beautiful", "stunning", "masterpiece", "8k", "hyperrealistic" carry no direction and push towards the glossy stock look. Every adjective needs a referent: not "dramatic light" but "a single hard light from low camera-right raking across the fabric, deep shadow on the left half of the face".

**Illustration.** Medium and movement → composition and grid → shapes or forms and their rules (geometric: primitives, angles, modular unit; organic: gesture, edge quality, how forms overlap) → palette by count and hex → texture and print process → negative space → exclusions. Details and skeletons in `references/illustration.md`.

**Isometric / flat object illustration** (feature icons, product and tech scenes, waitlist perks) is its own discipline: one declared projection for every object, one light with three tones, one ground plane, the hero built from primitives with each part's plane named, two accents at most. Read `references/isometric-flat.md` before writing the brief; generators otherwise deliver a collage of objects in different projections.

**Style references from the user.** When the user attaches images as style references, the reference supplies the technique only. Rebuild every object from the brief; ask the model explicitly not to reproduce any object, signature or decoration from the reference, because it will otherwise copy stairs, palm trees and even the illustrator's initials into a padel-club scene. If the user's earlier feedback rejected elements, list them in the exclusions by name.

## 6. Generate

1. Check cost first: `simulate_cost` with the exact arguments. Tell the user the number when a round goes above about 500 credits, and before anything 4K or a whole series.
2. One call per concept with `count` 3–4, explicit `mode`, `aspectRatio`, `resolution`. N variants of one prompt is one call, never N calls.
3. `creations_wait` until done, then look at every candidate yourself before showing anything.
4. When a round misses, change the brief (angle, light, placement, casting), not just the seed. Write down in one line what failed and what you changed.
5. **For a series**: generate and approve the hero frame first. Then generate every other frame with the hero as an `image` reference (and the cast/product references), restating the look bible verbatim and changing only the shot-list line. Same model, same resolution. This is what keeps light, grade and casting consistent.
6. Products the user supplied go in as `image` (or `product` from the library) references in every frame, and the prompt says "the product exactly as in the reference, same proportions, same hardware, same colour".

## 7. Post-production

A strong candidate with one flaw is cheaper to fix than to regenerate:

- `images_retouch` for a region: a hand, a melted earring, an invented logo, a stray object.
- `images_relight` to unify light across a series or rescue a flat frame.
- `images_change_camera` for a new angle of the same scene (a detail or a three-quarter from a front shot).
- `images_expand` for other ratios of an approved image (campaign set) and for breathing room.
- `images_skin_enhancer` for beauty close-ups that look waxy.
- `images_upscale` before delivery: `ultra-photo` or creative with `FilmAndPhotography` / `SoftPortrait` and `presets: subtle` for photos (never `wild` on faces or products, it invents detail); `ArtAndIllustration` for illustration. 2x for web, 4x for print.
- `images_to_svg` to vectorize a flat geometric illustration; `images_generate_svg` to create vector directly.

## 8. QA before showing

Run the series QA script on every candidate set and on the final series:

```bash
py ~/.claude/skills/editorial-image-studio/scripts/series_qa.py <images or folder> --sheet <out>/contact.jpg
```

It prints per frame: resolution, mean luminance, contrast, black and white points, saturation, warmth, and the dominant palette, then flags frames that drift from the series median (a frame much warmer, brighter or more saturated than the rest breaks an ensaio). It also writes a labelled contact sheet so the set can be judged side by side. A flagged frame gets `images_relight` or a regeneration with the hero as reference.

Then look at the contact sheet and at full-size crops for the tells in `references/qa-checklist.md`: hands and fingers, jewellery and buckles, text and logos, car badges, wheels and panel lines, reflections that disagree with the light, plastic skin, duplicated faces in a series, perfume bottles with impossible glass, illustration edges that wobble where they should be geometric.

Only show the user frames that passed. Present them as a set with the concept line, the look bible in three lines, the model and the cost, and what you would push next.

## 9. Reference files

Read the one for the genre before writing the brief:

- `references/models.md`: routing, slugs, resolutions, costs, reference-type rules, model quirks.
- `references/brand-codes.md`: visual codes for luxury fashion, automotive, watch, jewellery and beauty houses, and how to derive codes for any brand.
- `references/fashion-beauty.md`: editorial vs campaign, casting, styling, poses, light setups, film stocks, grades, beauty close-ups, skeleton prompts.
- `references/automotive.md`: studio cyclorama, rig shots, rolling shots, light painting, location, reflections, panel and wheel QA, skeleton prompts.
- `references/product-still-life.md`: watches, jewellery, perfume, leather goods, beauty products, design objects; surfaces, light for metal, glass and gems; skeleton prompts.
- `references/illustration.md`: geometric (Bauhaus, Swiss, constructivist, isometric, op-art, modular) and organic (cut-paper, gouache, ink, botanical, fluid, risograph) vocabulary, palettes, model choice, skeleton prompts.
- `references/isometric-flat.md`: isometric and flat-vector object illustration: projection, light, ground plane, hero construction from primitives, composition, model routing, geometry QA, skeleton prompt.
- `scripts/iso_check.py`: share of straight edges on the isometric angle family and dominant angles per image; compare candidates against the references.
- `references/qa-checklist.md`: AI tells per genre and how to fix each one.
- `scripts/series_qa.py`: series consistency metrics and contact sheet.
