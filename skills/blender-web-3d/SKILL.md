---
name: blender-web-3d
description: Model a real 3D object in Blender from code and ship it on a website, mainly a logo or symbol turned from a flat SVG into bevelled metal, or a coin, medal or seal with raised lettering. Runs Blender headless with a tested Python script, exports a small GLB (Draco), renders a transparent Cycles still for visitors without WebGL, and shows the model in Three.js with the same studio light. Use whenever the user asks for a 3D logo, logo em 3D, símbolo 3D, moeda, medalha, selo, emblem, metal, gold or chrome object, "modela no Blender", "faz no Blender", GLB or glTF for a site, or says a Three.js object "ficou ruim", looks flat, plastic or black, or does not look like the reference photo. Also use it to put a GLB made by a 3D artist on a page. Not for full scroll worlds, characters or product scans.
---

# Blender to web: real 3D objects for sites

Primitives in Three.js look like primitives. A convincing metal object comes from three things, in this order: **a chamfer on every edge**, **two finishes** (satin faces, polished edges) and **a studio to reflect**. Model the first two in Blender, build the third in both Blender and the page.

## Before modelling

1. **Get the reference.** Ask for a photo of the look, or choose one and show it. Write down: how thick, how wide the bevel, which parts are matte and which are mirror, how many lights and where, warm or cool.
2. **Get a clean SVG.** Filled paths only: strokes and live text converted to outlines, no masks or gradients, no background rectangle.
3. **Find Blender.** `blender --version`; on Windows look in `C:\Program Files\Blender Foundation\Blender <version>\blender.exe`, on macOS in `/Applications/Blender.app/Contents/MacOS/Blender`. If it is missing, ask before installing it.
4. **Decide if Blender is needed.** A plain extruded symbol with one bevel can be done live with Three.js `SVGLoader` + `ExtrudeGeometry`. Use Blender when there is lettering, relief, a lathe shape, a still to render, or a finish that has to match a photo.

## Model, export, render

`scripts/logo_to_glb.py` does the whole job. Tested with Blender 5.3 on Windows.

```bash
# the symbol alone, as a solid
blender -b --factory-startup --python-exit-code 1 --python scripts/logo_to_glb.py -- \
  --svg logo.svg --out public/models/logo.glb --render logo-still.png

# the symbol raised on a medal, with lettering around it
blender -b --factory-startup --python-exit-code 1 --python scripts/logo_to_glb.py -- \
  --svg logo.svg --out public/models/medal.glb --mode medal --text "YOUR BRAND NAME" --font Brand-Bold.ttf
```

Try it with `assets/example.svg`. The options are at the top of the script: depth, bevel, colour, pose, size of the still. For another kind of object, keep the helpers (`metal`, `symbol`, `finish`, export, `still`) and write a new shape function; `medal()` shows how to spin a profile.

While iterating, render with `--size 700 --samples 48`. Run the final still in the background.

**Look at the still before touching the page.** Wrong geometry is much easier to see there than in a moving canvas.

## Put it on the page

`assets/viewer.js` loads the GLB in Three.js, builds the same studio as an environment map and uses the same lens and pose as the still, so the two are interchangeable. Copy the Draco decoder from `node_modules/three/examples/jsm/libs/draco/gltf/` to `public/draco/`.

```js
const view = await mountMetal(canvas, "/models/logo.glb", {
  onFrame: (object, t) => { object.rotation.y = 0.35 + Math.sin(t * 0.6) * 0.05; },
});
if (view) canvas.parentElement.classList.add("is-3d"); // hides the still
```

- Put the still in the HTML and hide it when the 3D is ready. It covers no WebGL, slow networks and the first paint. Convert it to WebP.
- `onFrame` does not run under `prefers-reduced-motion`, and nothing renders off screen.
- Load Three.js with a dynamic import when the section comes near. It should not delay the hero.
- **Motion with weight:** throws decelerate going up and settle coming down; spin bleeds off and ends on a whole turn; hold the object facing the camera while it flips so the flip reads. Drive it with elapsed time, not with frame count.

## A model made by a 3D artist

Use the file as it was delivered. Do not simplify, re-bevel or compress it without asking. Check it first: size, triangles, materials, extensions (`KHR_draco_mesh_compression` needs the decoder, `KHR_materials_transmission` is expensive on phones), scale and orientation. Fit it with a parent group instead of editing the geometry. If it is heavy, show the numbers and offer a compressed copy next to the original.

## What goes wrong

| Symptom | Cause | Fix |
| --- | --- | --- |
| Bevel invisible or huge | Bevel set on an SVG curve that is then scaled (SVG imports are tiny) | Set extrude and bevel in curve units (`world / scale`), convert to mesh, apply the scale last |
| Symbol looks bolder than the logo | A curve bevel grows outwards | `curve.offset = -bevel` |
| Black patches, inside-out faces | Normals flipped after convert or join | Weld by distance, then `recalc_face_normals` |
| Sides or rims completely black | Metal has nothing to reflect there | Add a softbox in the direction that face mirrors, not more exposure |
| Flat, plastic face | The face mirrors one even light | Move the key so its soft edge falls across the face; keep black gaps between lights |
| Lettering unreadable | Too many bright boxes, so all bevels are light | One dominant key: each bevel light on one side, dark on the other |
| Looks grey in the page, fine in Blender | No environment map, or a different tone mapping | `PMREMGenerator` from the same studio, AgX in both |
| Pose differs between still and page | Three.js Euler XYZ is `Rx·Ry·Rz`, Blender's is the reverse, and Z is up | Build the matrix explicitly, as `still()` does |
| `No module named fontTools` | Blender ships its own Python | Measure the glyphs in Blender, as `legend()` does |
| Jagged edges on a transparent canvas | Tone mapping applied to premultiplied alpha, or a low pixel ratio | Render at 1.5x or more, and un-premultiply before any custom grade |
| Draco error in the page | Decoder files missing or at another path | Serve `draco_decoder.wasm` and `draco_wasm_wrapper.js` at the path you pass |

## Before handing over

- [ ] Still and live object compared side by side, and both with the reference
- [ ] Outline identical to the flat logo, holes open, nothing thicker
- [ ] No fully black side at rest or during the motion
- [ ] GLB under about 300 KB for a logo or medal
- [ ] Seen on a phone-sized screen, with reduced motion, and with WebGL off
- [ ] No console errors, no 404 for the model or the decoder
- [ ] The Blender command is saved with the project, so the model can be rebuilt

## Files

- `scripts/logo_to_glb.py`: SVG to GLB, solid or medal, plus the Cycles still.
- `assets/viewer.js`: Three.js viewer with the matching studio, lens and pose.
- `assets/example.svg`: a made-up symbol to test the setup.
- `assets/preview.jpg`: what the example should look like, Blender above and browser below.
