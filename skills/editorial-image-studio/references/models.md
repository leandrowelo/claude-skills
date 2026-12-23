# Model routing (Magnific MCP)

Costs are credits per image from `simulate_cost`, checked 2026-10-08. They change: run `simulate_cost` with the real arguments before every round, and `images_models_list` if a slug stops working.

## Naming trap

The Nano Banana models do not appear in `images_models_list` searches, but their slugs work:

| Name | Slug | Cost |
|---|---|---|
| Nano Banana 2.1 | `imagen-nano-banana-2-1` | 1K 65 · 2K 100 · 4K 220 |
| Nano Banana 2 (flash) | `imagen-nano-banana-2-flash` | ~75 |
| Nano Banana Pro | `imagen-nano-banana-2` | ~75 default · 4K 150 |

`imagen-nano-banana-2` is **Pro**, not "2". Do not mix them up.

## Photography

| Model | Slug | Best at | Watch out for | Cost |
|---|---|---|---|---|
| **Nano Banana 2.1** (default) | `imagen-nano-banana-2-1` | Long prose briefs followed closely; casting, styling and set detail; up to many `image` references for cast, product and the approved hero; consistent series; instruction edits ("same frame, now at dusk") | Default skin can drift glossy: ask for "natural skin texture with visible pores, no retouch gloss". Restate the look bible every frame | 2K 100 |
| Nano Banana Pro | `imagen-nano-banana-2` | Hardest composites, many references, legible text in scene (a magazine cover line, a shop sign) | Slower; use when 2.1 fails on reasoning-heavy scenes | ~75–150 |
| Seedream 5 Pro | `seedream-5-pro` | Photoreal micro-detail, composition discipline, custom sizes up to 16:1 (panoramic banners), product and character references | Can look "commercial clean": push grain and film stock for editorial | 2K 100 |
| Seedream 4.5 | `seedream-4-5` | 4K native photoreal | — | check |
| Flux.2 Max | `flux-2-max` | Skin, fabric weave, brushed metal, film texture | Weaker at complex multi-person staging | 2K 195 |
| Flux.3 Image | `flux-3-image` | 4K native, top texture (beta, may be private) | Expensive | 4K 550 |
| Luma Uni-1.1 | `luma-uni-1` | Cinematic stills, mood | — | check |
| Magnific One | `magnific-one` | An aesthetic picture from a few words | It discards your art direction: prompt in the user's own words only. Brand kits force this model | 2K 180 |

## Illustration

| Model | Slug | Best at | Cost |
|---|---|---|---|
| Recraft V4.1 | `recraft-v4-1`, `tier: pro` (or `mid` for drafts) | Flat vector-style illustration, geometric systems, editorial illustration, clean edges, limited palettes | pro 175 · mid 60 |
| Recraft V4 Pro Vector | `images_generate_svg` | True SVG output for logos, icons, geometric posters | 375 |
| GPT 2.5 | `gpt-2-mini`, `quality: high` | Strict geometry, grids, isometric diagrams, typography and text in the image, transparent PNG | high 2K 600 (use `medium` to explore) |
| Nano Banana 2.1 | `imagen-nano-banana-2-1` | Painterly and organic media (gouache, ink, cut paper), style transfer from a reference artwork the user owns | 2K 100 |
| Seedream 5 Pro | `seedream-5-pro` | Rich organic illustration, 3D-illustration hybrids | 2K 100 |
| Mystic 2.5 Fluid | `mystic-2-5-fluid` | Fluid, painterly, atmospheric | check |

To vectorize a raster that already looks right: `images_to_svg` with its creation identifier.

## Reference types in `images_generate`

- `image`: any creation (an uploaded product photo, an approved hero frame, a model's photo the user has rights to). Use for consistency across a series.
- `style`: a creation used only for look (grade, light, texture), or a library style LoRA.
- `character` / `product` / `locations`: library assets from `library_list`, not creations.
- Local files: `creations_request_upload` + `creations_finalize_upload`. URLs: `creations_upload_image`. Never pass a raw URL as an identifier.

## Ratios and resolutions by use

| Use | Ratio | Resolution |
|---|---|---|
| Instagram feed editorial | 4:5 | 2K |
| Story / reel cover | 9:16 | 2K |
| Website hero | 16:9 or 21:9 | 2K, upscale 2x |
| Magazine page / lookbook | 2:3 or 3:4 | 2K, upscale 2x–4x for print |
| Billboard / OOH | custom width/height on Seedream 5 Pro | 2K then upscale 4x |
| Poster / art print | 2:3, 3:4 | 2K–4K, upscale 4x |

## Upscale settings that respect the image

- Photography: `mode: ultra-photo`, or `mode: creative` + `optimised: FilmAndPhotography` (faces: `SoftPortrait`) + `presets: subtle` + `creativity` 0 to 2.
- Illustration: `mode: creative` + `optimised: ArtAndIllustration` + `presets: subtle`.
- Never `wild` or high `creativity` on products, logos, faces or geometric work: it invents detail and warps edges.
