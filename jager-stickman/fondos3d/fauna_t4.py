"""Fauna y objetos 3D de los reels T4 como CAPAS con alfa (sprites) para que Jager 2D interactúe con ellos en el
compositor (empujar, botar, iluminarse). Todo procedural: sin imágenes de stock.
Uso: blender -b --python fondos3d/fauna_t4.py -- --sprite emu --pose pie [--muestras 32]
Salida: fondos3d/t4_sprites/<sprite>_<pose>.png  (1080×1350, fondo transparente, sombra de contacto incluida)"""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K, cine3d as C  # noqa: E402

SP = K.arg("--sprite", "emu"); PO = K.arg("--pose", "pie")
OUT = f"{K.AQ}/t4_sprites"; os.makedirs(OUT, exist_ok=True)
sc = K.escena(); random.seed(5)
sc.render.resolution_x, sc.render.resolution_y = 1080, 1350
R = math.radians


def tubo(nombre, pts, r, m, r_fin=None):
    """Tubo suave por una lista de puntos (curva bezier con bisel)."""
    cu = bpy.data.curves.new(nombre, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 6
    sp = cu.splines.new("NURBS"); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        w = 1.0 if r_fin is None else 1 + (r_fin / r - 1) * i / (len(pts) - 1)
        sp.points[i].co = (*p, 1); sp.points[i].radius = w
    sp.use_endpoint_u = True; sp.order_u = min(4, len(pts))
    o = bpy.data.objects.new(nombre, cu); sc.collection.objects.link(o); cu.materials.append(m)
    return o


def plumas(nombre, centro, radios, m, n=900, largo=0.16, caida=0.12):
    """Cuerpo de plumas desgreñadas: elipsoide + cientos de hebras curvas que cuelgan."""
    K.esfera(sc, nombre + "_base", 1.0, m, centro, radios)
    bm = bmesh.new()
    for i in range(n):
        u = random.uniform(0, 2 * math.pi); v = math.acos(random.uniform(-0.85, 1.0))
        d = Vector((math.sin(v) * math.cos(u), math.sin(v) * math.sin(u), math.cos(v)))
        p0 = Vector((centro[0] + d.x * radios[0], centro[1] + d.y * radios[1], centro[2] + d.z * radios[2]))
        L = largo * random.uniform(0.7, 1.3); w = 0.012 * random.uniform(0.7, 1.2)
        pts = [p0 + d * (L * t * 0.35) + Vector((0, 0, -caida * t * t * (1.2 - d.z))) for t in (0, 0.33, 0.66, 1.0)]
        side = d.cross(Vector((0, 0, 1)));
        if side.length < 0.1: side = Vector((1, 0, 0))
        side.normalize()
        vs = []
        for k, p in enumerate(pts):
            ww = w * (1 - k / 3.5)
            vs.append((bm.verts.new(p - side * ww), bm.verts.new(p + side * ww)))
        for k in range(3):
            bm.faces.new((vs[k][0], vs[k][1], vs[k + 1][1], vs[k + 1][0]))
    me = bpy.data.meshes.new(nombre + "_hebras"); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nombre + "_hebras", me); sc.collection.objects.link(o); me.materials.append(m)
    mod = o.modifiers.new("solid", "SOLIDIFY"); mod.thickness = 0.004
    for p in me.polygons: p.use_smooth = True
    return o


