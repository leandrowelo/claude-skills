---
name: ui-showcase-reel
description: Produce short vertical (9:16) social reels that present a UI / website / app design project — Instagram Reels, TikTok, Shorts, Behance/Dribbble case-study teasers — in the fast "website showcase" style: hard beat-synced cuts every 0.2–0.6 s, giant kinetic words, 3D card flips and rotations, floating screen swarms, browser/phone mockups that scroll, repeated-word stacks, a colour-palette and type-specimen moment, logo end card, music. Built from the real Figma screens (exported via the Figma MCP) and any existing project videos, rendered deterministically frame-by-frame from an HTML/CSS 3D stage with Puppeteer + ffmpeg (no After Effects). Use it whenever the user asks for a reel, reels, story, motion teaser, "vídeo para instagram apresentando o projeto", case-study video, showcase video or "vídeo no estilo dessa referência" for a design project, or attaches a reference reel to imitate.
---

# UI showcase reel

Goal: a 1080×1920, 30 fps, ~15 s MP4 (H.264 + AAC) that feels like a premium studio
showcase reel, made only from the project's real design, with zero explanatory text.

## 0. Workspace

`C:\Users\<user>\Projetos\<CLIENTE>\<CLIENTE>-reels` (client folder convention) with
`ref/ assets/ clips/ frames/ out/`. Install once per project:

```
npm init -y && npm i puppeteer-core ffmpeg-static ffprobe-static gsap
```

puppeteer-core drives the installed Chrome (`C:\Program Files\Google\Chrome\Application\chrome.exe`),
no 150 MB download.

## 1. Read the reference (never skip)

Run `node <skill>/scripts/analyze-ref.mjs <ref.mp4> ref/` — writes contact sheets (3 fps)
and the cut list (ffmpeg scene > 0.25). Write down, before designing anything:

- **cut rhythm**: cuts per second, where it accelerates (reference "website showcase"
  reels: ~40 cuts in 17 s, 0.2–0.6 s per shot, fastest near the end);
- **shot grammar** it uses (pick from the catalogue below);
- palette of the reel itself (high contrast: black / white / one loud accent);
- end card.

Look at the frames as images; the cut list alone does not tell you the style.

## 2. Collect the project material

- **Figma**: `get_metadata` / `use_figma` to list the page's top-level sections
  (name, y, height). Then ONE `get_screenshot` of the whole page with
  `maxDimension: 7000` (≈1250 px wide) and crop sections locally with Pillow using the
  Figma y/height × scale. 1250 px is enough for a 1080-wide video and saves ~20 calls.
- **Tokens**: read local colour variables / styles (`figma.variables...`) → the palette
  shot uses the real ramp (e.g. primary 50…950, gray 50…950). Read fonts with
  `getStyledTextSegments(['fontName'])` and load the same family from Google Fonts.
- **Logo**: find the nav/footer logo node and `exportAsync({format:'SVG_STRING'})`,
  replace fills with `currentColor` so it can be recoloured.
- **Existing videos**: probe with ffprobe; cut 0.5–1.2 s snippets to JPG sequences at
  30 fps (`clips/<name>/%04d.jpg`). Never play `<video>` in the renderer — seeking is
  not frame-accurate in headless Chrome; swap `<img>` frames instead.

## 3. Storyboard on the beat

Pick BPM first (120 BPM → beat 0.5 s = 15 frames). Every cut lands on a beat or half
beat. Structure for 15 s:

| time | role |
|---|---|
| 0–2 s | hook: kinetic words from the project's own taglines + a 3D swarm converging |
| 2–5 s | identity: logo stack / repeated wordmark, hero in a browser mockup turning 3D |
| 5–9 s | system: palette ramp, type specimen, cards flipping, diagonal grid of sections |
| 9–13 s | proof: page scroll inside mockups, project-video snippet, fast montage (accelerating cuts) |
| 13–15 s | end card: logo on brand colour, hold ≥ 1 s so it reads |

Only words that exist in the design (taglines, headings, the brand name). No captions,
no "Website for…" explanations unless asked.

### Shot catalogue (what the style is made of)

- **Kinetic word**: one giant word (200–420 px) filling the width, hard cut every beat,
  background flips black ↔ brand colour.
- **Word stack**: the wordmark repeated 6–10 rows, rows sliding alternately left/right.
- **Swarm**: 20–40 section thumbnails in 3D space (random rotateX/Y/Z, translateZ),
  camera dolly forward through them, they converge or explode.
