"""Turn a flat SVG symbol into a bevelled 3D object: GLB for the web, optional Cycles still.

blender -b --factory-startup --python-exit-code 1 --python logo_to_glb.py -- --svg logo.svg --out logo.glb [options]

  --mode solid|medal   solid: the symbol itself, extruded (default)
                       medal: the symbol raised on a round medal with engraved rings
  --text "YOUR TEXT"   medal only: legend set letter by letter around the ring
  --repeat 2           how many times the legend goes round
  --font file.ttf      font of the legend (Blender's own font when omitted)
  --depth 0.18         solid only: thickness, in units (the object is 2 units wide)
  --bevel 0.014        width of the polished chamfer
  --color "#f0dcae"    metal colour (sRGB)
  --no-draco           export without Draco compression
  --render still.png   also render a transparent still with Cycles
  --pose "-17,20,3"    rotation of the object in the still, degrees X,Y,Z in three.js space
  --size 1100          pixels of the still
  --samples 160        Cycles samples

The face of the object looks at +Z in the GLB (three.js space), so it faces a default camera.
Flat faces get the material "satin", chamfers and edges "polished": change them by name in the page.
"""
import argparse
import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

ap = argparse.ArgumentParser(prog="logo_to_glb.py")
ap.add_argument("--svg", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--mode", choices=("solid", "medal"), default="solid")
ap.add_argument("--text", default="")
ap.add_argument("--repeat", type=int, default=2)
ap.add_argument("--font")
ap.add_argument("--depth", type=float, default=0.18)
ap.add_argument("--bevel", type=float, default=0.014)
ap.add_argument("--color", default="#f0dcae")
ap.add_argument("--no-draco", action="store_true")
ap.add_argument("--render")
ap.add_argument("--pose", default="-17,20,3")
ap.add_argument("--size", type=int, default=1100)
ap.add_argument("--samples", type=int, default=160)
A = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])

HALF = 0.10  # medal: half thickness at the rim
FIELD = 0.082  # medal: height of the flat field, below the rim
RING = 0.772  # medal: radius of the legend, at the middle of the capitals
CAP = 0.084  # medal: height of the capitals

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene


def linear(hexstr):
    h = hexstr.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return out


def metal(name, rough):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*linear(A.color), 1)
    b.inputs["Metallic"].default_value = 1.0
    b.inputs["Roughness"].default_value = rough
    return m


SATIN = metal("satin", 0.42)
POLISHED = metal("polished", 0.10)


def select(objs):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]


def to_mesh(objs, name):
    """Join curve or text objects into one mesh, with every transform applied."""
    select(objs)
    bpy.ops.object.convert(target="MESH")
    if len(objs) > 1:
        bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    ob.name = name
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return ob


def symbol(width, wall, chamfer):
    """The SVG as a solid lying on XY, face towards +Z, centred on the origin."""
    before = set(bpy.data.objects)
    bpy.ops.import_curve.svg(filepath=os.path.abspath(A.svg))
    objs = [o for o in bpy.data.objects if o not in before and o.type == "CURVE"]
    if not objs:
        raise SystemExit("No filled path in the SVG: convert strokes and text to outlines first.")
    select(objs)
    if len(objs) > 1:
        bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    ob.location = (0, 0, 0)
    # The curve stays unscaled: the bevel is set in curve units (world / s) and the mesh is scaled at
    # the end. Scaling a curve that already has a bevel gives a wrong, often invisible, chamfer.
    s = width / max(ob.dimensions.x, ob.dimensions.y)
    cu = ob.data
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.extrude = wall / s
    cu.bevel_depth = chamfer / s
    cu.bevel_resolution = 0
    cu.offset = -chamfer / s  # the bevel grows outwards; pull it back so the outline keeps its size
    cu.resolution_u = 24
    ob.scale = (s, s, s)
    return to_mesh([ob], "symbol")


def medal():
    """Lathe profile: flat field, two engraved rings, a small chamfer up to the rim, a round edge."""
    prof = [(0.0, FIELD), (0.640, FIELD), (0.646, FIELD - 0.006), (0.652, FIELD),
            (0.884, FIELD), (0.889, FIELD - 0.005), (0.894, FIELD), (0.918, FIELD), (0.930, HALF)]
    rc = 0.05
    prof.append((1.0 - rc, HALF))
    for i in range(1, 11):
        a = math.pi / 2 * (1 - i / 10)
        prof.append((1.0 - rc + rc * math.cos(a), HALF - rc + rc * math.sin(a)))
    pts = prof + [(r, -z) for r, z in reversed(prof)]
    me = bpy.data.meshes.new("medal")
    bm = bmesh.new()
    verts = [bm.verts.new((r, 0, z)) for r, z in pts]
    edges = [bm.edges.new(p) for p in zip(verts, verts[1:])]
    bmesh.ops.spin(bm, geom=verts + edges, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=256, use_duplicate=False)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("medal", me)
    scene.collection.objects.link(ob)
    return ob


