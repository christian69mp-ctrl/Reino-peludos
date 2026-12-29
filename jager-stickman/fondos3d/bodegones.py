"""Bodegones de producto para los reels T4 (objetos en Blender; los seres vivos van con placas reales).
Mesa de madera, pared de fondo desenfocada, luz de estudio (HDRI brown_photostudio + caja de luz) y foco corto.
Uso: blender -b --python fondos3d/bodegones.py -- --objeto balas [--toma a|b --muestras 32]
Objetos: balas · plastilina · paquete · pastillas · ketchup · guisantes · burbujas
Salida: fondos3d/t4_bodegones/<objeto>_<toma>/fondo.png"""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K, cine3d as C  # noqa: E402

OB = K.arg("--objeto", "balas"); TOMA = K.arg("--toma", "a")
OUT = f"{K.AQ}/t4_bodegones/{OB}_{TOMA}"
sc = K.escena(); random.seed(7)
R = math.radians


def estudio(pared=(0.5, 0.46, 0.42), luz=60, hdr_fuerza=0.7, rot=0, mesa=1.0):
    bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0, 0))
    bpy.context.object.data.materials.append(C.pbr("mesa", "wood_table_001", escala=mesa))
    K.caja(sc, "pared", (8, 0.1, 4), C.pbr("pared", "plastered_wall_04", escala=1.5, tinte=pared), (0, 1.6, 2.0), bisel=0)
    K.cielo(sc, "brown_photostudio_02_2k.hdr", hdr_fuerza, rot)
    bpy.ops.object.light_add(type="AREA", location=(0.7, -0.6, 1.0)); l = bpy.context.object
    l.data.energy = luz; l.data.size = 0.8; l.rotation_euler = (R(45), R(35), 0); l.data.color = (1.0, 0.93, 0.85)
    bpy.ops.object.light_add(type="AREA", location=(-0.8, 0.6, 0.6)); l = bpy.context.object      # contraluz frío
    l.data.energy = luz * 0.5; l.data.size = 0.5; l.rotation_euler = (R(-60), R(-40), 0); l.data.color = (0.8, 0.88, 1.0)


def blob(nombre, r, m, loc, semilla, aplasta=0.75):
    o = K.roca(sc, nombre, r, m, loc, semilla); o.scale.z *= aplasta / 0.62 * 0.9
    return o


def cam(loc, mira, lens=50, fstop=2.0, **kw):
    dx, dy, dz = (mira[i] - loc[i] for i in range(3))
    yaw = math.degrees(math.atan2(dy, dx)) - 90; pitch = 90 + math.degrees(math.atan2(dz, math.hypot(dx, dy)))
    return K.camara(sc, loc, (pitch, 0, yaw), lens, mira, fstop, niebla_fuerza=0.0, **kw)


if OB == "balas":                      # cartuchos de fusil de 1932: latón y punta de cobre
    estudio(pared=(0.32, 0.3, 0.27), luz=45)
    laton = K.mat("laton", (0.8, 0.52, 0.18), 0.25, metal=1.0); cobre = K.mat("cobre", (0.8, 0.42, 0.25), 0.25, metal=1.0)
    for i in range(7):
        x = -0.06 + i * 0.02; y = 0.0 + 0.004 * math.sin(i * 2)
        K.cilindro(sc, f"vaina{i}", 0.0062, 0.048, laton, (x, y, 0.024))
        K.cilindro(sc, f"cuello{i}", 0.0042, 0.012, laton, (x, y, 0.054))
        K.esfera(sc, f"punta{i}", 0.0041, cobre, (x, y, 0.066), (1, 1, 2.6))
    for i, (x, y, a) in enumerate(((0.03, -0.05, 20), (-0.04, -0.06, -35))):
        K.cilindro(sc, f"tum{i}", 0.0062, 0.06, laton, (x, y, 0.0062), (0, R(90), R(a)))
    cam((0.0, -0.26, 0.07) if TOMA == "a" else (0.04, -0.14, 0.05), (0.0, 0.0, 0.04), 60 if TOMA == "a" else 85, 2.2)
