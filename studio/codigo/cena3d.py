"""Cena do rapaz e do gato em 3D, montada só por código no Blender (bpy).

Uso: python cena3d.py <estilo> <saida.png> [quadro]
Estilos: 3d, massinha, lego, maquete, ps2
O quadro (0 a 59, 12 fps) define a pose do pulo; sem ele, sai o quadro do alto do pulo.
"""
import sys
import math
import bpy

STYLE = sys.argv[1]
OUT = sys.argv[2]
FRAME = int(sys.argv[3]) if len(sys.argv) > 3 else 15
T = FRAME / 12
LOWPOLY = STYLE == "ps2"
SMOOTH = STYLE in ("3d", "massinha", "maquete")

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------- materiais ----------
def mat(name, color, rough=0.5, sss=0.0, clear=0.0, bump=None, spec=0.5):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.3, 0.12, 0.08)
        b.inputs["Subsurface Scale"].default_value = 0.08
    if clear:
        b.inputs["Coat Weight"].default_value = clear
        b.inputs["Coat Roughness"].default_value = 0.05
    if STYLE == "massinha":
        # marcas de dedo e de ferramenta na massinha
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 5; n.inputs["Detail"].default_value = 4
        v = nt.nodes.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = 7
        mix = nt.nodes.new("ShaderNodeMath"); mix.operation = "ADD"
        nt.links.new(n.outputs["Fac"], mix.inputs[0]); nt.links.new(v.outputs["Distance"], mix.inputs[1])
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.9; bp.inputs["Distance"].default_value = 0.08
        nt.links.new(mix.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    if STYLE == "maquete" and bump != "none":
        # feltro: fibras finas
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 180; n.inputs["Detail"].default_value = 10
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6
        nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
        b.inputs["Sheen Weight"].default_value = 0.6
    return m

def palette():
    if STYLE == "ps2":
        mute = lambda c: tuple(0.55 * x + 0.45 * sum(c) / 3 for x in c)
    else:
        mute = lambda c: c
    P = dict(
        red=(0.62, 0.05, 0.03), red2=(0.45, 0.03, 0.02), jeans=(0.06, 0.13, 0.42), white=(0.85, 0.85, 0.82),
        skin=(0.78, 0.48, 0.32), hair=(0.16, 0.06, 0.02), black=(0.01, 0.01, 0.01), cat=(0.85, 0.32, 0.05),
        cat2=(0.55, 0.15, 0.02), grass=(0.12, 0.38, 0.06), grass2=(0.07, 0.25, 0.04), trunk=(0.25, 0.12, 0.05),
        leaf=(0.05, 0.3, 0.06), sun=(1.0, 0.72, 0.08), sky=(0.12, 0.38, 0.85), cloud=(0.92, 0.92, 0.9),
        gray=(0.25, 0.25, 0.28), basket=(0.35, 0.18, 0.07), mouth=(0.4, 0.03, 0.03), pink=(0.85, 0.35, 0.3))
    if STYLE == "lego":
        P.update(skin=(0.95, 0.72, 0.03), sky=(0.02, 0.15, 0.6), grass=(0.05, 0.4, 0.05))
    return {k: mute(v) for k, v in P.items()}

C = palette()
rough = {"lego": 0.12, "massinha": 0.75, "maquete": 0.6, "3d": 0.45, "ps2": 0.8}[STYLE]
M = {}
def m(key, **kw):
    k = key + str(sorted(kw.items()))
    if k not in M:
        M[k] = mat(key, C[key], kw.pop("rough", rough), clear=0.6 if STYLE == "lego" else 0.0,
                   sss=0.25 if key == "skin" and STYLE in ("3d", "massinha") else 0.0, **kw)
    return M[k]

# ---------- peças ----------
SEG = 8 if LOWPOLY else 40
def finish(o, material, sub=True):
    o.data.materials.append(material)
    if SMOOTH or STYLE == "lego":
        for p in o.data.polygons:
            p.use_smooth = True
        if sub and SMOOTH:
            o.modifiers.new("s", "SUBSURF").levels = 1
    return o

def sphere(loc, scale, material, seg=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg or SEG, ring_count=max(6, (seg or SEG) // 2), location=loc)
    o = bpy.context.object; o.scale = scale
    return finish(o, material, sub=False)

def capsule(p1, p2, r, material):
    """Cilindro entre dois pontos com pontas arredondadas (braços, pernas)."""
    x1, y1, z1 = p1; x2, y2, z2 = p2
    dx, dy, dz = x2 - x1, y2 - y1, z2 - z1
    L = math.sqrt(dx * dx + dy * dy + dz * dz)
    bpy.ops.mesh.primitive_cylinder_add(vertices=SEG if not LOWPOLY else 6, radius=r, depth=L,
                                        location=((x1 + x2) / 2, (y1 + y2) / 2, (z1 + z2) / 2))
    o = bpy.context.object
    o.rotation_euler = (math.acos(dz / L), 0, math.atan2(dx, -dy) if (dx or dy) else 0)
    # ajusta: o cilindro aponta em Z; gira para a direção p1->p2
    o.rotation_mode = "QUATERNION"
    from mathutils import Vector
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector((dx, dy, dz)))
    finish(o, material, sub=False)
    for p in (p1, p2):
        sphere(p, (r, r, r), material, seg=None if not LOWPOLY else 6)
    return o

def box(loc, size, material, bevel=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    if bevel and not LOWPOLY:
        bv = o.modifiers.new("b", "BEVEL"); bv.width = bevel; bv.segments = 4
    return finish(o, material, sub=False)

def cyl(loc, r, h, material, rot=(0, 0, 0), verts=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts or (SEG if not LOWPOLY else 8), radius=r, depth=h, location=loc, rotation=rot)
    return finish(bpy.context.object, material, sub=False)

# ---------- pose do pulo (mesmo ciclo do recorte de papel) ----------
p = (T % 2.5) / 2.5
if p < 0.14:
    JUMP, SQ = 0.0, 0.93
elif p < 0.86:
    JUMP, SQ = 1.1 * math.sin(math.pi * (p - 0.14) / 0.72), 1.03
else:
    JUMP, SQ = 0.0, 0.92
pc = ((T - 0.3) % 2.5) / 2.5
CJ = 0.8 * math.sin(math.pi * min(1, max(0, (pc - 0.1) / 0.75)))

def boy(x, y, z):
    z += JUMP
    lego = STYLE == "lego"
    # pernas: esquerda reta, direita dobrada para trás
    if lego:
        box((x - 0.2, y, z + 0.45), (0.36, 0.42, 0.9), m("jeans"), 0.02)
        box((x + 0.25, y + 0.1, z + 0.6), (0.36, 0.42, 0.6), m("jeans"), 0.02, rot=(-0.6, 0, 0.2))
        box((x - 0.1, y, z + 1.4), (0.95, 0.5, 1.05), m("red"), 0.03)
    else:
        capsule((x - 0.2, y, z + 1.0), (x - 0.25, y, z + 0.18), 0.17, m("jeans"))
        capsule((x + 0.2, y, z + 1.0), (x + 0.38, y + 0.2, z + 0.55), 0.16, m("jeans"))
        capsule((x + 0.38, y + 0.2, z + 0.55), (x + 0.72, y + 0.45, z + 0.72), 0.15, m("jeans"))
        box((x - 0.27, y - 0.08, z + 0.1), (0.3, 0.48, 0.2), m("white"), 0.06)
        box((x + 0.8, y + 0.5, z + 0.72), (0.26, 0.2, 0.42), m("white"), 0.06, rot=(0.3, 0, 0))
        box((x, y, z + 1.45), (0.95, 0.55, 1.05), m("red"), 0.18)
        box((x, y - 0.28, z + 1.15), (0.55, 0.05, 0.3), m("red2"), 0.05)
    # braços para cima e mãos
    capsule((x - 0.42, y, z + 1.8), (x - 0.75, y - 0.05, z + 2.55), 0.15, m("red"))
    capsule((x + 0.42, y, z + 1.8), (x + 0.78, y - 0.05, z + 2.6), 0.15, m("red"))
    if lego:
        for hx in (-0.8, 0.82):
            bpy.ops.mesh.primitive_torus_add(location=(x + hx, y - 0.05, z + 2.75), major_radius=0.13, minor_radius=0.05, rotation=(1.57, 0, 0))
            finish(bpy.context.object, m("skin"), sub=False)
    else:
        sphere((x - 0.78, y - 0.05, z + 2.72), (0.17, 0.17, 0.17), m("skin"))
        sphere((x + 0.8, y - 0.05, z + 2.77), (0.17, 0.17, 0.17), m("skin"))
    # câmera pendurada na mão esquerda
    box((x - 1.05, y - 0.05, z + 2.35), (0.38, 0.18, 0.26), m("gray"), 0.03)
    cyl((x - 1.05, y - 0.16, z + 2.35), 0.08, 0.06, m("black"), rot=(1.57, 0, 0))
    capsule((x - 0.8, y - 0.05, z + 2.7), (x - 1.0, y - 0.05, z + 2.45), 0.015, m("black"))
    # cabeça
    hz = z + 2.3
    if lego:
        cyl((x, y, hz), 0.36, 0.55, m("skin"))
        cyl((x, y, hz + 0.33), 0.16, 0.12, m("skin"))
        sphere((x, y + 0.02, hz + 0.3), (0.4, 0.4, 0.22), m("hair"))
    else:
        sphere((x, y, hz), (0.45, 0.42, 0.45), m("skin"))
        sphere((x - 0.44, y, hz), (0.08, 0.06, 0.1), m("skin"))
        sphere((x + 0.44, y, hz), (0.08, 0.06, 0.1), m("skin"))
        for hx, hy, hzz in [(-0.28, 0.05, 0.28), (0, 0, 0.38), (0.28, 0.05, 0.28), (-0.15, 0.2, 0.36), (0.15, 0.2, 0.36), (-0.36, 0.15, 0.1), (0.36, 0.15, 0.1), (0, 0.3, 0.2)]:
            sphere((x + hx, y + hy, hz + hzz), (0.2, 0.2, 0.18), m("hair"))
    fy = y - (0.36 if lego else 0.4)
    sphere((x - 0.14, fy, hz + 0.05), (0.05, 0.03, 0.07), m("black"))
    sphere((x + 0.14, fy, hz + 0.05), (0.05, 0.03, 0.07), m("black"))
    sphere((x, fy + 0.03, hz - 0.2), (0.15, 0.03, 0.06), m("mouth"))
    if not lego:
        sphere((x - 0.25, fy + 0.04, hz - 0.08), (0.07, 0.02, 0.05), m("pink"))
        sphere((x + 0.25, fy + 0.04, hz - 0.08), (0.07, 0.02, 0.05), m("pink"))

def cat(x, y, z):
    z += CJ
    sphere((x, y, z + 0.45), (0.5, 0.26, 0.24), m("cat"))
    for sx in (-0.3, 0.3):
        capsule((x + sx, y, z + 0.4), (x + sx * 1.3, y, z + 0.08), 0.07, m("cat"))
    for k in range(3):
        sphere((x - 0.1 + k * 0.17, y - 0.12, z + 0.6), (0.035, 0.14, 0.03), m("cat2"))
    capsule((x + 0.45, y, z + 0.5), (x + 0.7, y, z + 0.85), 0.06, m("cat"))
    capsule((x + 0.7, y, z + 0.85), (x + 0.68, y, z + 1.15), 0.06, m("cat"))
    sphere((x - 0.5, y - 0.05, z + 0.72), (0.27, 0.25, 0.25), m("cat"))
    for ex in (-0.66, -0.36):
        bpy.ops.mesh.primitive_cone_add(vertices=4 if LOWPOLY else 16, radius1=0.09, depth=0.2, location=(x + ex, y - 0.05, z + 0.98))
        finish(bpy.context.object, m("cat"), sub=False)
    sphere((x - 0.6, y - 0.28, z + 0.76), (0.035, 0.02, 0.05), m("black"))
    sphere((x - 0.4, y - 0.28, z + 0.76), (0.035, 0.02, 0.05), m("black"))
    sphere((x - 0.5, y - 0.27, z + 0.64), (0.09, 0.05, 0.06), m("white"))

def tree(x, y, z, s):
    if STYLE == "lego":
        box((x, y, z + 0.4 * s), (0.25 * s, 0.25 * s, 0.8 * s), m("trunk"))
        for k, w in enumerate((1.2, 0.9, 0.6)):
            box((x, y, z + (0.95 + k * 0.35) * s), (w * s, w * s, 0.35 * s), m("leaf"))
    else:
        cyl((x, y, z + 0.5 * s), 0.12 * s, 1.0 * s, m("trunk"))
        sphere((x, y, z + 1.3 * s), (0.6 * s, 0.6 * s, 0.75 * s), m("leaf"))

def cloud(x, y, z, s):
    for dx, dz, r in [(-0.8, 0, 0.6), (0, 0.3, 0.8), (0.8, 0, 0.6), (0.2, -0.15, 0.6)]:
        sphere((x + dx * s, y, z + dz * s), (r * s, r * s * 0.7, r * s), m("cloud"))

def balloon(x, y, z):
    sphere((x, y, z), (0.85, 0.85, 1.0), m("red"))
    for a in (-0.45, 0.0, 0.45):
        sphere((x + a * 0.95, y - 0.1, z + 0.02), (0.17, 0.8, 0.98), m("white"))
    box((x, y, z - 1.45), (0.4, 0.4, 0.3), m("basket"), 0.03)
    capsule((x - 0.25, y, z - 0.85), (x - 0.15, y, z - 1.3), 0.015, m("basket"))
    capsule((x + 0.25, y, z - 0.85), (x + 0.15, y, z - 1.3), 0.015, m("basket"))

def sun(x, y, z):
    sphere((x, y, z), (0.8, 0.3, 0.8), m("sun", rough=0.6))
    for k in range(8):
        a = k * math.pi / 4 + T * 0.15
        capsule((x + 1.05 * math.cos(a), y, z + 1.05 * math.sin(a)), (x + 1.4 * math.cos(a), y, z + 1.4 * math.sin(a)), 0.1, m("sun", rough=0.6))

# ---------- mundo ----------
def build():
    sky_back = STYLE in ("massinha", "lego", "maquete")
    if STYLE == "maquete":
        # mesa de madeira e base da maquete
        wood = mat("wood", (0.28, 0.13, 0.05), 0.35, bump="none")
        box((0, 0, -0.42), (30, 30, 0.4), wood)
        box((0, 2.5, -0.25), (8.5, 7, 0.3), m("grass2"))
        bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 6, 3.6), rotation=(1.5708, 0, 0))
        o = bpy.context.object; o.scale = (7.5, 7.8, 1); finish(o, m("sky"), sub=False)
        wall = mat("wall", (0.55, 0.5, 0.42), 0.9, bump="none")
        bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 22, 8), rotation=(1.5708, 0, 0))
        o = bpy.context.object; o.scale = (60, 40, 1); finish(o, wall, sub=False)
    elif sky_back:
        bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 16, 6), rotation=(1.5708, 0, 0))
        o = bpy.context.object; o.scale = (30, 30, 1); finish(o, m("sky", rough=0.8), sub=False)
    if STYLE == "lego":
        # pinos na placa do céu e no chão
        stud = cyl((-15, 15.9, -9), 0.13, 0.12, m("sky", rough=0.15), rot=(1.5708, 0, 0), verts=16)
        a = stud.modifiers.new("ax", "ARRAY"); a.count = 75; a.relative_offset_displace = (0, 0, 0); a.use_relative_offset = False; a.use_constant_offset = True; a.constant_offset_displace = (0.4, 0, 0)
        b = stud.modifiers.new("az", "ARRAY"); b.count = 75; b.use_relative_offset = False; b.use_constant_offset = True; b.constant_offset_displace = (0, 0, 0.4)
    # chão e colina
    g = m("grass")
    if STYLE != "maquete":
        bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 10, 0)); finish(bpy.context.object, g, sub=False)
        sphere((0, 14, -9), (16, 6, 11.4), m("grass2"))
    else:
        sphere((0, 4.5, -2.0), (4.2, 2.5, 2.6), g)
    if STYLE == "lego":
        stud = cyl((-10, -4, 0.06), 0.13, 0.12, g, verts=16)
        a = stud.modifiers.new("ax", "ARRAY"); a.count = 50; a.use_relative_offset = False; a.use_constant_offset = True; a.constant_offset_displace = (0.4, 0, 0)
        b = stud.modifiers.new("ay", "ARRAY"); b.count = 40; b.use_relative_offset = False; b.use_constant_offset = True; b.constant_offset_displace = (0, 0.4, 0)
    s = 0.55 if STYLE == "maquete" else 1.0
    if STYLE == "maquete":
        for x, y, ts in [(-3.2, 4.5, 0.9), (-2.4, 5.2, 0.6), (3.3, 4.8, 0.8), (2.6, 5.5, 0.55)]:
            tree(x, y, -0.1, ts)
        for x, z, cs in [(2.4, 6.7, 0.6), (-2.6, 5.0, 0.55), (2.9, 4.2, 0.5)]:
            cloud(x, 5.8, z, cs)
        balloon(2.3 + 0.1 * math.sin(T), 5.5, 5.6 + 0.08 * T)
        sun(-2.3, 5.85, 6.4)
    else:
        for x, y, ts in [(-4.5, 9, 1.4), (-3.3, 10, 1.0), (4.8, 10, 1.2), (3.6, 11, 0.8)]:
            tree(x, y, 0, ts)
        for x, z, cs in [(3.8, 9.5, 1.0), (-4.6, 5.2, 0.9), (4.8, 4.8, 0.9)]:
            cloud(x, 11, z, cs)
        balloon(3.0 + 0.15 * math.sin(T * 1.3), 7, 7.3 + 0.18 * T)
        sun(-3.1, 10, 9.6)
    k = s
    boy(-0.2 * k, 0, 0) if STYLE != "maquete" else None
    if STYLE == "maquete":
        # personagens menores, como bonequinhos na maquete
        for o in list(bpy.data.objects):
            o.select_set(False)
        before = set(bpy.data.objects)
        boy(-0.2, 2.0, 0.05); cat(1.6, 1.6, 0.05)
        new = [o for o in bpy.data.objects if o not in before]
        for o in new:
            o.location = (o.location.x * 0.62, 2.0 + (o.location.y - 2.0) * 0.62, 0.05 + (o.location.z - 0.05) * 0.62)
            o.scale = (o.scale.x * 0.62, o.scale.y * 0.62, o.scale.z * 0.62)
    else:
        cat(1.45, -0.6, 0)

