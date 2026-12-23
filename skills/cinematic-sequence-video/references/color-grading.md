# Colour grading for generated video

The grade is decided before generation, in the prompt, from the brand palette. Fixing it afterwards with ffmpeg works for small drifts (one chapter warmer than the others), not for a wrong time of day.

## Grade families

| Family | Time of day | Shadows | Mids | Highlights | YAVG band | SAT | Fits |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Blue hour navy/taupe** | just after sunset | Deep Blue `#0E162B` | slate `#2E3750` | taupe `#B9ABA4` haze on the horizon | 60–110 | 8–18 | consulting, energy, finance, anything with a navy brand |
| **Graphite chrome** (automotive) | dusk or studio | graphite `#15181C` | neutral grey | warm chrome `#D8CDBF` | 50–100 | 6–14 | BMW/Mercedes/Porsche-style product films |
| **Desert cream** (faers) | late afternoon, haze | warm grey `#5A524A` | sand `#A98B65` | cream `#E4DCD0` | 110–150 | 10–25 | industrial in bright landscapes, Middle East |
| **Overcast editorial** | noon overcast | cool grey `#3A3F46` | neutral | soft white | 120–170 | 6–12 | architecture, fashion, Scandinavian brands |
| **Night practicals** | night | near black `#0B0D12` | navy | warm tungsten `#E8B87A` pools | 25–70 | 10–20 | hospitality, automotive interiors |

Pick the family whose highlight colour is the brand's light colour and whose shadow colour is the brand's dark colour. If the brand has warm accents on a dark base (taupe on navy, for example), blue hour is almost always the answer: the sky supplies the navy and the horizon supplies the taupe for free.

## Prompt vocabulary per family

- Blue hour navy/taupe: "deep navy-blue sky, a thin band of warm beige-taupe haze along the horizon, cool desaturated shadows, warm muted highlights, low saturation, filmic anamorphic look".
- Graphite chrome: "graphite shadows, neutral mid-tones, one large soft warm reflection travelling along the surface, low saturation, Alexa look, no coloured lights".
- Desert cream: "warm sand and cream palette, dust haze in the air, warm grey shadows, the sky pale and bright, low saturation".
- Overcast editorial: "soft overcast light, no direct sun, cool grey shadows, neutral whites, very low saturation".
- Night practicals: "night, warm tungsten practicals, deep navy shadows, no neon, no blue LED".

## Measuring

`scripts/contact-sheet.sh <clip>` prints YAVG and SATAVG per second. Compare with the band. Adjacent seconds should not differ by more than 40 in YAVG; chapters that do will not read as one film.

## Unifying with ffmpeg (small drifts only)

Warm one clip toward another (shift shadows cool, highlights warm, pull saturation):

```
ffmpeg -i in.mp4 -vf "colorbalance=rs=-0.04:gs=-0.02:bs=0.06:rh=0.05:gh=0.02:bh=-0.03,eq=saturation=0.85:contrast=1.03,curves=all='0/0 0.25/0.22 0.75/0.78 1/1'" -c:v libx264 -crf 16 out.mp4
```

- `colorbalance` r/g/b for shadows (`s`), midtones (`m`), highlights (`h`), range −1..1. Small numbers: 0.03–0.08.
- `eq=saturation` 0.8–0.9 tames generated colour; `contrast` 1.02–1.06 adds the filmic S-curve gently.
- `curves` lifts or lowers a band; the example deepens shadows slightly and keeps highlights.
- To lift a blue-hour take that reads too dark under text: `curves=all='0/0 0.2/0.26 0.6/0.64 1/1'` (raises shadows ~6%).
- To match luminance between chapters, compute the YAVG difference and lift the darker one with `eq=brightness=` (±0.03 per 8 units of YAVG, roughly).

Check the result with the contact sheet again; never grade by eye alone on a laptop screen.

## Text contrast on video

White copy needs the area under it at YAVG ≤ 120 with no bright practicals; dark copy needs ≥ 170. Where a frame cannot guarantee it, add a soft radial veil in the shadow colour behind the copy block (40–66% at the centre, 0 at 78% radius) and fade it in with the copy. The veil in the brand's own dark colour disappears into the grade; a black veil looks like a scrim.