def legend():
    """Letters one by one around the ring, clockwise from 12 o'clock, tops outwards."""
    font = bpy.data.fonts.load(os.path.abspath(A.font)) if A.font else None

    def glyph(body, size):
        cu = bpy.data.curves.new("g", "FONT")
        cu.body = body
        if font:
            cu.font = font
        cu.size = size
        ob = bpy.data.objects.new("g", cu)
        scene.collection.objects.link(ob)
        return ob

    def measure(body):
        ob = glyph(body, 1.0)
        bpy.context.view_layer.update()
        d = ob.dimensions.copy()
        bpy.data.objects.remove(ob)
        return d

    # Advance widths measured in Blender itself: its Python has no fontTools.
    size = CAP / measure("H").y
    base = measure("HH").x
    text = f"{A.text} \u2022 " * A.repeat
    widths = [(measure(f"H{ch}H").x - base) * size for ch in text]
    track = (math.tau * RING - sum(widths)) / len(text)
    if track < 0:
        raise SystemExit("The legend is too long for the ring: use a lower --repeat or a shorter text.")
    made, arc = [], 0.0
    for ch, w in zip(text, widths):
        phi = (arc + (w + track) / 2) / RING
        arc += w + track
        if ch == " ":
            continue
        ob = glyph(ch, size)
        cu = ob.data
        cu.align_x = "CENTER"
        cu.extrude = 0.009
        cu.bevel_depth = 0.003
        cu.bevel_resolution = 0
        cu.offset = -0.0015
        cu.resolution_u = 6
        ob.matrix_world = (Matrix.Translation((RING * math.sin(phi), RING * math.cos(phi), FIELD - 0.0004))
                           @ Matrix.Rotation(-phi, 4, "Z") @ Matrix.Translation((0, -CAP / 2, 0)))
        made.append(ob)
    return to_mesh(made, "legend")


def finish(ob):
    """Weld, fix the normals, give flat faces satin and everything slanted polished, planar UVs."""
    me = ob.data
    me.materials.clear()
    me.materials.append(SATIN)
    me.materials.append(POLISHED)
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for old in list(bm.loops.layers.uv):
        bm.loops.layers.uv.remove(old)
    uv = bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:
        f.material_index = 0 if abs(f.normal.z) > 0.985 else 1
        for l in f.loops:
            l[uv].uv = (l.vert.co.x * 0.5 + 0.5, l.vert.co.y * 0.5 + 0.5)
    bm.to_mesh(me)
    bm.free()
    select([ob])
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(32))
    # The model lies on XY facing +Z; stand it up so that, after the Y-up export, it faces +Z in three.js.
    ob.data.transform(Matrix.Rotation(math.pi / 2, 4, "X"))
    ob.data.update()


if A.mode == "solid":
    parts = [symbol(2.0, max(A.depth / 2 - A.bevel, 0.001), A.bevel)]
else:
    parts = [medal()]
    sym = symbol(0.98, 0.011, min(A.bevel, 0.012))
    sym.data.transform(Matrix.Translation((0, 0, FIELD - 0.0006)))
    parts.append(sym)
    if A.text:
        parts.append(legend())
for part in parts:
    finish(part)

out = os.path.abspath(A.out)
os.makedirs(os.path.dirname(out), exist_ok=True)
select(parts)
draco = {} if A.no_draco else dict(
    export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=7,
    export_draco_position_quantization=16, export_draco_normal_quantization=12)
bpy.ops.export_scene.gltf(
    filepath=out, export_format="GLB", use_selection=True, export_apply=True, export_yup=True,
    export_normals=True, export_texcoords=True, export_materials="EXPORT", **draco)
print("EXPORTED", out, f"{os.path.getsize(out) / 1024:.0f} KB", {o.name: len(o.data.polygons) for o in parts})

