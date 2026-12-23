# Illustration

High-level illustration reads as a **system**: a fixed set of rules (shapes, palette, line, texture, grid) applied with intention. Generic AI illustration looks generic because nothing was constrained: gradients everywhere, random palettes, soft 3D blobs, inconsistent line weight. Constrain the system first, then describe the picture.

## Decide the system

1. **Family**: geometric, organic, or a deliberate hybrid (geometric grid with organic fills, organic shapes with geometric cuts).
2. **Medium**: flat vector, screen print, risograph, gouache, cut paper, ink and brush, linocut, airbrush, 3D clay, mixed.
3. **Palette**: count and hex. Two to five colours plus paper. Name the dominant, the secondary and the single accent with proportions ("60 % off-white paper, 25 % cobalt, 10 % vermilion, 5 % black").
4. **Line**: none, uniform hairline, uniform heavy, variable brush. One rule for the whole series.
5. **Texture**: perfectly flat, paper grain, riso misregistration, print halftone, dry brush.
6. **Composition**: grid, central, all-over pattern, asymmetrical with large negative space.
7. **Exclusions**: no gradients (when flat), no 3D shading, no drop shadows, no text unless asked, no photographic elements.

## Geometric

| Language | Rules to state |
|---|---|
| Bauhaus | Circle, square, triangle; primary colours red, yellow, blue plus black and off-white; strong diagonals; flat colour; constructed figures |
| Swiss / International | Strict modular grid, asymmetrical balance, large flat colour fields, generous negative space, precise alignment |
| Constructivist | Diagonals at 45°, red and black on cream, overlapping planes, dynamic tension |
| Albers / colour study | Nested squares, colour interaction, flat, no line |
| Op-art | Black and white (or two colours) stripes, checkerboards, concentric circles, warping illusion, perfectly regular |
| Isometric | 30° isometric projection, consistent light from upper left with three tone values per colour, clean edges |
| Modular / tile systems | A 1×1 unit built from quarter circles, half circles and squares, rotated and repeated across an N×N grid |
| Minimal line geometric | Uniform 2 px line, only straight lines and perfect arcs, one accent fill |
| Memphis | Squiggles, confetti shapes, terrazzo dots, pastel and primary clash, black outlines |

Models: Recraft V4.1 `pro` for flat vector looks; `images_generate_svg` when the user needs real vectors; GPT 2.5 when geometry must be exact (perfect grids, isometric accuracy, typography). Vectorize a good raster with `images_to_svg`. Check edges at full size: geometry that wobbles is the tell.

## Organic

| Language | Rules to state |
|---|---|
| Cut paper (Matisse-like) | Hand-cut shapes with slightly irregular edges, flat saturated colour, no line, shapes overlapping on a paper ground |
| Gouache | Opaque matte colour, visible brush strokes, slightly chalky, soft edges where colours meet |
| Ink and brush | Variable brush line, dry-brush texture, black on warm paper, one wash colour |
| Botanical | Precise naturalist rendering of leaves, stems and flowers, fine line with watercolour wash, white space |
| Fluid / biomorphic | Soft, continuous curves, no straight lines, forms that flow into each other, flat or soft-gradient fills |
| Risograph | Two or three spot inks (fluorescent pink, teal, yellow), overprint mixes, misregistration, grain |
| Linocut / woodcut | Bold carved marks, high contrast, gouge texture, one or two colours |
| Watercolour editorial | Loose wet-on-wet washes, blooms, pencil underdrawing visible |

Models: Nano Banana 2.1 or Seedream 5 Pro for painterly media; Mystic 2.5 Fluid for fluid atmospheres; Recraft V4.1 for flat organic vector.

## Style consistency across a set

- Generate one hero illustration, approve it, then use it as a `style` reference for the rest and restate the system in every prompt.
- Keep the palette hex values identical in every prompt.
- Run `series_qa.py` to catch a frame whose palette drifted.

## Never

- Name living illustrators as a style shortcut. Describe the techniques instead.
- Leave the palette open: generators default to teal-orange or purple gradients.

## Skeletons

**Bauhaus poster**
Geometric illustration in the Bauhaus tradition, 2:3, flat screen-print look on off-white paper (#F2EDE4). A constructed composition of circles, squares and triangles on a strict 6-column grid: a large red (#D7262E) circle overlapping a black (#1A1A1A) square at the upper left, a yellow (#F2B705) triangle cutting diagonally from the lower right, a thin blue (#1F4E9E) bar crossing at 45°. Flat colour only, no gradients, no shadows, no texture except a faint paper grain, crisp edges. Large negative space in the lower third. No text, no letters.

**Isometric scene**
Isometric illustration, 1:1, exact 30° isometric projection. [A small modernist studio building with a courtyard and two trees] on a floating square tile. Each colour in three flat tone values for top, left and right faces, light from upper left. Palette: #EDE6DA paper, #2E5E4E green, #E07A3F terracotta, #2B2D42 ink. Clean edges, no outlines, no gradients, no text.

**Organic cut-paper**
Organic illustration in cut-paper style, 4:5. Hand-cut leaf and seaweed shapes with slightly irregular edges float and overlap on a deep ultramarine (#1B2A8A) ground; shapes in coral (#F26B5B), sand (#E8D3B0) and leaf green (#3E8E5E), no outlines, flat matte colour, faint paper texture and tiny shadows where layers overlap. Rhythmic, asymmetric composition with breathing space at the top. No text.

**Gouache botanical editorial**
Editorial illustration in gouache, 3:4, on warm cream paper. [A woman reading under a large fig tree], simplified forms, opaque matte colour with visible brush strokes, soft chalky edges. Palette limited to fig green, ochre, dusty pink and ink blue. Leaves as bold flat shapes, light suggested by lighter paint, no outlines. No text.
