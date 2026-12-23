# faers.tech hero: measured analysis (30 Sep 2026)

The hero of https://faers.tech/ is not a video element. It is a scroll-scrubbed **image sequence of 138 WebP frames at 1920×1080** served from Framer, painted as the page scrolls (about 20,800 px of page, the hero taking the first stretch). That matters for two reasons: the site never plays it at real speed (so 12–16 fps is enough), and every frame is a still the visitor can stop on.

Frames were captured in DOM order, assembled at 12 fps and measured with ffmpeg `signalstats` (YAVG 0–255, SATAVG 0–255) and `tblend=difference` (motion, mean absolute difference between consecutive frames).

## Chapters

| Frames | Content | Camera | YAVG | SAT | Motion |
| --- | --- | --- | --- | --- | --- |
| 0–36 | Aerial approach over the desert to a factory campus; the roof turns translucent and shows the interior (a rendered cutaway) | High aerial, gentle descent, slight orbit, always level | 130–147 | 13–27 | 14 → 28 (accelerating) |
| 37–72 | The camera reaches the front of the factory and enters through the open door; inside the hall, workers and machines; exit door glows at the far end | Push-in through an opening, then a slow glide down the hall | 83–122 | 4–14 | 14–20 |
| 73–88 | Speed-blur warp out through the far door into the desert; solar trackers appear | Warp (motion blur streaks), then a static wide | 104–139 | 7–11 | 24 → 7 |
| 89–108 | The solar tracker becomes a white wireframe on black; the wireframe rotates | Cut to black via wireframe | 20–48 | 0–3 | 53 spike, then 0.2–6 |
| 109–137 | Bright desert with the Dubai skyline in haze; slow drift, then hold | Wide aerial, nearly static | 183–192 | 19–22 | 29 spike, then 3–9 |

## What makes it read as one flight

1. **Every join is motivated by the camera, not by an edit.** The approach ends *inside* the door; the hall ends *through* the far door with a warp; the wireframe is a stylised fade to black; the return is a bright reveal. There is no cross-dissolve anywhere.
2. **One palette across five environments.** Sand, taupe, warm grey and a pale sky: shadows are warm grey, highlights are cream. Even the interior stays in the same family (grey steel with warm sunlight through the door). Saturation never exceeds 27 and averages about 12.
3. **Constant slow camera with one acceleration per chapter.** Motion sits at 14–28 during travel, spikes only at the two designed transitions (53 and 29), and drops below 6 when the page wants the visitor to read.
4. **Text lives in calm zones.** Headline copy sits in the centre over sand, sky or the hall floor, never over the workers or the machines.
5. **Haze and depth.** The far background is always hazed (sand in the air, warm overexposure at the door); the subject is sharp. The haze is what sells scale and distance in the wide shots.
6. **A wide rest frame.** Frame 0 is the widest, brightest frame of the first chapter: the campus small in a huge landscape with the title over the sky.

## What to take from it for other brands

- Build the journey as **places that connect through openings**: door, gate, glass wall, tunnel, bridge, the gap between two towers. The pass-through is the cheapest invisible join.
- Give each chapter **one acceleration** (a push-in or a warp) and a **hold** at the end for the copy.
- Keep the **luminance band** constant across chapters (here 83–147 while travelling; the black-out and the final high-key are deliberate exceptions used as punctuation).
- If a chapter must go dark, go all the way (a designed black-out with a graphic element) rather than a dim scene next to a bright one.

## Numbers to copy into a brief

- Travel motion: 16–28 (mean abs diff between consecutive frames at 12 fps, per-second average). This is a fast aerial; a slower premium glide (an approved take) measures 2–10 on the same scale and still reads as cinema because it never stops.
- Holds for copy: 4–6.
- Saturation: 10–25 average, never above 30.
- Luminance band per chapter: ±30 around the chapter mean.
- Frame count for a scrubbed hero: 120–340 frames, one frame per 15–20 px of scroll.
