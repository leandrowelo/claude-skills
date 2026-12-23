# Putting the film on a scroll-scrubbed page

## Frame sequence, not a video element

A scrubbed hero paints pre-extracted frames to a canvas as the scroll moves (forward and back). Use:
- 16 fps at 1920×1080 WebP quality 80 (about 100 KB per frame; a 20 s take is 320 frames, 30–45 MB, loaded in bisection order behind a preloader).
- 10 fps at 960×540 for phones.
- `scripts/extract-frames.sh <clip> <outdir>` writes both sets, the poster (frame 1) and prints the counts for `data-seq-count` and `data-seq-count-m`.

Scroll length: one frame per 15–20 px of scroll at 1920, so a 320-frame take wants a hero of roughly 500–600 vh.

## Cut points

The page keys its copy to positions in the film, as fractions 0–1 of the frame count:
- Route A (one take): choose the fractions by reading the contact sheet: where place 2 fills the frame, where place 3 does. Put them in `data-seq-cuts="0.46,0.76"` and `data-seq-mix="0"`.
- Route B (stitched): `scripts/stitch-passthrough.sh` prints `cuts` and `mix`; paste them. `mix` is the length of a join as a fraction, and the page can use it to push in and soften the picture through the join.

## Phrase and card choreography (what worked in production)

- The opening copy (title, statement, CTA, KPI row) lifts away over the first 12% of the scroll while the film starts moving.
- Each phrase owns its scene: it rises when its scene arrives (2–12% into the scene), holds, and lifts out over the last 10% of the scene.
- Image cards appear **one at a time**, never together with the word: card 1 starts at 20% of the scene, card 2 at 54%, each travelling from far (z −500) past the lens (z +200) toward its own corner of the frame. Clients read "all at once" as a collage.
- A soft radial veil in the shadow colour fades in with each phrase and out with it.

## Rest frame

The first frame is what most visitors see. It must be the widest, calmest frame with the title readable over it. If the take opens close, reverse the frame order at extraction (a descent becomes an ascent) or trim the first second.

## Mobile

Same film, 960 set, cards smaller and offset down so the phrase keeps the centre; the veil helps more on small screens where the calm zone is narrower.

## Verification

Screenshot the page at rest and at the start, middle and end of each phrase (headless Chrome at 1920×1080 and 390×844). Check: title never over a busy area; phrase contrast; card order; no visible join in route B.