def emu(pose="pie"):
    pluma = K.mat("pluma_emu", (0.16, 0.12, 0.09), 0.75, sheen=0.6)
    piel = K.mat("piel_cuello", (0.16, 0.24, 0.32), 0.5)
    pata = K.mat("pata", (0.22, 0.2, 0.18), 0.6)
    pico = K.mat("pico", (0.12, 0.1, 0.09), 0.35)
    plumas("emu", (-0.05, 0, 1.0), (0.5, 0.27, 0.3), pluma, n=1800, largo=0.22, caida=0.17)
    # cuello y cabeza
    if pose == "picotea":
        cuello = [(0.3, 0, 1.1), (0.45, 0, 1.0), (0.55, 0, 0.7), (0.6, 0, 0.4)]; cab = (0.62, 0, 0.32); rot = R(80)
    else:
        cuello = [(0.3, 0, 1.12), (0.4, 0, 1.35), (0.38, 0, 1.6), (0.44, 0, 1.78)]; cab = (0.48, 0, 1.82); rot = R(5)
    tubo("cuello", cuello, 0.055, piel, 0.035)
    mc = K.mat("pl_c", (0.12, 0.1, 0.09), 0.8, sheen=0.5)
    for ci in range(6):
        t = ci / 6; a, b = cuello[min(2, int(t * 3))], cuello[min(3, int(t * 3) + 1)]; f = t * 3 - int(t * 3)
        pc = tuple(a[i] + (b[i] - a[i]) * f for i in range(3))
        plumas(f"cuello_pl{ci}", pc, (0.05, 0.05, 0.05), mc, n=int(90 - ci * 12), largo=0.06 - ci * 0.007, caida=0.025)
    K.esfera(sc, "cabeza", 0.075, piel, cab, (1.25, 0.9, 0.85))
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.032, radius2=0.006, depth=0.11, location=(cab[0] + 0.12 * math.cos(rot), 0, cab[2] - 0.12 * math.sin(rot)), rotation=(0, R(90) + rot, 0))
    o = bpy.context.object; o.scale = (1, 1.4, 1); o.data.materials.append(pico)
    for sy in (-1, 1):
        K.esfera(sc, f"ojo{sy}", 0.016, K.mat("ojo", (0.35, 0.08, 0.02), 0.1), (cab[0] + 0.03, sy * 0.06, cab[2] + 0.02))
    # patas
    if pose.startswith("ciclo"):                          # ciclo de carrera de 6 fotogramas: ciclo0..ciclo5
        ph = int(pose[5:]) / 6 * 2 * math.pi
        zancada = (0.48 * math.sin(ph), 0.48 * math.sin(ph + math.pi))
    else:
        zancada = {"pie": (0.0, 0.0), "corre1": (0.45, -0.35), "corre2": (-0.35, 0.45), "picotea": (0.05, -0.05)}[pose]
    for k, (sy, za) in enumerate(((-0.1, zancada[0]), (0.1, zancada[1]))):
        hip = (0.0 + sy * 0.6, sy, 0.85); knee = (-0.12 + za * 0.25, sy, 0.48 + abs(za) * 0.1); foot = (za * 0.5 + sy * 0.9, sy, 0.03 + max(0, -za) * 0.15)
        tubo(f"muslo{k}", [hip, ((hip[0] + knee[0]) / 2, sy, (hip[2] + knee[2]) / 2), knee], 0.045, pata, 0.03)
        tubo(f"tibia{k}", [knee, ((knee[0] + foot[0]) / 2 + 0.02, sy, (knee[2] + foot[2]) / 2), foot], 0.028, pata, 0.022)
        for dd in (-0.45, 0, 0.45):
            tubo(f"dedo{k}{dd}", [foot, (foot[0] + 0.1 * math.cos(dd), sy + 0.1 * math.sin(dd), foot[2] - 0.02)], 0.012, pata)


def sombra_suelo():
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, 0)); p = bpy.context.object
    p.data.materials.append(K.mat("suelo", (0.5, 0.4, 0.3), 0.9)); p.is_shadow_catcher = True


if SP == "emu":
    emu(PO)
    sombra_suelo()
    K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 0.8, 120, (4.5, 25, -150))
    sc.render.film_transparent = True
    K.camara(sc, (1.2, -4.4, 1.05), (88, 0, 15), 50, (0.15, 0, 1.0), 8.0, niebla_fuerza=0.0)