- **Mockup turn**: browser or phone frame with a section, from rotateY 50°/rotateX 20°
  to flat, then its content scrolls fast (translateY on the long page image).
- **Card flip**: card rotateY 0→180 revealing the next screen on the back
  (`backface-visibility:hidden`).
- **Diagonal grid**: sections tiled in a grid rotated −20°, whole grid translating.
- **Palette**: vertical strips of the colour ramp sliding in staggered, then collapsing
  into chips; second ramp from the other side.
- **Type specimen**: "Aa" huge + alphabet + digits in the project font.
- **Zoom punch**: quick 1.0→1.08 scale + slight blur on the cut frame.
- **Montage**: 4–8 sections at 2–4 frames each, the accelerando before the end card.

## 4. Renderer (deterministic)

`stage.html` contains every scene as absolutely positioned layers in a 1080×1920 stage
and a single **GSAP timeline created paused**. Expose:

```js
window.renderAt = (t) => { tl.seek(t, false); swapClipFrames(t); return true; };
window.ready = Promise.all([document.fonts.ready, ...imagesLoaded]);
```

Rules: no CSS transitions/animations, no `Date.now()`, no random without a seed
(use a mulberry32 PRNG), `perspective` on scene containers, `will-change: transform`
only where needed. Each scene toggles `autoAlpha` on/off at its cut times (hard cuts).

Before the full render, check moments with `node <skill>/scripts/stills.mjs 0.2 0.7 2.4 …`
(copy it next to stage.html; writes `ref/stills.png`, prints page errors). Pick sample
times that are NOT mid-transition, or a flipping card edge-on looks like an empty frame.

Gotchas seen in practice:
- `fetch()` cannot read `file://` — load SVG/JSON with XHR (`--allow-file-access-from-files`).
- A child with `visibility: visible` shows even when its scene is hidden — clip frames must
  be hidden outside their own time window, not just inside a hidden parent.
- Card flips need rest time: flip duration ≤ 0.16 s and land ON the beat; 0.2 s flips every
  0.25 s leave nothing readable.
- Kinetic words: size them to fill ~85% of the width (420 px for 5 letters, 250 px for 8).

Render with `node <skill>/scripts/render.mjs stage.html frames/ --fps 30 --dur 15`.
It opens Chrome with viewport **540×960 at deviceScaleFactor 2** (big viewports came
out black under headless SwiftShader before), awaits `window.ready`, then for each frame
calls `renderAt(i/fps)` and screenshots a JPEG (q 92) → `frames/00001.jpg`.
~450 frames ≈ 2–4 min.

## 5. Music

If the user allows a soundtrack and none is supplied, generate with Magnific
`audio_music_generate` (model `elevenlabs-music-generation-v2`, `instrumental: true`,
`durationSeconds: 16`, ~320 credits): state BPM, "starts on beat 1, no intro", accents
every 2 bars, riser before the end, final hit + stop at 15 s. Tell the user the cost.
Measure tempo and downbeat (decode to wav, low-band onset envelope + autocorrelation in
numpy) and the RMS per second. Generated tracks often end early (one stopped at
12 s despite asking for 15): rearrange in numpy on bar boundaries — e.g. repeat one bar
in the middle (`src[0:6] + src[4:16]`, 6 ms crossfade) so the final hit lands ~1 s before
the end and the tail covers the end card. Fade out the last 0.35 s.

## 6. Encode

```
ffmpeg -framerate 30 -i frames/%05d.jpg -i music.mp3 -map 0:v -map 1:a \
  -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -profile:v high \
  -c:a aac -b:a 192k -af "afade=t=out:st=14.7:d=0.3" -t 15 -movflags +faststart out/reel.mp4
```

## 7. QA before showing anything

- contact sheet of the output at 3 fps — compare side by side with the reference sheet;
- cut list of the output vs the reference: similar cuts/second, accelerating at the end;
- Instagram safe zones on 1080×1920: keep logos/key words out of the top 250 px and the
  bottom 400 px (UI overlays), and away from the right 120 px (buttons);
- no black/empty frames (`blackdetect`), no frame where an image is still loading;
- audio present, 15.0 s, file < 100 MB.

Deliver the MP4 next to the user's social-media folder if they gave one, plus the
contact sheet, and say what music/credits were used.
