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
elif ES == "correos":                 # oficina de correos de 1913: a = tras el mostrador (Jager de empleado) · b = sala
    mad = C.pbr("madera", "wood_table_001", escala=1.0, tinte=(0.75, 0.55, 0.38))
    mad_osc = C.pbr("madera_osc", "wood_table_001", escala=1.0, tinte=(0.4, 0.25, 0.15))
    yeso = C.pbr("yeso", "plastered_wall_04", escala=1.2, tinte=(0.78, 0.82, 0.7))
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 5, 0)); bpy.context.object.data.materials.append(mad_osc)
    K.caja(sc, "pared", (14, 0.2, 5), yeso, (0, 4.2, 2.5))
    K.caja(sc, "zocalo", (14, 0.25, 1.0), mad_osc, (0, 4.05, 0.5))
    for i in range(7):                 # casilleros
        for j in range(5):
            x = -2.1 + i * 0.6; z = 1.3 + j * 0.42
            K.caja(sc, f"cas{i}{j}", (0.58, 0.4, 0.4), mad, (x, 3.85, z), bisel=0.004)
            K.caja(sc, f"hue{i}{j}", (0.5, 0.01, 0.33), K.mat("hueco_c", (0.05, 0.03, 0.02), 0.9), (x, 3.647, z), bisel=0.0)
            if random.random() < 0.5:   # cartas y paquetitos en los casilleros
                K.caja(sc, f"carta{i}{j}", (0.3, 0.2, 0.18 + random.random() * 0.1), K.mat("sobre", (0.85, 0.8, 0.65) if random.random() < 0.6 else (0.5, 0.35, 0.2), 0.8),
                       (x + random.uniform(-0.08, 0.08), 3.7, z - 0.06), bisel=0.003)
    K.cilindro(sc, "reloj", 0.32, 0.06, K.mat("reloj", (0.92, 0.9, 0.82), 0.5), (2.6, 4.05, 3.3), (R(90), 0, 0))
    K.cilindro(sc, "aro", 0.35, 0.05, K.mat("laton_r", (0.95, 0.68, 0.32), 0.25, metal=1.0), (2.6, 4.07, 3.3), (R(90), 0, 0))
    for k in range(2):                 # agujas del reloj
        K.caja(sc, f"aguja{k}", (0.02, 0.01, 0.22 - k * 0.07), K.mat("aguja", (0.05, 0.05, 0.05), 0.4), (2.6, 4.0, 3.3 + (0.11 - k * 0.035)), (0, R(30 + k * 120), 0))
    for x in (-1.8, 1.4):              # lámparas colgantes
        K.cilindro(sc, f"cable{x}", 0.008, 1.4, K.mat("cable", (0.05, 0.05, 0.05), 0.5), (x, 2.2, 4.3))
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.28, radius2=0.06, depth=0.22, location=(x, 2.2, 3.5)); l = bpy.context.object
        l.data.materials.append(K.mat("pantalla", (0.1, 0.25, 0.15), 0.4, metal=0.3))
        bpy.ops.object.light_add(type="POINT", location=(x, 2.2, 3.35)); pl = bpy.context.object; pl.data.energy = 380; pl.data.color = (1.0, 0.78, 0.5); pl.data.shadow_soft_size = 0.15
    bpy.ops.object.light_add(type="AREA", location=(-4, 1.0, 3.0)); ar = bpy.context.object; ar.data.energy = 2600; ar.data.size = 3.0
    ar.rotation_euler = (0, R(-70), 0); ar.data.color = (1.0, 0.92, 0.8)
    K.cielo(sc, "brown_photostudio_02_2k.hdr", 0.9)
    bpy.ops.object.light_add(type="AREA", location=(0.5, -2.5, 2.6)); rl = bpy.context.object; rl.data.energy = 700; rl.data.size = 3.0; rl.rotation_euler = (R(60), 0, 0); rl.data.color = (1.0, 0.9, 0.78)
    if TOMA == "a":                    # mostrador en primer término (capa frente): Jager queda detrás, de empleado
        K.caja(sc, "mostrador", (6, 0.7, 0.06), mad, (0, 0.55, 1.05), bisel=0.01)
        K.caja(sc, "frontal", (6, 0.06, 1.05), mad_osc, (0, 0.22, 0.52), bisel=0.01)
        for i in range(6):
            K.caja(sc, f"panel{i}", (0.8, 0.02, 0.7), mad, (-2.5 + i * 1.0, 0.18, 0.55), bisel=0.01)
        cam((0, -1.4, 1.42), (0, 3.0, 1.35), 30, 4.0, niebla=(0.7, 0.6, 0.5), niebla_ini=6.0, niebla_prof=30.0, niebla_fuerza=0.05)
        CERCA = 2.0
    else:                              # sala: suelo libre, casilleros detrás
        K.caja(sc, "banco", (1.6, 0.4, 0.45), mad_osc, (2.2, 2.9, 0.23), bisel=0.01)
        cam((0.3, -2.4, 1.15), (0, 3.0, 1.5), 28, 4.0, niebla=(0.7, 0.6, 0.5), niebla_ini=6.0, niebla_prof=30.0, niebla_fuerza=0.05)
        CERCA = -100.0