elif SP == "camion":                  # camión militar de 1932 con ametralladora Lewis en la plataforma
    verde = C.pintura("verde_mil", (0.12, 0.16, 0.08), escamas=False, metal=0.1)
    goma = K.mat("goma", (0.03, 0.03, 0.03), 0.8); metal = K.mat("metal_gris", (0.2, 0.2, 0.21), 0.35, metal=1.0)
    madera = C.pbr("plataforma", "wood_table_001", escala=1.0, tinte=(0.7, 0.6, 0.5))
    K.caja(sc, "chasis", (3.4, 1.4, 0.2), metal, (0, 0, 0.75))
    K.caja(sc, "cabina", (1.1, 1.4, 1.2), verde, (1.0, 0, 1.45), bisel=0.08)
    K.caja(sc, "capo", (0.9, 1.1, 0.7), verde, (1.95, 0, 1.2), bisel=0.12)
    K.caja(sc, "ventana", (0.02, 1.0, 0.45), C.cristal("vent", (0.5, 0.6, 0.7), 0.05), (1.56, 0, 1.75))
    K.caja(sc, "plataforma", (2.0, 1.45, 0.12), madera, (-0.6, 0, 0.92))
    for x in (-1.55, -0.6, 0.35):
        for y in (-0.7, 0.7): K.caja(sc, f"poste{x}{y}", (0.06, 0.06, 0.45), madera, (x, y, 1.2))
    for x in (-1.1, 1.6):
        for y in (-0.72, 0.72):
            K.cilindro(sc, f"rueda{x}{y}", 0.42, 0.25, goma, (x, y, 0.42), (math.radians(90), 0, 0))
            K.cilindro(sc, f"llanta{x}{y}", 0.2, 0.27, metal, (x, y, 0.42), (math.radians(90), 0, 0))
    K.cilindro(sc, "faro", 0.1, 0.12, K.mat("faro", (1, 0.95, 0.8), 0.2, metal=0.8), (2.42, 0.4, 1.3), (0, math.radians(90), 0))
    # ametralladora en trípode
    for a in (0, 2.1, 4.2): K.cilindro(sc, f"tri{a}", 0.025, 0.8, metal, (-0.6 + 0.2 * math.cos(a), 0.2 * math.sin(a), 1.3), (0.4 * math.sin(a), -0.4 * math.cos(a), 0))
    K.cilindro(sc, "canon", 0.07, 1.3, metal, (-0.2, 0, 1.75), (0, math.radians(90), 0))
    K.cilindro(sc, "plato", 0.22, 0.06, metal, (-0.55, 0, 1.88))
    K.caja(sc, "culata", (0.5, 0.1, 0.15), madera, (-1.05, 0, 1.7))
    sombra_suelo()
    K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 0.8, 120, (4.5, 25, -150))
    sc.render.film_transparent = True
    K.camara(sc, (3.5, -7.5, 1.6), (85, 0, 25), 36, (0.2, 0, 1.1), 11.0, niebla_fuerza=0.0)
elif SP == "sombrero":                # sombrero de soldado australiano (ala ancha, un lado levantado)
    fieltro = K.mat("fieltro", (0.32, 0.26, 0.15), 0.85, sheen=0.4); cinta = K.mat("cinta", (0.12, 0.08, 0.05), 0.6)
    K.cilindro(sc, "ala", 0.36, 0.025, fieltro, (0, 0, 0.0125), v=64)
    K.cilindro(sc, "copa", 0.17, 0.16, fieltro, (0, 0, 0.1), v=64)
    K.cilindro(sc, "cinta", 0.172, 0.04, cinta, (0, 0, 0.05), v=64)
    K.esfera(sc, "tapa", 0.17, fieltro, (0, 0, 0.18), (1, 1, 0.35))
    for o in bpy.data.objects:
        if o.type == "MESH": o.rotation_euler = (math.radians(-12), math.radians(8), 0)
    sc.render.resolution_x, sc.render.resolution_y = 800, 500
    K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 1.0, 120, (4.5, 30, -150))
    sc.render.film_transparent = True
    K.camara(sc, (0, -2.2, 0.5), (78, 0, 0), 50, (0, 0, 0.08), 11.0, niebla_fuerza=0.0)
