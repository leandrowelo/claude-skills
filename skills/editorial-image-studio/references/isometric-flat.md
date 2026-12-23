# Isometric and flat-vector object illustration

The "tech / product" illustration style: one or a few objects built in isometric projection, flat colour fills with one tone per face, thin uniform outline, a limited brand palette, white background. Used for feature icons, onboarding, pricing cards, waitlist perks, empty states.

Generators fail this style in a specific way: every object comes out in **its own projection** (the envelope in two-point perspective, the racket seen from above, the ball in front view), objects **float** at different scales, and curved objects (clocks, bells) get **uneven rims and tick marks**. The scene then reads as a collage, not a drawing. Everything below exists to prevent that.

## 1. One projection, declared explicitly

- Say it in the prompt as a construction rule, not a style word: "true isometric projection: all vertical edges vertical, all horizontal edges at exactly 30° to the left or 30° to the right; no vanishing points, no foreshortening; every object, including small accents, is built on the same three axes".
- Curved objects are isometric too: a clock face is an ellipse whose major axis is at 30°, a ball is a sphere with a seam curve that follows the same axes, a cylinder has elliptical ends. Say so.
- Objects seen "from the front" or "from above" are forbidden in the same scene as isometric ones. Padel rackets and balls are the usual offenders: ask for the racket "lying flat on the ground plane in isometric" or "standing upright in the right-hand vertical plane".

## 2. One light, three tones

- Light from the top-left: top faces lightest, left faces mid tone, right faces darkest. Every object follows it; name the three tones for the main colour in hex.
- No gradients, no soft shadows, no glow. If a contact shadow is wanted, it is a flat darker ellipse or parallelogram under the object, same on every object.

## 3. One ground plane

- All objects rest on one implied ground plane. Their bases align with the same 30° axes, and their relative scale is believable (a ball is smaller than a racket head; a bell is smaller than a wall clock).
- Accents touch or overlap the hero's footprint. An accent floating in white space is the first thing that reads as "assembled".
- Decorative marks (plus signs, hollow circles, sparkles) are optional and, if present, at most two, small, placed in the empty quadrant opposite the accents. Generators scatter them; it is safer to leave them out and add them in Figma.

## 4. Build the hero from primitives

Describe the hero as a construction, in the order a modeller would build it. Examples:

- **Envelope with ticket**: "a rectangular isometric box lying flat (the envelope body), its back flap a triangle hinged on the far edge and raised upright, the front flap folded down over the near edge; a flat rectangular ticket stands in the box, rising from it in the right-hand vertical plane, with a notched edge and a dashed stub line parallel to its short side".
- **Access pass**: "a thin rectangular card standing upright in the right-hand vertical plane, a horizontal header band across its top, a slot near the top edge; a flat lanyard strap exits the slot, rises straight up, and loops once; the loop is drawn as a flat ribbon with a visible inner and outer edge".
- **Clock**: "a short cylinder (rim) standing upright in the right-hand vertical plane, so its face is an ellipse with the major axis at 30°; twelve tick marks spaced evenly on the ellipse, hour and minute hands from the centre, a visible rim thickness on the left and bottom".

State what is attached to what. Unattached parts float.

## 5. Composition

- Hero takes 60–70 % of the cluster, placed slightly left of centre so the accents can sit at bottom-right on the ground plane.
- Two accents at most, both smaller than the hero, both touching the ground plane within the hero's footprint.
- The cluster sits in the middle 70 % of the canvas; keep the margin clean.
- One focal detail on the hero carries the message (a star, a check, a percent mark); nothing else competes.

## 6. Model choice

Strict geometry is a reasoning task. Routing for this style:

1. **GPT Image 2.5**, quality `high` or above, with the style references attached. Best at keeping one projection and even spacing; slower and dearer.
2. **Nano Banana Pro** with references, as a second opinion.
3. Nano Banana 2.1 only for quick style exploration; it drifts between projections.
4. For a perfectly exact result, build the objects as SVG by hand or in Figma (isometric grid) and use the generation only as the colour and composition study.

Generate the hero alone first (one object, no accents). Approve its construction, then generate the full composition with the approved hero as an `image` reference and the instruction "keep the hero exactly as in the reference; add only…".

## 7. QA

- `scripts/iso_check.py <images>`: measures the share of straight edges on the isometric family of angles (0°, 30°, 90°, 150°) and lists the dominant angles. Compare candidates of the same brief against each other and against the client's references: a candidate far below the references has mixed projection. Curved-heavy scenes (clocks, balls) score lower by nature, so read it relatively.
- Eyes: pick any three vertical edges and three 30° edges across different objects and check they are parallel. Count the clock ticks. Follow the lanyard with a finger: it must enter and leave each loop logically. Check that each object's darkest face is on the same side.
- Zoom at 100 % on outline joins: wobbly or double outlines mean the model painted rather than constructed; regenerate rather than retouch.

## Skeleton

Flat isometric vector illustration on a pure white background, in the exact style and palette of the reference images: deep green #1B6B3A (top faces), #15563A (left faces), #0F3D24 (right faces and all outlines), lime green #8CC652, cream #F4F2E6. Thin uniform dark-green outline on every shape, flat fills only, no gradients, no textures, no soft shadows. True isometric projection: all vertical edges vertical, all horizontal edges at exactly 30° left or right, no perspective; every object including the small ones is built on the same three axes; light from the top-left so top faces are lightest and right faces darkest on every object. All objects rest on one ground plane.

Hero, about two thirds of the cluster, slightly left of centre: [construction of the hero from primitives, part by part, with what is attached to what and which plane each flat part stands in]. [The one focal detail that carries the message.]

Accents, both small and touching the ground plane at the bottom-right of the hero: [accent 1 with its plane], [accent 2 with its plane]. Nothing else in the frame. No letters, no numbers, no words, no logos, no watermark.