elif ES == "via":                      # campo de EE. UU. con vía de tren y postes de telégrafo (de día, sol bajo)
    cesped = K.mat("cesped", (0.07, 0.13, 0.03), 0.9)
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 60, 0)); bpy.context.object.data.materials.append(cesped)
    grava = C.pbr("balasto", "gravel_floor_02", escala=0.3, tinte=(0.55, 0.5, 0.45))
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 6.0, 0.02)); b = bpy.context.object; b.scale = (120, 2.2, 1); b.data.materials.append(grava)
    hierro = K.mat("rail", (0.35, 0.33, 0.32), 0.35, metal=0.9); traviesa = C.pbr("trav", "wood_table_001", escala=1.5, tinte=(0.35, 0.25, 0.18))
    for y in (5.28, 6.72):
        K.caja(sc, f"rail{y}", (120, 0.07, 0.09), hierro, (0, y, 0.14), bisel=0.0)
    for i in range(160):
        K.caja(sc, f"trav{i}", (0.22, 2.4, 0.1), traviesa, (-60 + i * 0.75, 6.0, 0.07), bisel=0.0)
    poste = C.pbr("poste", "wood_table_001", escala=2.0, tinte=(0.45, 0.35, 0.25))
    for i in range(24):
        x = -30 + i * 2.6
        K.cilindro(sc, f"poste{i}", 0.08, 6.0, poste, (x, 8.6, 3.0))
        K.caja(sc, f"cruceta{i}", (0.06, 1.4, 0.08), poste, (x, 8.6, 5.6))
    hierba = espiga_malla()
    for p in hierba.data.materials: pass
    hierba.data.materials.clear(); hierba.data.materials.append(K.mat("hierba", (0.06, 0.12, 0.025), 0.8))
    for i in range(9000):
        y = random.choice((random.uniform(0.6, 4.8), random.uniform(0.6, 4.8), random.uniform(7.4, 30)))
        x = random.uniform(-0.6, 0.6) * (6 + y * 1.2)
        o = bpy.data.objects.new(f"hb{i}", hierba.data); sc.collection.objects.link(o)
        o.location = (x, y, 0); o.scale = (1, 1, random.uniform(0.35, 0.7)); o.rotation_euler = (R(random.uniform(-15, 15)), R(random.uniform(-15, 15)), random.uniform(0, 6.28))
    hierba.location = (100, 100, -10)
    for i, (x, y, r) in enumerate(((-40, 110, 18), (-10, 130, 26), (30, 120, 20), (60, 140, 28))):
        K.esfera(sc, f"loma{i}", r, K.mat("loma", (0.22, 0.3, 0.14), 0.9), (x, y, -r * 0.6), (2.0, 1, 0.6))
    bosque = K.mat("bosque", (0.03, 0.07, 0.02), 0.9)
    for i in range(90):                # linde de bosque lejano: muchas copas solapadas, oscuras
        x = random.uniform(-70, 70); y = random.uniform(55, 75); r = random.uniform(2.5, 4.5)
        K.esfera(sc, f"copa{i}", r, bosque, (x, y, r * 0.8), (1, 1, random.uniform(0.9, 1.4)))
    cielo_atardecer(14.0, 120.0, 0.32)
    cam((0, -1.0, 1.4), (0, 8, 1.9), 28, 4.0, niebla=(0.75, 0.82, 0.9), niebla_ini=20.0, niebla_prof=120.0, niebla_fuerza=0.1)
    CERCA = -100.0
if ES == "trigal":
    CERCA = K.arg('--cerca', 3.0)
K.render_capas(sc, OUT, cerca=K.arg('--cerca', CERCA), lejos=K.arg('--lejos', 30.0))