elif OB == "plastilina":               # botes de masa de colores con tapa, figuritas y una culebrilla
    estudio(pared=(0.55, 0.6, 0.68), luz=55)
    cols = [(0.75, 0.01, 0.005), (0.8, 0.45, 0.0), (0.0, 0.08, 0.6), (0.01, 0.35, 0.04)]
    for i, c in enumerate(cols):
        x = -0.12 + i * 0.08; y = 0.05 + 0.02 * (i % 2)
        K.cilindro(sc, f"bote{i}", 0.032, 0.055, K.mat(f"bote{i}", (0.6, 0.58, 0.55), 0.35), (x, y, 0.0275))
        if i != 1:
            K.cilindro(sc, f"tapa{i}", 0.034, 0.012, K.mat(f"tapa{i}", c, 0.3), (x, y, 0.06))
        else:
            blob("masa_bote", 0.03, K.mat("masa1", c, 0.75, sheen=0.3), (x, y, 0.055), 4, 0.5)
            K.cilindro(sc, "tapa_suelta", 0.034, 0.012, K.mat("tapa_s", c, 0.3), (x + 0.03, y - 0.09, 0.006), (R(8), 0, 0))
    for i, c in enumerate(cols):
        blob(f"bola{i}", 0.018, K.mat(f"masa_b{i}", c, 0.75, sheen=0.3), (-0.1 + i * 0.06, -0.06 - 0.015 * (i % 2), 0.012), 10 + i)
    cam((0.0, -0.5, 0.15) if TOMA == "a" else (-0.02, -0.25, 0.08), (0.0, 0.01, 0.03), 50 if TOMA == "a" else 80, 2.4)
elif OB == "paquete":                  # paquete postal de 1913: caja de cartón, cordel y etiqueta (los sellos van en 2D)
    estudio(pared=(0.45, 0.4, 0.33), luz=70, mesa=0.8)
    carton = K.mat("carton", (0.32, 0.17, 0.07), 0.85); cordel = K.mat("cordel", (0.45, 0.38, 0.26), 0.9)
    K.caja(sc, "caja", (0.42, 0.3, 0.26), carton, (0, 0.05, 0.13), (0, 0, R(-8)), bisel=0.006)
    K.caja(sc, "cordel1", (0.425, 0.01, 0.265), cordel, (0, 0.05, 0.13), (0, 0, R(-8)), bisel=0.002)
    K.caja(sc, "cordel2", (0.01, 0.305, 0.265), cordel, (0, 0.05, 0.13), (0, 0, R(-8)), bisel=0.002)
    K.caja(sc, "etiqueta", (0.14, 0.09, 0.003), K.mat("etiqueta", (0.6, 0.55, 0.45), 0.7), (0.1, 0.0, 0.262), (0, 0, R(-8)), bisel=0)
    cam((0.15, -0.95, 0.55) if TOMA == "a" else (0.05, -0.6, 0.42), (0.0, 0.05, 0.14), 45 if TOMA == "a" else 60, 2.8)
elif OB == "pastillas":                # frasco de botica ámbar con pastillas rojas
    estudio(pared=(0.36, 0.3, 0.24), luz=55)
    ambar = C.cristal("ambar", (0.75, 0.38, 0.08), 0.03)
    K.cilindro(sc, "frasco", 0.035, 0.1, ambar, (0.02, 0.06, 0.05))
    K.cilindro(sc, "cuello", 0.016, 0.025, ambar, (0.02, 0.06, 0.112))
    K.cilindro(sc, "corcho", 0.017, 0.02, K.mat("corcho", (0.6, 0.42, 0.25), 0.9), (0.02, 0.06, 0.13))
    K.cilindro(sc, "etiq", 0.0355, 0.03, K.mat("etiq_p", (0.5, 0.42, 0.3), 0.7), (0.02, 0.06, 0.05))
    roja = K.mat("pastilla", (0.6, 0.06, 0.05), 0.4)
    for i in range(14):
        a = random.uniform(0, 6.28); r = random.uniform(0.04, 0.11)
        K.esfera(sc, f"p{i}", 0.007, roja, (-0.03 + r * math.cos(a) * 0.8, -0.02 + r * math.sin(a) * 0.4, 0.003), (1, 1, 0.45))
    cam((-0.05, -0.32, 0.09) if TOMA == "a" else (-0.02, -0.18, 0.04), (0.0, 0.03, 0.04), 60 if TOMA == "a" else 85, 2.0)