# ---------------------------------------------------------------- still
# Studio in three.js space (Y up): width, height, colour, power, position. One dominant soft key, a
# frontal box the flat face mirrors, thin strips for the rims. Use the same list in the page.
STUDIO = [
    (9, 8, "#fff0d8", 3.4, (10, 8, 7)),
    (14, 10, "#ffe9cc", 1.1, (3, 3, 13)),
    (20, 6, "#ffeed6", 1.2, (1, 12, 2)),
    (7, 1, "#fff7ea", 10, (4, 6, -7)),
    (12, 12, "#ffdcae", 1.5, (-11, -3, -8)),
    (5, 12, "#ffe2b8", 2.2, (-11, 1, 1)),
    (14, 8, "#d9a86c", 0.9, (2, -12, -4)),
]
C = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))  # three.js -> Blender


def softbox(i, w, h, colour, power, pos):
    """An emissive plane with feathered edges, hidden from the camera but not from reflections."""
    bpy.ops.mesh.primitive_plane_add(size=1)
    p = bpy.context.active_object
    p.scale = (w, h, 1)
    loc = C @ Vector(pos)
    p.location = loc
    p.rotation_euler = (-loc).to_track_quat("Z", "Y").to_euler()
    p.visible_camera = False
    m = bpy.data.materials.new(f"box{i}")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    new, link = t.nodes.new, t.links.new
    tc, sep = new("ShaderNodeTexCoord"), new("ShaderNodeSeparateXYZ")
    link(tc.outputs["UV"], sep.inputs["Vector"])
    fall = []
    for axis in "XY":
        centre, dist, ramp = new("ShaderNodeMath"), new("ShaderNodeMath"), new("ShaderNodeMapRange")
        centre.operation, centre.inputs[1].default_value = "SUBTRACT", 0.5
        dist.operation = "ABSOLUTE"
        ramp.interpolation_type = "SMOOTHSTEP"
        for key, v in (("From Min", 0.275), ("From Max", 0.5), ("To Min", 1.0), ("To Max", 0.0)):
            ramp.inputs[key].default_value = v
        link(sep.outputs[axis], centre.inputs[0])
        link(centre.outputs[0], dist.inputs[0])
        link(dist.outputs[0], ramp.inputs["Value"])
        fall.append(ramp)
    both, gain, em, end = new("ShaderNodeMath"), new("ShaderNodeMath"), new("ShaderNodeEmission"), new("ShaderNodeOutputMaterial")
    both.operation = gain.operation = "MULTIPLY"
    gain.inputs[1].default_value = power
    em.inputs["Color"].default_value = (*linear(colour), 1)
    link(fall[0].outputs["Result"], both.inputs[0])
    link(fall[1].outputs["Result"], both.inputs[1])
    link(both.outputs[0], gain.inputs[0])
    link(gain.outputs[0], em.inputs["Strength"])
    link(em.outputs[0], end.inputs["Surface"])
    p.data.materials.append(m)


def use_gpu():
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
    except KeyError:
        return "CPU"
    for kind in ("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL"):
        try:
            prefs.compute_device_type = kind
            prefs.get_devices()
        except Exception:
            continue
        if any(d.type == kind for d in prefs.devices):
            for d in prefs.devices:
                d.use = True
            scene.cycles.device = "GPU"
            return kind
    return "CPU"


def still(path):
    # three.js Euler 'XYZ' is Rx @ Ry @ Rz, the reverse of Blender's: build the matrix explicitly.
    rx, ry, rz = (math.radians(float(v)) for v in A.pose.split(","))
    r3 = Matrix.Rotation(rx, 4, "X") @ Matrix.Rotation(ry, 4, "Y") @ Matrix.Rotation(rz, 4, "Z")
    for o in parts:
        o.matrix_world = C @ r3 @ C.inverted()
    world = bpy.data.worlds.new("studio")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.0015, 0.0015, 0.0018, 1)
    for i, box in enumerate(STUDIO):
        softbox(i, *box)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    scene.collection.objects.link(cam)
    cam.location = C @ Vector((0, 0, 14))
    cam.rotation_euler = (math.radians(90), 0, 0)
    cam.data.angle = 2 * math.atan(2.6 / 2 / 14)  # 2.6 units in frame: the object is 2 wide
    scene.camera = cam
    scene.render.engine = "CYCLES"
    print("DEVICE", use_gpu())
    scene.cycles.samples = A.samples
    scene.cycles.use_denoising = True
    scene.render.film_transparent = True
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Punchy"
    scene.view_settings.exposure = 0.5
    scene.render.resolution_x = scene.render.resolution_y = A.size
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.filepath = os.path.abspath(path)
    bpy.ops.render.render(write_still=True)
    print("RENDERED", os.path.abspath(path))


if A.render:
    still(A.render)
