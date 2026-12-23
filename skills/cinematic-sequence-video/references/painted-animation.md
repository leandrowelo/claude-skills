# Painted animation ("Loving Vincent" look)

Use this when the brief asks for a painting that moves with its brushstrokes ("pintura animada", "pinceladas se mexendo").

## What the effect is (measured on a Loving Vincent excerpt)

- The film is painted frame by frame and each painting is **held for 2–3 frames**: about 10–12 new paintings per second. Consecutive frames show a pattern of near-zero difference, then a jump.
- Every new painting has fresh strokes, so the texture **boils** even where nothing moves. The mean luminance difference between paintings is about 2.5–3 (0–255, measured at 360 px wide).
- A video model alone (Seedance, Kling) gives smooth 24 fps interpolation with the brush texture glued in place: the difference between frames is about 0.3, and the client reads it as "no painting effect".

## Outcome in production: REJECTED

The per-frame restyle pipeline below was carried out in full (about 30k credits) and the client called the result a horror film. Every repaint redraws the faces slightly differently, so people seem to twitch and warp. Do not ship it with people in close or medium shots. If it is ever tried again, test 5 seconds that include a face before committing, and prefer landscapes or small figures. The cheaper and safer option is to keep the video model's smooth motion, accept a less painterly result, and agree on that with the client up front.

## The pipeline that was tried

1. Generate the motion with start/end keyframes as usual (Seedance 2.5, 6 s clips). Brief it for gentle motion, and say that **nobody looks at the camera** when the client wants observed, documentary moments.
2. Stitch the clips. Take **every 3rd frame** (8 paintings/s at 24 fps).
3. Repaint every taken frame with Magnific `images_restyle`, using **the client's own keyframe painting** as `styleCreationIdentifier`: the start keyframe for the first half of each clip and the end keyframe for the second half. The client's brush style prevails and each repaint differs slightly, which gives the boil. About 125 credits per painting, so 240 paintings for 30 s cost about 30k credits.
   - Pull the frames server-side with `video_extract_frames` (free, 10 timestamps per call) instead of uploading hundreds of files.
   - Hand the 240 restyle calls to background subagents with an explicit drawing → timestamp → style table, so the main context stays small.
4. Colour-match every repaint to the frame it came from (per-channel mean/std, about 0.8) so exposure does not flicker, then hold each one for 3 frames (a short Pillow or numpy script plus ffmpeg is enough).
5. Skip the Magnific video upscale: it smooths the strokes. The restyle output is already about 2K.

## What failed

- **A procedural stroke filter** (oriented strokes in OpenCV) gave a real boil, but the strokes were the filter's own and not the client's style. It was rejected: "the style of the images must prevail".
- **Phone screens in close-up.** The video model turns them into a photographic phone UI. Keep the phones small in people's hands.
- **Asking for transitions only as "brushstrokes re-form"** gave sunburst rays and double exposures. Physical moves work better: through a window, through a door, a dolly across the room.
