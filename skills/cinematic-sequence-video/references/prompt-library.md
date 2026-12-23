# Prompt library

Order matters to the generator: continuity line first, then light and grade, then the camera move as a sentence that travels through the places, then the frame rules, then exclusions. Keep it in one paragraph per clip; the model weighs early lines more.

## Skeleton

```
One single continuous [aerial | tracking | dolly] shot, [N] seconds, absolutely no cuts, no scene changes, no fades; the light never changes and the horizon stays level.
Cinematic [wide | 35mm | 50mm] cinematography at [blue hour | golden hour | soft overcast | night with warm practicals]: [shadow colour] shadows, [mid colour] mid-tones, [highlight colour] highlights, low saturation, filmic [anamorphic | 2383 print] look, gentle depth of field with the [far horizon | background] softly out of focus. The [upper half | left third | centre] of the frame stays calm ([sky and haze | plain wall | water]); the subjects sit in the [lower half | right].
The move, in one unbroken glide at constant slow speed, seen from [high above at a gentle downward angle | eye level]: it opens [wide over PLACE 1 with DETAIL]. The camera glides [forward | along] and past [the edge | the door | the glass]; [PLACE 2 with DETAIL] comes into view and passes beneath; the glide continues [straight on | through the opening] and [PLACE 3 with DETAIL] appears, [lit how]; the camera finishes [rising into a very wide calm frame | holding on DETAIL].
Photoreal, ultra detailed, tripod-smooth, no motion blur, no shaking, no camera roll, no zoom, no cuts. No people [in the foreground | at all], no text, no logos, no graphic overlays, no abstract lines, no lens flares, no screens.
```

## Journeys that come up

### Corporate campus → energy infrastructure (route A, 20 s)

Stabilised cinema drone, blue hour, navy shadows / slate mids / taupe horizon haze. Opens high over a low glass headquarters with a reflecting pool; glides forward over fields; a substation with rows of towers passes beneath; a gas facility with round silver tanks and a dark compressor building appears; ends rising into a very wide frame. `cameraMotion: pushIn` on Seedance 2.5. The FPV variant of the same brief (`cameraMotion: fpvDrone`) produced near-misses with the glass façade, a pass between two towers and rolled horizons: beautiful, unusable under text.

### Office → window → city (route A, 8 s, for a "we watch the market" section)

Blue hour, high floor. Sharp foreground: printed contracts, a fountain pen, a glass of water on a dark table under a warm desk lamp. Out of focus: a consultant in a navy suit at the floor-to-ceiling window, the city and a distant substation glowing in taupe haze. Slow dolly sideways with parallax. Explicitly: no computer screens, no monitors, no phones. Same grade as the hero, so the two films sit on one page as one world.

### Boardroom → through the glass → infrastructure → clouds (route A, 30 s)

Seedance 2.5 takes a 30 s single prompt and keeps it one take when every chapter is written as a camera move with a timed beat: bright glass boardroom with three people (two seated, one standing at the glass), the gimbal glides between them and "passes straight through the glass with a soft bloom of sunlight and a brief motion blur", descends to a substation (sky in the upper half), "makes one smooth, complete 360-degree turn with motion blur" and faces the gas facility, then "pulls back and rises in reverse ... into a thin layer of soft, bright white clouds". The turn comes out as a banked spin with blur (horizon tilts for ~3 s): fine when the client asks for a spin, and the phrase for the previous chapter should lift out inside the blur. Without `cameraMotion` the spin stayed on the horizon; with `pushIn` it became a top-down roll. For a client who rejects dark frames, write "bright, airy, high-key ... soft late-afternoon sunlight, clear crisp air" and exclude haze, fog, mist, smoke, steam and dust by name; the same brief at blue hour measured YAVG 53–80 in the room and was rejected as too dark.

### Product on a stage (automotive, watches, audio)

Studio or dusk exterior. One light source with a soft, large reflection travelling along the body as the camera orbits 30–60° at constant speed. Graphite shadows, neutral mids, warm chrome highlights. Depth of field shallow enough that the far end of the object softens. Nothing in the frame but the product, the floor reflection and haze. Say "the reflection travels along the body" so the generator animates the light, not the object.

### Interior walk-through (hotel, showroom, headquarters)

Gimbal at chest height, 35mm, slow forward glide through a doorway into the main space, then a gentle crane up. Practicals warm, daylight cool, one of them dominant. Ask for "empty of people" unless the brand is hospitality, in which case two figures far back, out of focus, no faces.

### Route B chapter set (faers-style)

Write each chapter as its own 6–10 s prompt sharing the same first two lines (continuity, light and grade), and design the join in the prose:
- Chapter 1 ends: "the camera pushes toward the open entrance until the doorway fills the frame".
- Chapter 2 starts: "the shot opens inside the doorway, the same warm light behind the camera, and glides down the hall toward the far opening".
- Chapter 2 ends: "accelerates toward the far door until the light fills the frame".
- Chapter 3 starts: "opens in bright haze that clears within one second to reveal…".
Then join with `scripts/stitch-passthrough.sh` using `fadewhite` for the haze joins and `fadeblack` for a designed black-out.

## Exclusion list (paste into every prompt)

no text, no logos, no watermark, no graphic overlays, no abstract light lines, no holograms, no UI, no lens flares, no lens streaks, no computer screens, no monitors, no phones, no readable faces, no people in the foreground, no camera roll, no shaking, no zoom, no cuts, no fades, no scene changes.

## Words that work

- "one single continuous shot", "the light never changes", "horizon stays level", "constant slow speed", "tripod-smooth", "heavy gimbal", "cinema drone".
- "gentle depth of field", "the far horizon softly out of focus", "sharp foreground on X".
- "low saturation", "filmic anamorphic look", "muted", "desaturated shadows, warm muted highlights".
- "thin band of warm haze on the horizon" (gives depth and a calm text zone).

## Words that hurt

- "epic", "dramatic", "dynamic", "futuristic", "high-tech", "energy flowing": they bring flares, lines and holograms.
- "fast", "FPV", "swooping", "dive": roll and near-misses.
- "vibrant", "colourful", "glowing": saturation above 35.
- "office" alone: brings monitors. Say what is on the desk instead.