def lights_camera():
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (*C["sky"], 1) if STYLE in ("3d", "ps2") else (0.6, 0.6, 0.62, 1)
    bg.inputs["Strength"].default_value = 1.3
    bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), math.radians(-25), math.radians(-20)))
    L = bpy.context.object.data; L.energy = 4.5 if STYLE != "maquete" else 3.0; L.angle = math.radians(8 if STYLE in ("massinha", "maquete") else 3)
    if STYLE == "maquete":
        L.color = (1.0, 0.85, 0.65)
    bpy.ops.object.light_add(type="AREA", location=(-4, -8, 6)); a = bpy.context.object
    a.data.energy = 900; a.data.size = 8; a.rotation_euler = (math.radians(60), 0, math.radians(-25))
    loc, tgt, lens = ((0, -7.6, 1.5), (0, 0, 2.15), 30) if STYLE != "maquete" else ((0, -9.5, 2.2), (0, 3.0, 2.6), 42)
    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.object
    from mathutils import Vector
    d = Vector(tgt) - Vector(loc)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens
    sc.camera = cam
    if STYLE in ("maquete", "lego", "massinha", "3d"):
        cam.data.dof.use_dof = True
        cam.data.dof.focus_distance = d.length * (0.95 if STYLE != "maquete" else 0.93)
        cam.data.dof.aperture_fstop = {"maquete": 0.6, "lego": 2.2, "massinha": 3.5, "3d": 5.6}[STYLE]
    if STYLE == "ps2":
        # névoa de distância
        w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
        w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.35, 0.5, 0.75, 1)

build()
lights_camera()
r = sc.render
r.engine = "CYCLES"
sc.cycles.device = "CPU"
import os
sc.cycles.samples = int(os.environ.get("AMOSTRAS", 24 if STYLE == "ps2" else 48))
sc.cycles.use_denoising = True
r.resolution_x, r.resolution_y = (270, 480) if STYLE == "ps2" else (540, 960)
r.resolution_percentage = 100
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
r.filepath = OUT
bpy.ops.render.render(write_still=True)
print("ok", OUT)
