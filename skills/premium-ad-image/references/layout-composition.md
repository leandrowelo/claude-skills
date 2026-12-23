# Layout-aware composition

Premium campaign images are shot for a layout. The art director hands the photographer a sheet with the copy area hatched; the photographer leaves it empty. Do the same with zones.

## Reading the layout

Express every overlay as fractions of the frame (x0, y0, x1, y1). Example, 1920 × 1080 hero with copy bottom-left and a form card bottom-right:

| Zone | Fractions | Role |
| --- | --- | --- |
| nav | 0.04, 0.02, 0.96, 0.08 | covered, thin |
| copy | 0.04, 0.48, 0.57, 0.93 | covered, white text: calm and mid-dark |
| card | 0.64, 0.48, 0.96, 0.93 | covered, opaque: anything, hidden |
| stage | 0.00, 0.08, 1.00, 0.46 | visible: subject lives here |

When the covered zones take the whole lower half, the image has a 16:4 strip to tell its story. Plan for it; do not hope the generator will.

## Staging patterns

**Foreground plate.** A plain surface close to the camera fills the covered zones and falls softly out of focus: an empty table top, a polished concrete floor, still water, a lawn, a car bonnet. The scene happens above the plate's far edge. Put the camera low (table height, knee height) and say "the empty, softly blurred [surface] fills the lower 45 % of the frame". Best for offices, lounges, products, cars.

**High horizon / tall subject.** The subject is tall (tower, façade, tree, person standing close) and its interesting part is high in the frame; the base sits behind the copy where it may be dark and plain. Say where the top of the subject sits ("its top at 10 % from the top edge, its base hidden at the bottom"). Best for architecture and infrastructure. Weak when the subject's interesting part is its base (a gas station, an entrance).

**Window frame.** An architectural opening (window wall, doorway, colonnade, atrium) frames the subject inside the stage zone; the wall or floor around it is plain and fills the covered zones.

**Negative-space side.** Calm half (sky, wall, sea) for the copy, subject on the other half. Works only when one side is free; it fails when a form card occupies the other side.

**Top-down.** For copy over a centred block: a flat lay or overhead shot whose subject sits off-centre in the free band.

## Where people go

Faces never sit under copy or UI. Heads belong in the stage zone, ideally on a third. Two or three people in conversation read as "business, trust"; one person looking out of a window reads as "calm, control". Nobody looks at the camera unless the brand is about the person.

## Crops

- Mobile portrait (390 × 844) usually shows the centre 20–25 % of a 16:9 image. If the stage subject sits at the right third, the mobile hero shows a wall. Either keep the subject near the centre, or generate a 9:16 or 4:5 version of the same scene with `images_expand` (outpaint the 16:9 to taller) or a second generation with the same prompt and a `style` reference.
- Social and ad formats (1:1, 4:5, 9:16) are separate deliverables; design them as such.

## Scrims

A scrim (gradient overlay) is the last resort, not the plan. Keep it local (behind the copy, as a gradient from the copy's corner) and under 0.6 opacity in the brand's shadow colour. If the copy needs more, the composition is wrong: the covered zone is too bright or too busy.