elif SP == "pinguino":                 # pingüino rey (Sir Nils Olav): pie (3/4) · frente · aletea (aletas arriba) · bronce (estatua)
    import fauna
    rz = {"pie": -55, "frente": -12, "aletea": -12, "bronce": -40}.get(PO, -55)
    fauna.pinguino_rey(sc, (0, 0, 0), math.radians(rz), 1.0, mirar=0.15 if PO == "pie" else 0.0, nombre="nils")
    bpy.context.view_layer.update()
    for o in list(bpy.data.objects):
        if o.type != "MESH" or not o.data.materials:
            continue
        if PO == "aletea" and o.data.materials[0].name.startswith("aleta_pinguino"):
            sx = 1 if o.location.x > 0 else -1
            o.rotation_euler = (0.05, sx * 1.15, 0); o.location = (sx * 0.30, 0.01, 0.55)
        if PO == "bronce":
            o.data.materials.clear(); o.data.materials.append(K.mat("bronce", (0.45, 0.3, 0.15), 0.3, metal=1.0))
    sombra_suelo()
    K.cielo(sc, "cloudy_vondelpark_4k.hdr", 1.0, 240, (2.6, 40, -35))
    sc.render.film_transparent = True
    K.camara(sc, (0.0, -2.5, 0.55), (89, 0, 0), 50, (0, 0, 0.5), 11.0, niebla_fuerza=0.0)
elif SP in ("boina", "medalla", "pluma"):     # atrezo pequeño del reel del pingüino
    if SP == "boina":                  # boina roja de general con insignia dorada
        K.esfera(sc, "boina", 0.2, K.mat("fieltro_r", (0.55, 0.03, 0.04), 0.8, sheen=0.6), (0, 0, 0.05), (1.0, 0.95, 0.32))
        K.cilindro(sc, "banda", 0.17, 0.035, K.mat("cuero_n", (0.03, 0.02, 0.02), 0.5), (0, 0, 0.0), v=64)
        K.esfera(sc, "insignia", 0.045, K.mat("oro", (1.0, 0.75, 0.3), 0.2, metal=1.0), (-0.08, -0.15, 0.07), (1, 0.35, 1))
        for o in bpy.data.objects:
            if o.type == "MESH": o.rotation_euler = (math.radians(-10), math.radians(-10), 0)
        cam = ((0, -1.6, 0.45), (74, 0, 0), 50, (0, 0, 0.03))
    elif SP == "medalla":              # tres medallas con cinta
        for k, c in enumerate(((0.75, 0.08, 0.1), (0.1, 0.25, 0.7), (0.9, 0.7, 0.1))):
            x = (k - 1) * 0.07
            K.caja(sc, f"cinta{k}", (0.05, 0.01, 0.08), K.mat(f"c{k}", c, 0.6, sheen=0.5), (x, 0, 0.1))
            K.cilindro(sc, f"disco{k}", 0.026, 0.008, K.mat("oro_m", (1.0, 0.75, 0.3), 0.2, metal=1.0), (x, -0.005, 0.035), (math.radians(90), 0, 0), v=48)
        cam = ((0, -0.9, 0.08), (88, 0, 0), 50, (0, 0, 0.07))
    else:                              # pluma suelta (plumón gris)
        bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.scale = (0.03, 0.09, 1)
        o.modifiers.new("d", "SUBSURF").levels = 2; o.rotation_euler = (math.radians(80), math.radians(20), 0)
        o.data.materials.append(K.mat("plumon", (0.75, 0.75, 0.78), 0.9, sheen=1.0))
        cam = ((0, -0.5, 0.0), (90, 0, 0), 50, (0, 0, 0))
    sc.render.resolution_x, sc.render.resolution_y = 600, 600
    K.cielo(sc, "brown_photostudio_02_2k.hdr", 1.1)
    sc.render.film_transparent = True
    K.camara(sc, *cam, 11.0, niebla_fuerza=0.0)
sc.render.image_settings.color_mode = "RGBA"; sc.render.image_settings.color_depth = "8"
sc.render.filepath = f"{OUT}/{SP}_{PO}.png"; bpy.ops.render.render(write_still=True); print("OK", sc.render.filepath)
