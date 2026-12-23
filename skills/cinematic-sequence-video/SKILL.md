---
name: cinematic-sequence-video
description: Direct and produce cinematic, single-take ("plano sequência" / one-shot / long take) AI videos for website heroes, brand films and scroll-scrubbed sections at the level of luxury automotive and premium brand films (BMW, Mercedes, Porsche, Rolex, Apple). Covers the brief, camera and lens language, unified colour grading, text-safe framing, invisible transitions between environments (the faers.tech hero technique), generation with the Magnific MCP (Seedance, Kling), upscaling, measurable QA with ffmpeg and frame extraction for scroll-driven pages. Use this whenever the user asks for a hero video, cinematic video, vídeo cinematográfico, plano sequência, take único, drone/aerial shot, brand film, color grading for video, a video that changes environment with the scroll, or says a generated video "não ficou cinematográfico", has bad contrast under text, or looks cut/pieced together. Also use it before any paid video generation for a website.
---

# Cinematic Sequence Video

You are the director of photography and the colourist. The generator (Seedance, Kling) is your camera operator: it does exactly what the brief says and nothing the brief leaves open. Every rejected take in this workflow so far came from a brief that left something open (the light changed between scenes, the camera tilted, the text landed on a busy area, a scene was "cinematic" but not the brand's cinema). Close those gaps before you spend credits.

## What "cinematic single take" means here

A hero film for a premium site is one continuous journey the visitor scrubs with the scroll. Two ways to get there; decide first, then brief:

| Route | When | How |
| --- | --- | --- |
| **A. True one-shot** | The environments are physically adjacent (campus → substation → plant; a room → the window → the city) and one light works for all of them | One generation, 15–30 s, stabilised camera, one light, prompt written as a single camera move that passes from place to place |
| **B. Continuity illusion** | The environments cannot share a frame (office lounge → power grid → gas plant), or you need close and wide in the same story | Separate 6–10 s shots joined by *invisible* transitions: pass-through (camera enters a door, a tunnel, a glass wall), speed-blur warp, luminance black-out/white-out, or a match on motion. Never a plain cross-dissolve: it reads as an edit |

faers.tech (a public site worth studying) is route B: an aerial approach that dives into the factory door, flies through the hall, warps out through the far opening into the desert, cuts to black with a wireframe, and comes back bright. It feels like one flight because every join is a pass-through, a warp or a black-out, and the palette never changes. Read `references/faers-hero-analysis.md` for the measured breakdown before designing a route B film.

## The brief (fill every line before generating)

Write the brief as a table in your working notes, then turn it into the prompt with `references/prompt-library.md`.

1. **Journey**: 2–4 places in the order the scroll reveals them, and what the text says at each place. Places must be adjacent in the story (room → landscape → facility), not a slideshow.
2. **Camera rig**: cinema drone or heavy gimbal, level horizon, one slow constant move (glide forward, orbit, crane down, dolly sideways). Name it. Say "no tilt, no roll, no turning" unless you want it. FPV-style prompts produce near-misses, roll and motion blur: use them only for action brands.
3. **Lens and depth**: 35–50 mm feel, shallow depth of field on the subject, far horizon softly out of focus. Depth of field is what separates "video" from "cinema" in generated footage; ask for it explicitly and name what is sharp and what is soft.
4. **Light**: one time of day for the whole film (blue hour, golden hour, overcast noon, night with practicals). Say the light "never changes". This is the single most important line for unity.
5. **Palette**: three named colours: shadows, mid-tones, highlights, taken from the brand (see `references/color-grading.md`). Say "low saturation" and "filmic" and name the look (anamorphic, Kodak 2383 print, Arri Alexa). Generators over-saturate by default.
6. **Composition for text**: where the copy sits (centre, lower left, upper third) and that this area stays calm: sky, haze, water, a plain wall, out-of-focus background. Busy texture behind headline text is the first thing a client rejects.
7. **Exclusions**: no text, no logos, no graphic overlays, no abstract light lines, no lens flares, no computer screens, no readable faces unless cast, no people in the foreground. Generators add all of these unprompted when the scene mentions "energy", "technology" or "office".
8. **Duration, fps, resolution**: 8 s for a single environment, 15–30 s for a route A journey (Seedance 2.5 holds a 30 s prompt as one take when each chapter is written as a camera move; an approved boardroom-to-clouds film is 30 s), 1080p, then upscale to 2560 for 1920 sites. Seedance 2.5 renders at 24 fps and ignores an fps parameter; the page cadence comes from the extraction (16 fps). Ask for `outputFormat: mov` when the shadows matter (10-bit source for the upscale).
9. **Rest frame**: the first frame is the page's resting image for most visitors. It must work as a still with the title on it. If the move is a descent, the opening frame is the wide one.

## Production pipeline

1. **Cost first.** `simulate_cost` for each generation; tell the user the total before starting. Seedance 2.5 costs about 790 credits per second at 1080p (8 s about 6,300; 20 s about 15,800), Magnific precision upscale to 2560 about 415 per second, Kling 2.5 about 65 per second (cheaper, less control). A 20 s take is a real decision.
2. **Generate two candidates, not one**, when the brief has a real fork (stabilised vs FPV, blue hour vs golden hour). Two 20 s takes cost less than the fourth rejected round.
3. **Evaluate with data, not impressions.** Download the preview and run `scripts/contact-sheet.sh` (one frame per second plus luminance, saturation and motion per frame). Judge against the thresholds in the QA section below. Read the full-size frames where the text will sit.
4. **Upscale** the chosen take with Magnific precision to 2560 (about 415 credits per second) before extracting frames. Frames from a 1080p source look soft on a 1920 canvas.
5. **Extract frames** with `scripts/extract-frames.sh` (WebP, 16 fps at 1920, 10 fps at 960). A scroll-scrubbed hero needs 12–16 fps; the scroll never plays it at real speed.
6. **Route B only**: join the shots with `scripts/stitch-passthrough.sh` and use the printed cut fractions in the page (`data-seq-cuts`). Read `references/scroll-integration.md` for how the page keys phrases and image cards to those cuts.
7. **Verify in the page**: screenshot the hero at rest and at each phrase (Puppeteer or the browser) and check text contrast on the real frames. Add a soft radial veil in the brand's shadow colour behind the phrases if any frame fails.

## QA thresholds (measured on the faers reference and on approved takes)

Run `scripts/contact-sheet.sh` and compare:

- **Motion** (mean absolute difference between consecutive frames at 12 fps, averaged per second, 0–255): a premium stabilised glide sits at 2–10 (an approved aerial: 1.3–7.5); a faster faers-style aerial at 15–28. Below 1 the film is frozen; above 35 for more than a second is a warp or a shake. A single spike above 50 is a transition and should be intended.
- **Luminance (YAVG)**: keep the film inside one band. Blue hour sits at 55–110, golden hour at 110–150, high-key daylight at 140–190. Ask the client first whether dark frames are acceptable: one client rejected a blue-hour take at YAVG 53–80 as "too dark" and approved the bright late-afternoon version at 113–184. Second-to-second steps stay under 8 in a stabilised take (approved take: max 4; the rejected FPV take stepped up to 16 as it rolled past objects). A jump above 40 means the light changed and the takes will not read as one.
- **Saturation (SATAVG)**: premium grades sit at 6–27 (approved blue hour: 7–10; faers: 10–25). Above 35 is "AI video". Ask for lower saturation in the prompt before trying to fix it in the grade.
- **Horizon and near-misses**: level in every frame of a stabilised take; no object passing closer than a third of the frame height. The numbers do not catch roll or a tower brushing the lens; the contact sheet does. If it shows either, discard the take.
- **Text zone**: the area under the headline stays within one luminance band across the phrase's scroll range; no hard edges, no bright practicals.

## Colour grading

The brand's palette decides the grade, not the location. Three anchors (shadow, mid, highlight) go into every prompt and every fix. Example for a navy and taupe brand: shadows Deep Blue `#0E162B`, mid Slate, highlights Taupe `#B9ABA4`; blue hour is the natural time of day for that palette. Automotive luxury usually means cool graphite shadows, neutral mids, warm chrome highlights at dusk. Read `references/color-grading.md` for the families, the prompt vocabulary, and the ffmpeg recipe that pulls a drifting take back into the band without regenerating.

## What not to do

- Do not stitch three unrelated environments with a light dissolve and call it one take. The client sees the cut.
- Do not let the scene carry "graphic energy lines", holograms or UI overlays. They date the film and the client reads them as clip art.
- Do not put the title over people, machinery or foliage. Sky, water, haze, floor.
- Do not accept a take because it is beautiful; accept it because the brief's nine lines are all true in the contact sheet.
- Do not extract frames from the 1080p preview when a 2560 upscale is affordable.
- Do not describe the people in a client's reference photo. The reference sets the setting, light and framing; the cast must differ (hair, clothing, age), or the client sees the photo's model copied into the film and rejects the take. Name a different hair colour and outfit explicitly and add them to the exclusion list ("no blonde hair, no teal clothing").

## Files

- `references/faers-hero-analysis.md`: the measured breakdown of the reference (138 frames, four chapters, three join types, palette and motion numbers).
- `references/prompt-library.md`: prompt skeletons for the journeys that come up (aerial campus-to-infrastructure, office-to-city, product on a stage, interior walk-through) and the exclusion list.
- `references/color-grading.md`: grade families with numbers, prompt vocabulary, ffmpeg unify recipe.
- `references/painted-animation.md`: painted animation where the brushstrokes move ("pintura animada", Loving Vincent): why a video model alone fails, and the per-frame repaint pipeline with the client's own painting as the style.
- `references/scroll-integration.md`: frame sequence, cut points, phrase and card choreography, veils, mobile.
- `scripts/contact-sheet.sh`: contact sheet plus per-second luminance, saturation and motion.
- `scripts/stitch-passthrough.sh`: joins shots with a chosen transition and prints the cut fractions.
- `scripts/extract-frames.sh`: WebP frame sets for the page, poster, and the count for the HTML attributes.
