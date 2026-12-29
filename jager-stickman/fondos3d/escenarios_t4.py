"""Escenarios de exterior/interior para los reels T4, todo en código (sin placas de stock).
Uso: blender -b --python fondos3d/escenarios_t4.py -- --escena trigal [--toma a|b --muestras 32]
Salida: fondos3d/t4_escenarios/<escena>_<toma>/fondo.png"""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K, cine3d as C  # noqa: E402

ES = K.arg("--escena", "trigal"); TOMA = K.arg("--toma", "a")
OUT = f"{K.AQ}/t4_escenarios/{ES}_{TOMA}"
sc = K.escena(); random.seed(11)
R = math.radians


def cam(loc, mira, lens=35, fstop=2.8, **kw):
    dx, dy, dz = (mira[i] - loc[i] for i in range(3))
    yaw = math.degrees(math.atan2(dy, dx)) - 90; pitch = 90 + math.degrees(math.atan2(dz, math.hypot(dx, dy)))
    return K.camara(sc, loc, (pitch, 0, yaw), lens, mira, fstop, **kw)


def cielo_atardecer(elev=6.0, rot=200.0, fuerza=0.35):
    w = bpy.data.worlds.new("cielo"); sc.world = w; nt = w.node_tree
    sk = nt.nodes.new("ShaderNodeTexSky")
    for t in ("NISHITA", "MULTIPLE_SCATTERING", "PREETHAM"):
        try:
            sk.sky_type = t; break
        except Exception:
            pass
    try:
        sk.sun_elevation = math.radians(elev); sk.sun_rotation = math.radians(rot)
    except Exception:
        pass
    nt.links.new(sk.outputs["Color"], nt.nodes["Background"].inputs["Color"]); nt.nodes["Background"].inputs["Strength"].default_value = fuerza
    bpy.ops.object.light_add(type="SUN", rotation=(math.radians(90 - elev), 0, math.radians(rot - 90))); l = bpy.context.object
    l.data.energy = 1.6; l.data.color = (1.0, 0.72, 0.45); l.data.angle = math.radians(3)


def espiga_malla():
    """Una espiga de trigo: tallo fino + espiga alargada con granos, como malla única para duplicar enlazada."""
    oro = K.mat("paja", (0.42, 0.26, 0.08), 0.6); grano = K.mat("grano", (0.5, 0.32, 0.1), 0.5)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.0035, depth=1.0, location=(0, 0, 0.5)); t = bpy.context.object; t.data.materials.append(oro)
    piezas = [t]
    for k in range(10):
        for s in (-1, 1):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.009, location=(s * 0.006, 0, 1.0 + k * 0.013))
            g = bpy.context.object; g.scale = (0.7, 0.7, 1.4); g.rotation_euler = (0, s * 0.4, 0); g.data.materials.append(grano); piezas.append(g)
    bpy.ops.object.select_all(action="DESELECT")
    for p in piezas: p.select_set(True)
    bpy.context.view_layer.objects.active = t; bpy.ops.object.join()
    for p in t.data.polygons: p.use_smooth = True
    t.name = "espiga0"
    return t


if ES == "trigal":                     # trigal de Australia al atardecer (la «guerra» de 1932)
    bpy.ops.mesh.primitive_plane_add(size=120, location=(0, 30, 0))
    bpy.context.object.data.materials.append(K.mat("rastrojo", (0.55, 0.38, 0.14), 0.9))
    base = espiga_malla()
    n = 0
    for i in range(9000):
        y = 2.0 + random.random() ** 1.6 * 40; x = random.uniform(-0.5, 0.5) * (4 + y * 1.0)
        if TOMA == "b" and abs(x) < 0.8 and y < 6:
            continue                                            # calle libre en la toma b (por donde corren)
        o = bpy.data.objects.new(f"esp{i}", base.data); sc.collection.objects.link(o)
        h = random.uniform(0.85, 1.15); o.location = (x, y, 0); o.scale = (1, 1, h)
        o.rotation_euler = (R(random.uniform(-8, 8)), R(random.uniform(-8, 8)), random.uniform(0, 6.28)); n += 1
    for i in range(40):                                   # espigas muy cerca de cámara (capa frente)
        x = random.uniform(-1.3, 1.3); y = random.uniform(0.6, 1.6)
        if abs(x) < 0.45: continue
        o = bpy.data.objects.new(f"cerca{i}", base.data); sc.collection.objects.link(o)
        o.location = (x, y, 0); o.scale = (1.6, 1.6, random.uniform(0.9, 1.3)); o.rotation_euler = (R(random.uniform(-10, 10)), R(random.uniform(-10, 10)), 0)
    base.location = (100, 100, -10)
    cielo_atardecer(4.0, 160.0, 0.22)
    colina = K.mat("colina", (0.35, 0.18, 0.1), 0.9)
    for i, (x, y, r) in enumerate(((-30, 90, 14), (-5, 110, 20), (25, 95, 16), (50, 120, 22))):
        K.esfera(sc, f"colina{i}", r, colina, (x, y, -r * 0.55), (1.8, 1, 0.6))
    if TOMA == "a":
        cam((0, 0, 1.05), (0, 8, 2.6), 32, 2.8, niebla=(0.98, 0.72, 0.45), niebla_ini=10.0, niebla_prof=70.0, niebla_fuerza=0.12)
    else:
        cam((0.3, 0, 0.55), (0, 6, 0.8), 24, 3.5, niebla=(0.98, 0.72, 0.45), niebla_ini=10.0, niebla_prof=70.0, niebla_fuerza=0.12)
K.render_capas(sc, OUT, cerca=K.arg('--cerca', 3.0), lejos=K.arg('--lejos', 30.0))
