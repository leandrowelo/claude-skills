# QA checklist

Look at the contact sheet for consistency, then at full-size crops for detail. Fix locally with `images_retouch` when the defect is small; regenerate with a changed brief when it is structural.

## Every image

| Tell | Where to look | Fix |
|---|---|---|
| Invented text, logos, monograms | Clothes, bags, signage, plates, dials, device lids | `images_retouch` the region with "plain [material], no marks" |
| Hands: extra or fused fingers, broken wrists | Every visible hand | Retouch; or rebrief so hands hold something or sit in pockets |
| Plastic / waxy skin | Faces at 100 % | Regenerate with "natural skin texture, pores, no retouch gloss"; `images_skin_enhancer` |
| Over-HDR glow, halos at edges | Silhouette edges, sky | Rebrief with a named film stock and "soft contrast"; avoid "cinematic" |
| Bokeh without a lens | Background blur that starts abruptly or blurs part of the subject | State what is sharp and the aperture |
| Perfect symmetry / centred everything | Composition | Give a placement in thirds and an asymmetric pose |
| Light that disagrees | Shadows pointing different ways, rim with no source | Rebrief with one named source; `images_relight` |
| Duplicated people | Same face twice in a group or across a series where they should differ | Describe each person distinctly |

## Fashion and beauty

- Jewellery melting into skin, earrings that differ left/right when they should match, chains that break.
- Buttons, zips and buckles: count and alignment.
- Fabric that changes pattern mid-garment.
- Supplied product: compare shape, hardware and colour side by side with the reference.

## Automotive

See `automotive.md` QA. Wheels, headlight symmetry, panel lines, badges, mirrors, reflections.

## Product

- Proportions against the reference; engraving and text identical or absent.
- Glass thickness, liquid level, refraction.
- Watch: indices count, hands joining at centre, crown side.

## Illustration

- Geometric: edges straight, circles round, grid alignment, no stray gradients, consistent line weight.
- Organic: palette kept to the hex list, no accidental photoreal patches, texture consistent.
- Both: no pseudo-letters; series palette consistent (check `series_qa.py` output).

## Series

- `series_qa.py` flags: frames more than the threshold away from the series median in brightness, contrast, saturation or warmth. Relight or regenerate those with the hero as reference.
- Shot variety: at least one wide, one detail, one portrait or product hero.
- Casting and product identical across frames when they should be.
