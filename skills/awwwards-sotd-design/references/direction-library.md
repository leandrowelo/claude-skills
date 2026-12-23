# Direction library

Every new site gets its own direction, chosen from the brief, not reused from the last
project. This library is the starting palette. Pick a **primary** direction and at most
one **secondary**, then build a per-project reference board with fresh examples
(`scripts/awwwards_refs.py`).

## How to choose (score each direction 0–3, take the top two)

| Signal in the brief | Points toward |
|---|---|
| Sceptical, evidence-driven audience (funders, government, science, health) | Data as spectacle, Swiss technical, Typography-led |
| Strong photography exists (real, high-res, consistent) | Cinematic photo, Quiet institutional |
| No usable photography, or only stock/AI images | Hand-made world, Typography-led, Data as spectacle, Product and matter |
| A tangible product or UI to show | Product and matter, Swiss technical |
| Culture, heritage or place is central | Hand-made world, Cinematic photo, Heritage ornament |
| Youth, activism, urgency | Typography-led, Collage/maximal |
| Luxury, finance, institution that must look calm | Quiet institutional |
| Strong symbol or geometry in the brand | Data as spectacle (the symbol becomes the data unit), Heritage ornament |
| Story with chapters (journey, process, history) | Cinematic photo, Hand-made world, Collage/maximal |

**Asset reality check.** A direction is only viable if you can produce its imagery at
quality *now*. Photo-led directions need real, high-resolution photographs. Without
them, choose a direction where type, data, geometry or product UI carry the page, and
list the shoot or illustration commission as a recommendation.

---

## 01 · Hand-made world

**What it is.** An authored visual world (watercolour, engraving, paper cut-out,
hand-built 3D diorama) instead of photographs.
**Fits.** Culture, education, community, poetry, NGOs without good photography.
**Devices.** A painting that completes itself as you scroll; a 3D village you navigate;
illustrated chapters.
**Type.** A warm serif or humanist display, with generous margins.
**Motion.** Brush reveal, slow camera drift, parallax layers.
**Asset need.** An illustrator or 3D artist, or licensed artwork. In Figma, mock it with
placeholder art frames marked "commissioned illustration". Never fake it with
model-drawn SVG scenery.
**References.** david-whyte-experience, colonia-zacamil, why-zero.

## 02 · Typography-led

**What it is.** Letters are the image: giant, cropped, kinetic, layered over or behind
photographs.
**Fits.** Bold messages, activism, culture, launches, any brand with a strong typeface.
**Devices.** A headline at 300–500px bleeding off the edges; words that rearrange on
scroll; type masked by images.
**Type.** One expressive display (condensed grotesk, high-contrast serif or variable)
and one neutral sans.
**Motion.** Line and letter staggers, scroll-driven deformation, marquee.
**Asset need.** Low. Works with a few black and white documentary photos.
**References.** the-other-side-of-truth, prometheus-fuels, format, neutomni.

## 03 · Data as spectacle

**What it is.** Evidence is the hero. Datasets and research become forms, navigation and
ornament.
**Fits.** Research institutes, labs, health, public sector, foundations, sceptical
audiences.
**Devices.** A dot or hexagon field where each unit is a real entity (a school, a
patient, a study); numbers that count with scroll; a dataset that morphs from list to
map to chart; a study you can explore.
**Type.** An editorial serif for statements, a sans or mono for figures. Tabular
numerals.
**Motion.** Particles regrouping, counters, scrubbed chart transitions.
**Asset need.** Real or clearly illustrative data. Placeholders live off-canvas.
**References.** tracing-art, persepolis-reimagined.

## 04 · Product and matter

**What it is.** The product (object or UI) treated like a jewel in tactile scenes, on a
precise editorial grid.
**Fits.** Software, hardware and consumer products, and labs with a working tool.
**Devices.** The real UI at 1:1 floating in a scene; annotated callouts; the product
moving through use-cases.
**Type.** Editorial serif or grotesk, plus small technical labels.
**Motion.** Pinned device with changing screens; parallax props.
**Asset need.** The real UI and good product photography or renders.
**References.** oryzo-ai, floema, terminal-industries.

## 05 · Cinematic photo

**What it is.** Full-bleed documentary photography or film carries the story, scene by
scene, with type in paper colour.
**Fits.** Impact, travel, architecture, institutions *with real photography*.
**Devices.** Full-bleed chapters; slow push-in; one quote per scene.
**Asset need.** High. Real, consistent, high-resolution images. Fails with stock or AI
images.
**References.** siena-film-foundation, belgrade-arbor, persepolis-reimagined.

## 06 · Quiet institutional

**What it is.** Extreme calm: one landscape or object, a refined wordmark, very little
text, perfect spacing.
**Fits.** Finance, trading, holding companies, foundations with a reputation to
protect.
**References.** montfort, tengile-malamala-collection.

## 07 · Swiss technical

**What it is.** A visible grid, mono labels, diagrams, specification-sheet aesthetics,
with precision as the personality.
**Fits.** Engineering, deep tech, science, B2B with real complexity.
**Devices.** Exploded diagrams; indexed specs; live system status.
**References.** terminal-industries, format.

## 08 · Collage / maximal

**What it is.** Layered cut-outs, posters, mixed media, loud colour.
**Fits.** Festivals, culture, youth, entertainment.
**References.** the-renaissance-edition, offfforum, prometheus-fuels.

## 09 · Heritage ornament

**What it is.** Ornamental geometry and historical craft (tiles, carving, textile)
staged with modern restraint.
**Fits.** Museums, cultural institutions, brands rooted in a place or tradition.
**References.** persepolis-reimagined, tracing-art.

---

## Building the per-project reference board

1. Score the directions against the brief and assets. Shortlist 3–4 that differ from
   each other.
2. Find 2–3 recent winners for each. Use the slugs above as seeds, then search fresh
   lists: `python scripts/awwwards_refs.py list sotd`, `list sotm`, `list soty`, adding
   `--details` for live URLs and descriptions. Prefer sites from the last 24 months and
   from the same sector or audience.
3. Download galleries: `python scripts/awwwards_refs.py fetch <dir> <slug> <slug> …
   --per-site 3`. Read `contact-sheet.jpg` to check them.
4. Upload the images to Figma (`upload_assets`) and build a board on the design page: one
   row per direction, with its name, why it fits this brief, "what we would take", and
   site cards (images, live link, a one-line note).
5. Decide. When the user wants autonomy ("adapt to each new request"), pick the
   primary and secondary yourself and state why in two lines. Show the board so they can
   redirect. Otherwise ask them to choose or mix.