elif OB == "ketchup":                  # botella de cristal de kétchup, tomates y patatas fritas
    estudio(pared=(0.6, 0.55, 0.5), luz=60)
    rojo = K.mat("ketchup", (0.55, 0.015, 0.008), 0.07)
    K.cilindro(sc, "botella", 0.035, 0.13, rojo, (0.0, 0.05, 0.065))
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.035, radius2=0.014, depth=0.07, location=(0.0, 0.05, 0.165))
    o = bpy.context.object; o.data.materials.append(rojo); [setattr(p, "use_smooth", True) for p in o.data.polygons]
    K.cilindro(sc, "tapon", 0.016, 0.025, K.mat("tapon", (0.9, 0.9, 0.88), 0.3), (0.0, 0.05, 0.212))
    K.cilindro(sc, "etiq", 0.0355, 0.05, K.mat("etiq_k", (0.55, 0.5, 0.38), 0.6), (0.0, 0.05, 0.06))
    tom = K.mat("tomate", (0.7, 0.05, 0.02), 0.18); verde = K.mat("rabito", (0.15, 0.35, 0.08), 0.6)
    for i, (x, y, r) in enumerate(((0.09, 0.02, 0.032), (-0.085, 0.0, 0.028), (0.13, 0.09, 0.03))):
        K.esfera(sc, f"tom{i}", r, tom, (x, y, r * 0.85), (1, 1, 0.85)); K.cilindro(sc, f"rab{i}", 0.004, 0.012, verde, (x, y, r * 1.7))
    patata = K.mat("patata", (0.9, 0.65, 0.25), 0.55)
    for i in range(7):
        K.caja(sc, f"pat{i}", (0.07, 0.009, 0.009), patata, (-0.06 + random.uniform(-0.03, 0.03), -0.07 + i * 0.006, 0.005 + 0.009 * (i % 2)), (0, 0, R(random.uniform(-40, 40))), bisel=0.002)
    cam((0.0, -0.4, 0.11) if TOMA == "a" else (0.02, -0.22, 0.12), (0.0, 0.04, 0.08), 55 if TOMA == "a" else 70, 2.4)
elif OB == "guisantes":                # guisantes secos y una cerbatana de latón
    estudio(pared=(0.3, 0.33, 0.3), luz=50)
    gm = K.mat("guisante", (0.12, 0.28, 0.03), 0.55)
    for i in range(70):
        a = random.uniform(0, 6.28); r = abs(random.gauss(0, 0.035))
        K.roca(sc, f"g{i}", 0.0042, gm, (r * math.cos(a), r * math.sin(a), 0.004 + max(0, 0.02 - r * 0.5)), i)
    K.cilindro(sc, "cerbatana", 0.006, 0.45, K.mat("cerb", (0.7, 0.5, 0.25), 0.3, metal=1.0), (0.03, 0.08, 0.006), (0, R(90), R(-15)))
    cam((0.0, -0.22, 0.07) if TOMA == "a" else (0.01, -0.12, 0.035), (0.0, 0.0, 0.01), 60 if TOMA == "a" else 90, 2.0)
elif OB == "burbujas":                 # lámina de plástico de burbujas sobre la mesa
    estudio(pared=(0.5, 0.55, 0.6), luz=70)
    plast = K.mat("plastico", (0.62, 0.68, 0.74), 0.1)
    _b = plast.node_tree.nodes["Principled BSDF"]; _b.inputs["Transmission Weight"].default_value = 0.75; _b.inputs["IOR"].default_value = 1.3
    _b.inputs["Coat Weight"].default_value = 0.6
    K.caja(sc, "papel", (0.5, 0.4, 0.002), K.mat("papel_kraft", (0.75, 0.62, 0.45), 0.8), (0, 0.02, 0.0), bisel=0)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.02, 0.0025)); base = bpy.context.object; base.scale = (0.4, 0.3, 1); base.data.materials.append(plast)
    n = 0
    for i in range(16):
        for j in range(12):
            x = -0.19 + i * 0.025 + (0.0125 if j % 2 else 0); y = -0.13 + j * 0.0217
            if abs(x) > 0.2:
                continue
            if (i, j) in ((6, 4), (10, 7)):
                continue                                       # dos explotadas
            K.esfera(sc, f"b{n}", 0.0095, plast, (x, y, 0.003), (1, 1, 0.55)); n += 1
    cam((0.0, -0.2, 0.09) if TOMA == "a" else (0.02, -0.11, 0.04), (0.0, 0.0, 0.0), 50 if TOMA == "a" else 85, 2.2)
K.render(sc, OUT)
