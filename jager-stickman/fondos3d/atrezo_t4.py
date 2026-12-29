"""Atrezo y personajes 3D (que no son Jager) de los reels T4, como sprites con alfa para el compositor 2D.
Cada render guarda además sus puntos clave en píxeles (apoyo, pivote, extremos…) en t4_sprites/_puntos.json, para
que el compositor gire un brazo de balanza por su eje o ponga algo en una mano sin medir a ojo.
Uso: blender -b --python fondos3d/atrezo_t4.py -- --sprite paquete --pose cerrado [--muestras 24]"""
import bpy, json, math, os, random, sys
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K, cine3d as C  # noqa: E402

SP = K.arg("--sprite", "paquete"); PO = K.arg("--pose", "a")
OUT = f"{K.AQ}/t4_sprites"; os.makedirs(OUT, exist_ok=True)
sc = K.escena(); random.seed(7)
R = math.radians
PUNTOS = {}


def foto(loc, mira, lens=50, res=(800, 800), hdr="brown_photostudio_02_2k.hdr", fuerza=1.0, rot=0.0):
    sc.render.resolution_x, sc.render.resolution_y = res
    dx, dy, dz = (mira[i] - loc[i] for i in range(3))
    yaw = math.degrees(math.atan2(dy, dx)) - 90; pitch = 90 + math.degrees(math.atan2(dz, math.hypot(dx, dy)))
    K.cielo(sc, hdr, fuerza, rot)
    sc.render.film_transparent = True
    return K.camara(sc, loc, (pitch, 0, yaw), lens, mira, 16.0, niebla_fuerza=0.0)


def sombra(z=0.0, size=20):
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, z)); p = bpy.context.object
    p.data.materials.append(K.mat("suelo", (0.5, 0.4, 0.3), 0.9)); p.is_shadow_catcher = True


def texto(t, tam, mat_, loc, rot=(90, 0, 0), grueso=0.004):
    bpy.ops.object.text_add(location=loc, rotation=tuple(R(a) for a in rot)); o = bpy.context.object
    o.data.body = t; o.data.size = tam; o.data.extrude = grueso; o.data.align_x = "CENTER"; o.data.align_y = "CENTER"
    o.data.materials.append(mat_)
    return o


CARTON = lambda: C.pbr("carton", "wood_table_001", escala=3.0, tinte=(0.62, 0.45, 0.28), rough_mult=1.6, bump=0.2)

if SP == "paquete":                    # paquete de 1913: caja de cartón con cordel, etiqueta y agujeros para respirar
    cart = K.mat("carton", (0.48, 0.33, 0.18), 0.85); cordel = K.mat("cordel", (0.72, 0.62, 0.45), 0.9, sheen=0.5)
    W_, D_, H_ = 0.62, 0.42, 0.44
    abierto = PO == "abierto"
    K.caja(sc, "caja", (W_, D_, H_), cart, (0, 0, H_ / 2), bisel=0.006)
    if abierto:                        # solapas abiertas hacia fuera, interior oscuro
        K.caja(sc, "hueco", (W_ - 0.03, D_ - 0.03, 0.02), K.mat("dentro", (0.08, 0.05, 0.03), 0.9), (0, 0, H_ + 0.001))
        for sx in (-1, 1):
            K.caja(sc, f"solx{sx}", (0.005, D_, 0.2), cart, (sx * (W_ / 2 + 0.06), 0, H_ + 0.07), (0, R(sx * 35), 0))
            K.caja(sc, f"soly{sx}", (W_, 0.005, 0.2), cart, (0, sx * (D_ / 2 + 0.06), H_ + 0.07), (R(-sx * 35), 0, 0))
    else:
        K.caja(sc, "cordel_x", (W_ + 0.004, 0.012, H_ + 0.004), cordel, (0, 0, H_ / 2), bisel=0.002)
        K.caja(sc, "cordel_y", (0.012, D_ + 0.004, H_ + 0.004), cordel, (0, 0, H_ / 2), bisel=0.002)
        K.esfera(sc, "nudo", 0.022, cordel, (0, 0, H_ + 0.01), (1.3, 1.3, 0.6))
    K.caja(sc, "etiqueta", (0.2, 0.004, 0.12), K.mat("papel", (0.88, 0.84, 0.72), 0.8), (-0.16, -D_ / 2 - 0.002, 0.25))
    for k in range(3):
        K.caja(sc, f"linea{k}", (0.15 - k * 0.03, 0.002, 0.008), K.mat("tinta", (0.1, 0.1, 0.15), 0.6), (-0.17, -D_ / 2 - 0.005, 0.28 - k * 0.03))
    for k, (x, z) in enumerate(((0.12, 0.33), (0.2, 0.33), (0.16, 0.27), (0.24, 0.27))):   # agujeros para respirar
        K.cilindro(sc, f"agujero{k}", 0.012, 0.01, K.mat("negro", (0.01, 0.01, 0.01), 0.9), (x, -D_ / 2, z), (R(90), 0, 0), v=16)
    for o in bpy.data.objects:
        if o.type in ("MESH", "FONT") and not o.name.startswith("Plane"): o.rotation_euler.z += R(-20)
    sombra()
    foto((0.55, -1.55, 0.85), (0, 0, 0.24), 50, (800, 800))
    PUNTOS["ancla"] = (0, 0, 0); PUNTOS["tapa"] = (0, 0, H_)
elif SP == "sello":                    # sello de correos de 1913 (dentado), de frente
    papel = K.mat("papel_s", (0.92, 0.9, 0.84), 0.7); tinta = K.mat("tinta_s", (0.65, 0.08, 0.1) if PO != "verde" else (0.1, 0.45, 0.2), 0.6)
    K.caja(sc, "papel", (0.30, 0.004, 0.36), papel, (0, 0, 0.18), bisel=0.0)
    for k in range(9):                 # dientes
        for x, z in (((k - 4) * 0.034, 0.0), ((k - 4) * 0.034, 0.36)):
            K.cilindro(sc, f"d{k}{z}", 0.01, 0.01, K.mat("hueco", (0, 0, 0), 1.0), (x, 0, z), (R(90), 0, 0), v=12)
    K.caja(sc, "marco", (0.24, 0.005, 0.30), tinta, (0, -0.001, 0.18))
    K.esfera(sc, "busto", 0.07, papel, (0, -0.004, 0.2), (0.8, 0.1, 1.0))
    texto("2c" if PO != "verde" else "1c", 0.05, papel, (0, -0.005, 0.07))
    foto((0, -1.2, 0.18), (0, 0, 0.18), 50, (400, 460), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0.18)
elif SP == "billete":                  # billete de tren de cartón
    K.caja(sc, "carton", (0.34, 0.006, 0.16), K.mat("carton_b", (0.85, 0.72, 0.42), 0.7), (0, 0, 0.08))
    texto("TICKET", 0.05, K.mat("tinta_b", (0.12, 0.1, 0.1), 0.6), (0, -0.005, 0.1))
    texto("$ 2.80", 0.035, K.mat("tinta_r", (0.6, 0.08, 0.08), 0.6), (0, -0.005, 0.045))
    for o in bpy.data.objects:
        if o.type in ("MESH", "FONT"): o.rotation_euler.y += R(-8)
    foto((0, -1.0, 0.08), (0, 0, 0.08), 50, (500, 300), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0.08)
elif SP == "balanza":                  # balanza de latón: base · brazo · platillo (mismo encuadre: se montan en 2D)
    laton = K.mat("laton", (0.95, 0.68, 0.32), 0.25, metal=1.0); madera = C.pbr("mad_b", "wood_table_001", escala=2.0)
    if PO == "base":
        K.caja(sc, "zocalo", (0.5, 0.25, 0.06), madera, (0, 0, 0.03), bisel=0.01)
        K.cilindro(sc, "columna", 0.022, 0.62, laton, (0, 0, 0.37))
        K.esfera(sc, "pivote", 0.04, laton, (0, 0, 0.7))
    elif PO == "brazo":
        K.caja(sc, "barra", (0.9, 0.025, 0.03), laton, (0, 0, 0.7), bisel=0.008)
        for sx in (-1, 1): K.esfera(sc, f"pomo{sx}", 0.025, laton, (sx * 0.45, 0, 0.7))
        K.cilindro(sc, "aguja", 0.008, 0.18, laton, (0, 0, 0.79))
    else:                              # platillo con varillas, colgando de su gancho (gancho en z=0.7)
        for a in range(3):
            ang = a * 2 * math.pi / 3
            p0 = Vector((0, 0, 0.7)); p1 = Vector((0.14 * math.cos(ang), 0.14 * math.sin(ang) * 0.3, 0.42))
            mid = (p0 + p1) / 2; d = p1 - p0
            K.cilindro(sc, f"var{a}", 0.004, d.length, laton, mid, d.to_track_quat("Z", "Y").to_euler())
        K.cilindro(sc, "plato", 0.16, 0.02, laton, (0, 0, 0.41), v=48)
    foto((0, -2.2, 0.55), (0, 0, 0.45), 50, (900, 900))
    PUNTOS.update(ancla=(0, 0, 0), pivote=(0, 0, 0.7), izq=(-0.45, 0, 0.7), der=(0.45, 0, 0.7), gancho=(0, 0, 0.7), plato=(0, 0, 0.42))
elif SP == "gorra":                    # gorra de cartero (azul, visera negra, chapa)
    azul = K.mat("pano", (0.05, 0.08, 0.2), 0.8, sheen=0.4)
    K.cilindro(sc, "copa", 0.15, 0.09, azul, (0, 0, 0.045), v=48)
    K.cilindro(sc, "plato", 0.17, 0.025, azul, (0, 0, 0.1), v=48)
    K.cilindro(sc, "banda", 0.152, 0.03, K.mat("banda", (0.02, 0.02, 0.03), 0.4), (0, 0, 0.02), v=48)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.12, depth=0.008, location=(0, -0.13, 0.005)); v = bpy.context.object
    v.scale = (1, 0.55, 1); v.data.materials.append(K.mat("visera", (0.01, 0.01, 0.01), 0.15))
    K.caja(sc, "chapa", (0.05, 0.01, 0.035), K.mat("oro_g", (1.0, 0.75, 0.3), 0.2, metal=1.0), (0, -0.152, 0.05))
    for o in bpy.data.objects:
        if o.type == "MESH": o.rotation_euler.x += R(-8)
    foto((0.3, -0.9, 0.3), (0, 0, 0.05), 50, (500, 400), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0.0)
elif SP == "vagon":                    # vagón postal de 1913, de lado (U.S. MAIL), con la puerta abierta y sacas
    verde = K.mat("verde_v", (0.08, 0.2, 0.12), 0.45, sheen=0.2); negro = K.mat("hierro", (0.04, 0.04, 0.045), 0.5, metal=0.6)
    oro = K.mat("oro_v", (1.0, 0.75, 0.3), 0.25, metal=1.0)
    K.caja(sc, "caja", (5.2, 1.0, 1.35), verde, (0, 0, 1.25), bisel=0.03)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=1.0, depth=5.3, location=(0, 0, 1.6), rotation=(0, R(90), 0)); t = bpy.context.object
    t.scale = (0.22, 0.55, 1); t.data.materials.append(K.mat("techo", (0.06, 0.05, 0.05), 0.6))
    K.caja(sc, "puerta", (1.1, 0.04, 1.05), K.mat("hueco_v", (0.03, 0.02, 0.015), 0.9), (0.9, -0.5, 1.22))
    for k in range(3):
        K.esfera(sc, f"saca{k}", 0.24, K.mat("saca", (0.62, 0.55, 0.4), 0.9, sheen=0.4), (0.6 + k * 0.3, -0.42, 0.85 + (k % 2) * 0.2), (1, 0.8, 1.2))
    for k, x in enumerate((-2.2, -1.4, 2.0)):
        K.caja(sc, f"vent{k}", (0.45, 0.04, 0.4), C.cristal(f"cv{k}", (0.5, 0.45, 0.3), 0.1), (x, -0.5, 1.5))
    texto("U.S. MAIL", 0.38, oro, (-1.0, -0.53, 0.95))
    K.caja(sc, "bastidor", (5.0, 0.9, 0.12), negro, (0, 0, 0.52))
    for x in (-1.9, -1.3, 1.3, 1.9):
        for y in (-0.48, 0.48):
            K.cilindro(sc, f"rueda{x}{y}", 0.33, 0.08, negro, (x, y, 0.33), (R(90), 0, 0), v=40)
            K.cilindro(sc, f"buje{x}{y}", 0.08, 0.1, oro, (x, y * 1.04, 0.33), (R(90), 0, 0), v=20)
    sombra()
    foto((0, -9.5, 1.1), (0, 0, 1.0), 50, (1600, 800), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.1)
    PUNTOS.update(ancla=(0, 0, 0), puerta=(0.9, -0.5, 0.75))
elif SP == "nina":                     # niña de 1914 (muñeca estilizada, como la Guardia del reel 1): abrigo, lazo y sellos
    piel = K.mat("piel_n", (0.85, 0.62, 0.5), 0.5); pelo = K.mat("pelo_n", (0.25, 0.14, 0.07), 0.6, sheen=0.5)
    abrigo = K.mat("abrigo", (0.55, 0.12, 0.12), 0.8, sheen=0.4); medias = K.mat("medias", (0.9, 0.9, 0.88), 0.7)
    zap = K.mat("zap", (0.05, 0.03, 0.02), 0.3)
    brazos = PO == "brazos"
    for sx in (-1, 1):
        K.cilindro(sc, f"pierna{sx}", 0.032, 0.32, medias, (sx * 0.06, 0, 0.16))
        K.esfera(sc, f"zap{sx}", 0.045, zap, (sx * 0.06, -0.02, 0.025), (0.9, 1.4, 0.6))
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.2, radius2=0.1, depth=0.42, location=(0, 0, 0.5)); a = bpy.context.object
    a.data.materials.append(abrigo); C.bisel(a, 0.02, 2)
    for k in range(3):                 # botones
        K.esfera(sc, f"boton{k}", 0.014, K.mat("boton", (0.9, 0.85, 0.7), 0.4), (0, -0.14 + k * 0.012, 0.62 - k * 0.09))
    for k, (x, z, c) in enumerate(((-0.07, 0.56, (0.75, 0.1, 0.12)), (0.08, 0.5, (0.1, 0.45, 0.2)), (-0.05, 0.42, (0.75, 0.1, 0.12)))):
        K.caja(sc, f"sello{k}", (0.05, 0.004, 0.06), K.mat(f"sc{k}", c, 0.6), (x, -0.165 + abs(x) * 0.2, z), (R(-10), 0, R(-15 + k * 12)))
    K.caja(sc, "etiq", (0.07, 0.004, 0.045), K.mat("etq", (0.92, 0.88, 0.76), 0.7), (0.07, -0.16, 0.62), (R(-10), 0, R(10)))
    for sx in (-1, 1):                 # brazos: abajo o arriba («¡sorpresa!»)
        if brazos:
            K.cilindro(sc, f"brazo{sx}", 0.03, 0.3, abrigo, (sx * 0.2, 0, 0.82), (0, R(sx * 25), 0))
            K.esfera(sc, f"mano{sx}", 0.035, piel, (sx * 0.26, 0, 0.97))
        else:
            K.cilindro(sc, f"brazo{sx}", 0.03, 0.3, abrigo, (sx * 0.17, 0, 0.55), (0, R(sx * -12), 0))
            K.esfera(sc, f"mano{sx}", 0.035, piel, (sx * 0.2, 0, 0.4))
    K.cilindro(sc, "cuello", 0.04, 0.06, piel, (0, 0, 0.73))
    K.esfera(sc, "cabeza", 0.13, piel, (0, 0, 0.86), (1, 0.95, 1.05))
    K.esfera(sc, "pelo", 0.138, pelo, (0, 0.02, 0.89), (1.02, 1.0, 1.0))
    K.esfera(sc, "flequillo", 0.1, pelo, (0, -0.06, 0.95), (1.2, 0.6, 0.45))
    for sx in (-1, 1):
        K.esfera(sc, f"coleta{sx}", 0.05, pelo, (sx * 0.15, 0.02, 0.8), (0.8, 0.8, 1.5))
        K.esfera(sc, f"lazo{sx}", 0.035, K.mat("lazo", (0.95, 0.95, 0.95), 0.5, sheen=0.6), (sx * 0.14, 0, 0.9), (1.4, 0.5, 0.8))
        K.esfera(sc, f"ojo{sx}", 0.016, K.mat("ojo", (0.02, 0.02, 0.02), 0.1), (sx * 0.045, -0.12, 0.87))
        K.esfera(sc, f"mejilla{sx}", 0.025, K.mat("mej", (0.95, 0.5, 0.45), 0.6), (sx * 0.075, -0.11, 0.82), (1, 0.4, 0.7))
    K.esfera(sc, "boca", 0.022, K.mat("boca", (0.5, 0.1, 0.1), 0.5), (0, -0.125, 0.8), (1.2, 0.4, 0.7 if brazos else 0.3))
    sombra()
    foto((0.25, -2.6, 0.62), (0, 0, 0.55), 50, (700, 1000), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.2, rot=140)
    PUNTOS.update(ancla=(0, 0, 0), cabeza=(0, 0, 1.0))
elif SP == "tampon":                   # sello de caucho de oficina (mango de madera)
    mad = C.pbr("mad_t", "wood_table_001", escala=2.0, tinte=(0.6, 0.35, 0.18))
    K.caja(sc, "base", (0.16, 0.1, 0.04), mad, (0, 0, 0.03), bisel=0.008)
    K.caja(sc, "goma", (0.15, 0.09, 0.012), K.mat("goma", (0.5, 0.05, 0.05), 0.8), (0, 0, 0.006))
    K.cilindro(sc, "cuello", 0.02, 0.08, mad, (0, 0, 0.09))
    K.esfera(sc, "pomo", 0.045, mad, (0, 0, 0.16), (1, 1, 0.9))
    foto((0.2, -0.8, 0.12), (0, 0, 0.08), 50, (400, 400), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0.0)

elif SP in ("bola", "masa", "bote", "figura"):   # plastilina: bola de color · masa gris · bote de cartón · figuritas
    def arcilla(n, col):
        m = K.mat(n, col, 0.55)
        nt = m.node_tree; b_ = nt.nodes["Principled BSDF"]
        try: b_.inputs["Subsurface Weight"].default_value = 0.15
        except Exception: pass
        nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 18.0
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25
        nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b_.inputs["Normal"])
        return m
    COL = {"rojo": (0.75, 0.06, 0.05), "azul": (0.05, 0.2, 0.75), "amarillo": (0.95, 0.7, 0.05), "verde": (0.1, 0.55, 0.12),
           "gris": (0.62, 0.6, 0.55), "rosa": (0.95, 0.4, 0.55)}
    if SP == "bola":
        K.esfera(sc, "bola", 0.1, arcilla("arc", COL[PO]), (0, 0, 0.09), (1.05, 1.0, 0.9))
        sombra(); foto((0, -0.8, 0.28), (0, 0, 0.08), 50, (400, 400), fuerza=1.1)
    elif SP == "masa":                  # pegote de masa limpiapapel (gris claro), algo aplastado y con huellas
        K.esfera(sc, "masa", 0.12, arcilla("arc", COL["gris"]), (0, 0, 0.08), (1.25, 1.0, 0.7))
        for k in range(3):
            K.esfera(sc, f"huella{k}", 0.03, arcilla(f"h{k}", (0.5, 0.48, 0.44)), (-0.05 + k * 0.05, -0.1, 0.1), (1, 0.4, 1.3))
        sombra(); foto((0, -0.8, 0.3), (0, 0, 0.07), 50, (400, 400), fuerza=1.1)
    elif SP == "bote":                  # bote de cartón años 30, etiqueta sin marca
        cart = K.mat("carton_b", (0.85, 0.82, 0.72) if PO == "gris" else (0.95, 0.75, 0.1), 0.6)
        K.cilindro(sc, "bote", 0.12, 0.26, cart, (0, 0, 0.13), v=48)
        K.cilindro(sc, "tapa", 0.125, 0.04, K.mat("tapa_b", (0.75, 0.1, 0.1) if PO != "gris" else (0.35, 0.35, 0.38), 0.4), (0, 0, 0.27), v=48)
        K.cilindro(sc, "etq", 0.1205, 0.12, K.mat("etq_b", (0.2, 0.3, 0.6) if PO != "gris" else (0.55, 0.52, 0.45), 0.5), (0, 0, 0.13), v=48)
        sombra(); foto((0.15, -1.1, 0.4), (0, 0, 0.14), 50, (400, 460), fuerza=1.1)
    else:                               # figurita de plastilina: muñeco (pose «muneco») o caracol (pose «caracol»)
        if PO == "muneco":
            K.esfera(sc, "cuerpo", 0.1, arcilla("c1", COL["azul"]), (0, 0, 0.1))
            K.esfera(sc, "cabeza", 0.07, arcilla("c2", COL["amarillo"]), (0, 0, 0.25))
            for sx in (-1, 1):
                K.esfera(sc, f"ojo{sx}", 0.012, arcilla("c3", (0.02, 0.02, 0.02)), (sx * 0.025, -0.063, 0.27))
                K.esfera(sc, f"brazo{sx}", 0.03, arcilla("c4", COL["rojo"]), (sx * 0.11, 0, 0.13), (1.6, 0.8, 0.8))
            K.esfera(sc, "nariz", 0.015, arcilla("c5", COL["rojo"]), (0, -0.07, 0.25))
            K.cilindro(sc, "sombrero", 0.05, 0.05, arcilla("c6", COL["verde"]), (0, 0, 0.33))
        else:
            K.esfera(sc, "pie", 0.06, arcilla("c1", COL["verde"]), (0, 0, 0.04), (2.6, 0.8, 0.6))
            K.esfera(sc, "concha", 0.085, arcilla("c2", COL["rosa"]), (0.03, 0, 0.12), (1, 0.7, 1))
            K.esfera(sc, "cab", 0.04, arcilla("c3", COL["verde"]), (-0.13, 0, 0.09))
            for sx in (-1, 1): K.esfera(sc, f"ant{sx}", 0.012, arcilla("c4", COL["amarillo"]), (-0.15, sx * 0.02, 0.16))
        sombra(); foto((0.1, -1.0, 0.35), (0, 0, 0.14), 50, (420, 420), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "radiador":                 # radiador de hierro fundido (calefacción «moderna»)
    hierro = K.mat("rad", (0.75, 0.72, 0.66), 0.4, metal=0.5)
    for k in range(12):
        K.caja(sc, f"elem{k}", (0.06, 0.18, 0.7), hierro, (-0.36 + k * 0.066, 0, 0.45), bisel=0.025)
    for z in (0.14, 0.78): K.cilindro(sc, f"tubo{z}", 0.03, 0.82, hierro, (0, 0, z), (0, R(90), 0))
    for sx in (-1, 1): K.cilindro(sc, f"pata{sx}", 0.03, 0.1, hierro, (sx * 0.33, 0, 0.05))
    sombra(); foto((0.6, -2.2, 0.8), (0, 0, 0.45), 50, (600, 600), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP in ("carbon", "pala"):         # carbón y pala de carbonera
    negro = K.mat("carbon", (0.02, 0.02, 0.022), 0.35, metal=0.1)
    if SP == "carbon":
        for k in range(7):
            K.roca(sc, f"c{k}", random.uniform(0.04, 0.07), negro, (random.uniform(-0.1, 0.1), random.uniform(-0.05, 0.05), 0.03 + (k > 4) * 0.05), k + 3)
        foto((0, -0.9, 0.3), (0, 0, 0.05), 50, (400, 400), fuerza=1.2)
        PUNTOS["ancla"] = (0, 0, 0)
    else:                              # pala vertical: el mango arriba (se sujeta por «mano»)
        K.cilindro(sc, "mango", 0.018, 0.6, C.pbr("mad_p", "wood_table_001", escala=2.0), (0, 0, 0.55))
        K.caja(sc, "hoja", (0.22, 0.03, 0.26), K.mat("hierro_p", (0.15, 0.14, 0.14), 0.4, metal=0.8), (0, -0.04, 0.13), (R(-20), 0, 0), bisel=0.01)
        for k in range(4): K.roca(sc, f"cc{k}", 0.035, negro, (random.uniform(-0.06, 0.06), -0.09, 0.15 + random.uniform(-0.04, 0.04)), k + 9)
        foto((0.2, -1.6, 0.45), (0, 0, 0.45), 50, (400, 700), fuerza=1.2)
        PUNTOS["ancla"] = (0, 0, 0.75); PUNTOS["mano"] = (0, 0, 0.75)
elif SP == "nino":                     # niño (muñeco como la niña): jersey azul, pantalón corto
    piel = K.mat("piel_n", (0.85, 0.62, 0.5), 0.5); pelo = K.mat("pelo_o", (0.12, 0.07, 0.03), 0.6, sheen=0.5)
    jersey = K.mat("jersey", (0.1, 0.25, 0.6), 0.85, sheen=0.5); pant = K.mat("pant", (0.25, 0.2, 0.15), 0.8)
    brazos = PO == "brazos"
    for sx in (-1, 1):
        K.cilindro(sc, f"pierna{sx}", 0.032, 0.3, piel, (sx * 0.06, 0, 0.15))
        K.esfera(sc, f"zap{sx}", 0.045, K.mat("zap_o", (0.08, 0.05, 0.03), 0.3), (sx * 0.06, -0.02, 0.025), (0.9, 1.4, 0.6))
    K.cilindro(sc, "pantalon", 0.12, 0.12, pant, (0, 0, 0.34))
    K.cilindro(sc, "tronco", 0.13, 0.3, jersey, (0, 0, 0.53)); C.bisel(bpy.context.object if False else sc.objects["tronco"], 0.03, 2)
    for sx in (-1, 1):
        if brazos:
            K.cilindro(sc, f"brazo{sx}", 0.03, 0.3, jersey, (sx * 0.19, 0, 0.8), (0, R(sx * 25), 0)); K.esfera(sc, f"mano{sx}", 0.035, piel, (sx * 0.25, 0, 0.95))
        else:
            K.cilindro(sc, f"brazo{sx}", 0.03, 0.3, jersey, (sx * 0.16, 0, 0.52), (0, R(sx * -10), 0)); K.esfera(sc, f"mano{sx}", 0.035, piel, (sx * 0.18, 0, 0.37))
    K.esfera(sc, "cabeza", 0.13, piel, (0, 0, 0.82), (1, 0.95, 1.05))
    K.esfera(sc, "pelo", 0.135, pelo, (0, 0.03, 0.87), (1.02, 1.0, 0.75))
    for sx in (-1, 1):
        K.esfera(sc, f"ojo{sx}", 0.016, K.mat("ojo", (0.02, 0.02, 0.02), 0.1), (sx * 0.045, -0.12, 0.83))
        K.esfera(sc, f"mej{sx}", 0.025, K.mat("mej", (0.95, 0.5, 0.45), 0.6), (sx * 0.075, -0.11, 0.78), (1, 0.4, 0.7))
    K.esfera(sc, "boca", 0.022, K.mat("boca", (0.5, 0.1, 0.1), 0.5), (0, -0.125, 0.76), (1.2, 0.4, 0.7 if brazos else 0.3))
    sombra()
    foto((0.25, -2.6, 0.6), (0, 0, 0.52), 50, (700, 1000), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.2, rot=140)
    PUNTOS.update(ancla=(0, 0, 0), cabeza=(0, 0, 0.97))

elif SP == "cuervo":                   # cuervo: pie · grazna (pico abierto) · vuela1 (alas arriba) · vuela2 (alas abajo)
    pluma = K.mat("pluma_c", (0.012, 0.013, 0.022), 0.28, metal=0.35, sheen=0.5)
    pico_m = K.mat("pico_c", (0.04, 0.04, 0.045), 0.3)
    vuela = PO.startswith("vuela")
    K.esfera(sc, "cuerpo", 0.16, pluma, (0, 0, 0.3 if not vuela else 0.45), (0.9, 0.62, 0.66))
    cz = 0.3 if not vuela else 0.45
    K.esfera(sc, "pecho", 0.11, pluma, (-0.08, 0, cz + 0.02), (1, 0.8, 0.9))
    for k in range(6):                 # plumas erizadas del cuello (gorguera) y lomo
        K.esfera(sc, f"gorguera{k}", 0.05, pluma, (-0.16 + 0.015 * k, (k % 3 - 1) * 0.03, cz + 0.03 - 0.012 * k), (1.3, 0.8, 0.5))
    K.esfera(sc, "cabeza", 0.088, pluma, (-0.2, 0, cz + 0.12 - (0.08 if vuela else 0)))
    hz = cz + 0.12 - (0.08 if vuela else 0)
    for k, ang in enumerate((0, -25 if PO == "grazna" else 0)):
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.04, radius2=0.003, depth=0.16, location=(-0.3, 0, hz - 0.01 - k * 0.012))
        pc = bpy.context.object; pc.rotation_euler = (0, R(-90 - ang * (1 if k else 0) + (8 if k else 0)), 0); pc.scale = (1, 0.8, 1 if k == 0 else 0.6)
        pc.data.materials.append(pico_m)
    for sy in (-1, 1):
        K.esfera(sc, f"ojo{sy}", 0.012, K.mat("ojo_c", (0.05, 0.03, 0.02), 0.05), (-0.25, sy * 0.05, hz + 0.02))
        K.esfera(sc, f"brillo{sy}", 0.004, K.mat("brillo_c", (1, 1, 1), 0.1), (-0.258, sy * 0.058, hz + 0.026))
    for k in range(5):                 # cola en abanico: 5 plumas
        K.esfera(sc, f"cola{k}", 0.13, pluma, (0.24, (k - 2) * 0.025, cz - 0.03 - (0 if vuela else 0.03)), (1.0, 0.22, 0.12))
        sc.objects[f"cola{k}"].rotation_euler = (0, R(12 if not vuela else 0), R((k - 2) * 8))
    for sy in (-1, 1):
        if vuela:
            up = 75 if PO == "vuela1" else -45
            for k in range(4):         # ala de plumas primarias abiertas
                o = K.esfera(sc, f"ala{sy}{k}", 0.2, pluma, (0, 0, 0), (0.55 - k * 0.07, 1.0, 0.05))
                ob = sc.objects[f"ala{sy}{k}"]
                ob.location = (0.02 + k * 0.05, sy * (0.18 + 0.04 * k), cz + 0.02)
                ob.rotation_euler = (R(sy * -up), 0, R(sy * (k * 9)))
        else:
            K.esfera(sc, f"ala{sy}", 0.17, pluma, (0.04, sy * 0.085, cz + 0.02), (1.15, 0.25, 0.55))
            K.cilindro(sc, f"pata{sy}", 0.013, 0.14, pico_m, (0, sy * 0.04, 0.08))
            K.caja(sc, f"dedos{sy}", (0.07, 0.015, 0.008), pico_m, (-0.02, sy * 0.04, 0.005), bisel=0.0)
    for o in bpy.data.objects:
        if o.type == "MESH": o.rotation_euler.z += R(-38 if not vuela else -30)
    if not vuela: sombra()
    foto((0.25, -1.6, 0.4) if not vuela else (0.1, -1.4, 1.1), (0, 0, 0.3 if not vuela else 0.45), 50, (600, 600), hdr="cloudy_vondelpark_4k.hdr", fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0) if not vuela else (0, 0, 0.45)
elif SP == "mascara":                  # máscara de goma de cavernícola (cejas, pelo greñudo, dientes)
    goma = K.mat("goma_m", (0.72, 0.5, 0.36), 0.55); pelo = K.mat("pelo_m", (0.18, 0.1, 0.05), 0.8, sheen=0.7)
    K.esfera(sc, "cara", 0.13, goma, (0, 0, 0.15), (0.95, 0.75, 1.15))
    K.esfera(sc, "frente", 0.1, goma, (0, -0.05, 0.22), (1.25, 0.6, 0.35))
    K.esfera(sc, "nariz", 0.04, goma, (0, -0.11, 0.14), (1.2, 1, 0.8))
    for sx in (-1, 1):
        K.esfera(sc, f"ojo{sx}", 0.022, K.mat("hueco_m", (0.02, 0.01, 0.01), 0.9), (sx * 0.045, -0.095, 0.185))
        K.esfera(sc, f"ceja{sx}", 0.035, pelo, (sx * 0.05, -0.1, 0.225), (1.4, 0.5, 0.45))
    K.caja(sc, "boca", (0.09, 0.02, 0.025), K.mat("boca_m", (0.25, 0.05, 0.05), 0.6), (0, -0.095, 0.08))
    for k in range(3): K.caja(sc, f"diente{k}", (0.018, 0.015, 0.02), K.mat("diente", (0.9, 0.85, 0.7), 0.4), (-0.02 + k * 0.02, -0.1, 0.09))
    for k in range(40):
        a_ = random.uniform(-2.6, 2.6); r_ = random.uniform(0.11, 0.15)
        K.esfera(sc, f"greña{k}", random.uniform(0.035, 0.055), pelo, (math.sin(a_) * r_, math.cos(a_) * r_ * 0.6 + 0.04, 0.24 + random.uniform(-0.12, 0.08) + abs(math.sin(a_)) * -0.05))
    foto((0, -1.1, 0.16), (0, 0, 0.15), 50, (420, 460), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0.15)

elif SP == "rata":                     # rata de laboratorio blanca: pie · salta · panza (boca arriba) · miedo (encogida)
    pelo = K.mat("pelo_r", (0.85, 0.83, 0.8), 0.75, sheen=1.0); rosa = K.mat("rosa_r", (0.95, 0.55, 0.55), 0.45)
    ojo = K.mat("ojo_r", (0.35, 0.02, 0.04), 0.05)
    bpy.ops.object.empty_add(location=(0, 0, 0)); raiz = bpy.context.object
    def pieza(o):
        o.parent = raiz; return o
    miedo = PO == "miedo"; salta = PO == "salta"
    lz = 0.07 if not miedo else 0.06
    pieza(K.esfera(sc, "cuerpo", 0.08, pelo, (0.02, 0, lz), (1.55 if not miedo else 1.15, 0.85, 0.75 if not miedo else 0.95)))
    pieza(K.esfera(sc, "anca", 0.07, pelo, (0.08, 0, lz - 0.005), (1.1, 1.0, 0.85)))
    hx = -0.11 if not miedo else -0.075
    pieza(K.esfera(sc, "cabeza", 0.05, pelo, (hx, 0, lz + 0.02), (1.25, 0.85, 0.85)))
    pieza(K.esfera(sc, "hocico", 0.025, pelo, (hx - 0.05, 0, lz + 0.012), (1.3, 0.8, 0.75)))
    pieza(K.esfera(sc, "nariz", 0.009, rosa, (hx - 0.08, 0, lz + 0.015)))
    for sy in (-1, 1):
        o = pieza(K.esfera(sc, f"oreja{sy}", 0.028, rosa, (hx + 0.02, sy * 0.032, lz + 0.065 - (0.02 if miedo else 0)), (0.5, 1.0, 1.0)))
        o.rotation_euler = (R(sy * 20), R(-20 if not miedo else 40), 0)
        pieza(K.esfera(sc, f"ojo{sy}", 0.009, ojo, (hx - 0.03, sy * 0.03, lz + 0.035)))
        pieza(K.esfera(sc, f"brillo{sy}", 0.003, K.mat("brillo_r", (1, 1, 1), 0.1), (hx - 0.037, sy * 0.034, lz + 0.04)))
        for k in range(3):             # bigotes
            b_ = pieza(K.cilindro(sc, f"bigote{sy}{k}", 0.0008, 0.07, K.mat("bigote", (0.95, 0.95, 0.95), 0.4), (hx - 0.07, sy * 0.035, lz + 0.01 + k * 0.006), v=6))
            b_.rotation_euler = (0, R(90 + (k - 1) * 10), R(sy * 70))
        for fx, nm in ((-0.07, "mano"), (0.09, "pata")):
            pieza(K.esfera(sc, f"{nm}{sy}", 0.016, rosa, (fx, sy * 0.045, 0.012 if not salta else 0.0), (1.4, 0.8, 0.6)))
    if PO == "panza":                  # boca arriba, patitas al aire (cosquillas)
        for sy in (-1, 1):
            for fx in (-0.07, 0.09):
                pieza(K.esfera(sc, f"patarriba{sy}{fx}", 0.017, rosa, (fx, sy * 0.04, lz + 0.09), (0.8, 0.8, 1.3)))
        pieza(K.esfera(sc, "barriga", 0.07, K.mat("barriga", (0.97, 0.9, 0.88), 0.8, sheen=1.0), (0.02, 0, lz + 0.04), (1.4, 0.8, 0.45)))
    # cola: cadena de cilindros que se curva
    px, pz, ang = 0.15, lz - 0.02, 0.0
    for k in range(14):
        ang += R(8 if not miedo else 16)
        nx, nz = px + math.cos(ang) * 0.022, pz - math.sin(ang - R(40)) * 0.012
        c = pieza(K.cilindro(sc, f"cola{k}", 0.008 - k * 0.0004, 0.026, rosa, ((px + nx) / 2, math.sin(k * 0.5) * 0.01 * (k / 14), max(0.006, (pz + nz) / 2)), v=10))
        c.rotation_euler = (0, R(90) - math.atan2(nz - pz, nx - px), 0)
        px, pz = nx, nz
    if PO == "panza":
        raiz.rotation_euler = (R(180), 0, 0); raiz.location.z = 0.14
    if salta:
        raiz.location.z = 0.06; raiz.rotation_euler = (0, R(-14), 0)
    raiz.rotation_euler.z += R(-25)
    sombra()
    foto((0.05, -0.75, 0.22), (0, 0, 0.07), 50, (500, 400), fuerza=1.15)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "microfono":                # micrófono de ultrasonidos en pie de laboratorio
    metal = K.mat("metal_m", (0.75, 0.76, 0.78), 0.2, metal=1.0); negro = K.mat("negro_m", (0.03, 0.03, 0.035), 0.4)
    K.cilindro(sc, "base", 0.08, 0.02, negro, (0, 0, 0.01)); K.cilindro(sc, "barra", 0.008, 0.5, metal, (0, 0, 0.26))
    K.cilindro(sc, "brazo", 0.006, 0.22, metal, (-0.09, 0, 0.5), (0, R(90), 0))
    K.cilindro(sc, "capsula", 0.022, 0.12, negro, (-0.22, 0, 0.47), (0, R(-30), 0))
    K.esfera(sc, "rejilla", 0.024, K.mat("rejilla", (0.5, 0.5, 0.52), 0.35, metal=0.8), (-0.255, 0, 0.415))
    K.esfera(sc, "led", 0.006, K.mat("led", (0.1, 1.0, 0.3), 0.2), (-0.2, -0.02, 0.5))
    sombra(); foto((0.1, -1.4, 0.35), (-0.1, 0, 0.27), 50, (400, 600), fuerza=1.1)
    PUNTOS.update(ancla=(0, 0, 0), punta=(-0.26, 0, 0.41))
elif SP == "dedo":                     # dedo índice de goma (guante de laboratorio azul) para hacer cosquillas
    guante = K.mat("guante", (0.25, 0.45, 0.85), 0.35, sheen=0.3)
    K.cilindro(sc, "dedo", 0.025, 0.22, guante, (0, 0, 0.11)); K.esfera(sc, "yema", 0.025, guante, (0, 0, 0.22))
    K.cilindro(sc, "puno", 0.06, 0.1, guante, (0.02, 0, -0.03), (0, R(20), 0))
    foto((0, -1.0, 0.1), (0, 0, 0.1), 50, (300, 500), fuerza=1.1)
    PUNTOS.update(ancla=(0.02, 0, -0.03), yema=(0, 0, 0.245))

elif SP == "nube":                     # nubarrón de tormenta: racimo de esferas grises con bump
    gris = K.mat("nube", (0.18, 0.19, 0.22), 0.95, sheen=0.6)
    nt = gris.node_tree; b_ = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 4.0
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b_.inputs["Normal"])
    random.seed(11 if PO == "a" else 23)
    for k in range(26):
        x = random.uniform(-1.0, 1.0); z = random.uniform(0, 0.35) * (1 - abs(x)) + (0.15 if abs(x) < 0.5 else 0)
        K.esfera(sc, f"bola{k}", random.uniform(0.25, 0.42) * (1.2 - abs(x) * 0.5), gris, (x, random.uniform(-0.2, 0.2), z), (1.2, 1, 0.8))
    bpy.ops.object.light_add(type="POINT", location=(0.1, -0.2, -0.2)); l_ = bpy.context.object; l_.data.energy = 80 if PO == "b" else 0
    l_.data.color = (0.7, 0.8, 1.0)
    foto((0, -6.0, -0.3), (0, 0, 0.1), 50, (800, 420), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=0.6)
    PUNTOS["ancla"] = (0, 0, -0.25)
elif SP == "rayo":                     # rayo: tubo emisivo en zigzag con ramas (a, b: dos formas)
    em = bpy.data.materials.new("rayo"); nt = em.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (0.75, 0.85, 1.0, 1); e.inputs[1].default_value = 30.0
    nt.links.new(e.outputs[0], nt.nodes["Material Output"].inputs[0])
    random.seed(5 if PO == "a" else 9)
    def rama(x, z, n, paso, grosor):
        for k in range(n):
            nx = x + random.uniform(-0.25, 0.25); nz = z - paso
            m = ((x + nx) / 2, 0, (z + nz) / 2); L = math.hypot(nx - x, nz - z)
            c = K.cilindro(sc, f"r{x:.2f}{z:.2f}{k}", grosor, L, em, m, v=8)
            c.rotation_euler = (0, math.atan2(nx - x, nz - z) + math.pi, 0)
            if random.random() < 0.18 and grosor > 0.012:
                rama(nx, nz, max(2, n // 3), paso * 0.8, grosor * 0.5)
            x, z = nx, nz
    rama(0, 4.0, 18, 0.22, 0.03)
    sc.render.film_transparent = True
    foto((0, -9, 2.0), (0, 0, 2.0), 50, (500, 1200), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=0.0)
    sc.view_settings.look = "AgX - High Contrast" if hasattr(sc.view_settings, "look") else sc.view_settings.look
    PUNTOS.update(ancla=(0, 0, 0.0), cima=(0, 0, 4.0))
elif SP == "llama":                    # llama de fuego (pelo ardiendo): lenguas retorcidas con degradado emisivo, a/b para parpadeo
    random.seed(3 if PO == "a" else 4)
    em = bpy.data.materials.new("fuego"); nt = em.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    cr.elements[0].position = 0.0; cr.elements[0].color = (1.0, 0.95, 0.6, 1)
    cr.elements[1].position = 1.0; cr.elements[1].color = (0.9, 0.08, 0.0, 1)
    mid = cr.elements.new(0.45); mid.color = (1.0, 0.5, 0.05, 1)
    nt.links.new(sep.outputs["Z"], ramp.inputs[0])
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs[1].default_value = 1.1; nt.links.new(ramp.outputs[0], e.inputs[0])
    nt.links.new(e.outputs[0], nt.nodes["Material Output"].inputs[0])
    for j_ in range(5):
        h = random.uniform(0.25, 0.45) * (1.2 if j_ == 2 else 1)
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=random.uniform(0.05, 0.08), radius2=0.0, depth=h,
                                        location=((j_ - 2) * 0.045, random.uniform(-0.02, 0.02), h / 2))
        o = bpy.context.object; o.data.materials.append(em)
        bpy.ops.object.modifier_add(type="SUBSURF"); o.modifiers[-1].levels = 2
        tw = o.modifiers.new("tw", "SIMPLE_DEFORM"); tw.deform_method = "TWIST"; tw.angle = random.uniform(-1.5, 1.5)
        bd = o.modifiers.new("bd", "SIMPLE_DEFORM"); bd.deform_method = "BEND"; bd.angle = random.uniform(-0.6, 0.6); bd.deform_axis = "Y"
        for p_ in o.data.polygons: p_.use_smooth = True
    foto((0, -2.2, 0.22), (0, 0, 0.22), 50, (300, 400), fuerza=0.0)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "zapato":                   # bota de guardabosques con agujero chamuscado en la suela
    cuero = C.pbr("cuero", "wood_table_001", escala=4.0, tinte=(0.35, 0.2, 0.1), rough_mult=0.8) if False else K.mat("cuero", (0.28, 0.15, 0.07), 0.45)
    K.esfera(sc, "puntera", 0.06, cuero, (-0.07, 0, 0.05), (1.6, 1.0, 0.75))
    K.cilindro(sc, "cana", 0.055, 0.16, cuero, (0.05, 0, 0.11))
    K.caja(sc, "suela", (0.3, 0.11, 0.025), K.mat("suela", (0.05, 0.04, 0.03), 0.8), (-0.02, 0, 0.0125))
    K.cilindro(sc, "agujero", 0.025, 0.2, K.mat("quemado", (0.0, 0.0, 0.0), 1.0), (-0.07, 0, 0.05), (0, R(-60), 0))
    K.esfera(sc, "brasa", 0.03, K.mat("brasa", (1.0, 0.3, 0.05), 0.5), (-0.13, -0.02, 0.09), (1, 0.3, 1))
    for k in range(5): K.cilindro(sc, f"cordon{k}", 0.004, 0.11, K.mat("cordon", (0.8, 0.7, 0.5), 0.8), (0.0 + k * 0.02, -0.0, 0.1 + k * 0.025), (R(90), 0, 0))
    sombra(); foto((0.1, -0.9, 0.3), (0, 0, 0.08), 50, (400, 320), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "sombrero":                 # sombrero de guardabosques (ala ancha, copa con pellizcos)
    fieltro = K.mat("fieltro", (0.2, 0.13, 0.06), 0.85, sheen=0.4)
    K.cilindro(sc, "ala", 0.3, 0.012, fieltro, (0, 0, 0.0), v=64)
    K.cilindro(sc, "copa", 0.15, 0.16, fieltro, (0, 0, 0.08), v=48)
    for k in range(4):
        a_ = k * math.pi / 2 + math.pi / 4
        K.esfera(sc, f"pellizco{k}", 0.05, K.mat("sombra_s", (0.3, 0.22, 0.12), 0.9), (math.cos(a_) * 0.09, math.sin(a_) * 0.09, 0.17), (1, 1, 0.5))
    K.cilindro(sc, "cinta", 0.152, 0.025, K.mat("cinta", (0.15, 0.1, 0.05), 0.6), (0, 0, 0.02), v=48)
    foto((0, -1.3, 0.35), (0, 0, 0.07), 50, (500, 300), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "copa":                     # copa de trofeo dorada sobre peana de madera
    oro = K.mat("oro", (1.0, 0.72, 0.25), 0.18, metal=1.0)
    K.caja(sc, "peana", (0.16, 0.16, 0.06), C.pbr("peana", "wood_table_001", escala=2.0, tinte=(0.4, 0.25, 0.15)), (0, 0, 0.03))
    K.cilindro(sc, "pie", 0.02, 0.1, oro, (0, 0, 0.11)); K.cilindro(sc, "base_c", 0.05, 0.015, oro, (0, 0, 0.065))
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.04, radius2=0.11, depth=0.15, location=(0, 0, 0.235)); c = bpy.context.object
    c.data.materials.append(oro); [setattr(p_, "use_smooth", True) for p_ in c.data.polygons]
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.045, minor_radius=0.009, location=(sx * 0.11, 0, 0.24), rotation=(R(90), 0, 0))
        bpy.context.object.data.materials.append(oro)
    sombra(); foto((0.2, -1.1, 0.3), (0, 0, 0.16), 50, (400, 500), fuerza=1.2)
    PUNTOS.update(ancla=(0, 0, 0), mano=(0, 0, 0.1))

elif SP == "tomate":                   # tomate maduro con pedúnculo y sépalos
    piel = K.mat("tomate", (0.75, 0.05, 0.02), 0.25)
    K.esfera(sc, "fruto", 0.1, piel, (0, 0, 0.085), (1.08, 1.08, 0.85))
    for k in range(6):
        a_ = k * math.pi / 3
        o = K.esfera(sc, f"sepalo{k}", 0.03, K.mat("sepalo", (0.12, 0.35, 0.06), 0.6), (math.cos(a_) * 0.025, math.sin(a_) * 0.025, 0.17), (1.6, 0.4, 0.2))
        o.rotation_euler = (0, 0, a_)
    K.cilindro(sc, "rabito", 0.006, 0.03, K.mat("rabito", (0.15, 0.3, 0.06), 0.6), (0, 0, 0.185))
    sombra(); foto((0.1, -0.8, 0.3), (0, 0, 0.09), 50, (400, 400), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "frasco":                   # frasco de botica de 1830 (ámbar: el bueno · gris: imitación), corcho y etiqueta en blanco
    ambar = PO == "ambar"
    vid = K.mat("vid_f", (0.55, 0.28, 0.05) if ambar else (0.4, 0.42, 0.42), 0.08)
    vid.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.5
    K.cilindro(sc, "cuerpo", 0.07, 0.17, vid, (0, 0, 0.085), v=48)
    K.esfera(sc, "hombro", 0.07, vid, (0, 0, 0.17), (1, 1, 0.45))
    K.cilindro(sc, "cuello", 0.03, 0.05, vid, (0, 0, 0.21), v=32)
    K.cilindro(sc, "corcho", 0.028, 0.035, K.mat("corcho", (0.6, 0.45, 0.28), 0.9), (0, 0, 0.245), v=32)
    K.cilindro(sc, "etiq", 0.0705, 0.07, K.mat("etiq_f", (0.9, 0.85, 0.7) if ambar else (0.7, 0.7, 0.68), 0.8), (0, 0, 0.09), v=48)
    K.cilindro(sc, "dentro", 0.055, 0.12, K.mat("pildoras", (0.55, 0.06, 0.04) if ambar else (0.3, 0.3, 0.3), 0.5), (0, 0, 0.07), v=32)
    sombra(); foto((0.1, -0.9, 0.25), (0, 0, 0.13), 50, (400, 520), fuerza=1.1)
    PUNTOS.update(ancla=(0, 0, 0), boca=(0, 0, 0.26))
elif SP == "pastilla":                 # píldora roja de tomate
    K.esfera(sc, "pildora", 0.02, K.mat("pild", (0.6, 0.06, 0.04), 0.35), (0, 0, 0.012), (1, 1, 0.6))
    sombra(); foto((0, -0.25, 0.1), (0, 0, 0.01), 50, (200, 160), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "patatas":                  # cucurucho de patatas fritas
    papel = K.mat("cucurucho", (0.9, 0.88, 0.82), 0.7)
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.02, radius2=0.08, depth=0.2, location=(0, 0, 0.1)); c = bpy.context.object; c.data.materials.append(papel)
    for k in range(4): K.cilindro(sc, f"raya{k}", 0.0805 - 0.012 * (3 - k) * 0.0, 0.008, K.mat("raya_c", (0.75, 0.08, 0.06), 0.6), (0, 0, 0.13 + k * 0.02), v=32)
    frita = K.mat("frita", (0.95, 0.7, 0.25), 0.55)
    random.seed(4)
    for k in range(18):
        a_ = random.uniform(0, 6.28); r_ = random.uniform(0, 0.05)
        K.caja(sc, f"frita{k}", (0.012, 0.012, random.uniform(0.1, 0.16)), frita, (math.cos(a_) * r_, math.sin(a_) * r_, 0.22), (R(random.uniform(-15, 15)), R(random.uniform(-15, 15)), 0), bisel=0.003)
    sombra(); foto((0.1, -0.9, 0.3), (0, 0, 0.15), 50, (400, 520), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "botella":                  # botella de kétchup de cristal (sin marca)
    vid = K.mat("vid_k", (0.6, 0.03, 0.02), 0.08); vid.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.3
    K.cilindro(sc, "cuerpo", 0.06, 0.2, vid, (0, 0, 0.1), v=48)
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.06, radius2=0.022, depth=0.12, location=(0, 0, 0.26)); c = bpy.context.object; c.data.materials.append(vid)
    [setattr(p_, "use_smooth", True) for p_ in c.data.polygons]
    K.cilindro(sc, "tapon", 0.024, 0.04, K.mat("tapon_k", (0.9, 0.9, 0.88), 0.4), (0, 0, 0.34), v=32)
    K.cilindro(sc, "etiq_k", 0.0605, 0.08, K.mat("etiq_k", (0.95, 0.92, 0.85), 0.7), (0, 0, 0.11), v=48)
    sombra(); foto((0.1, -1.0, 0.3), (0, 0, 0.18), 50, (360, 560), fuerza=1.1)
    PUNTOS.update(ancla=(0, 0, 0), boca=(0, 0, 0.36))

elif SP == "despertador":              # despertador de campanas (a: quieto · b: sonando, campanas inclinadas)
    lat = K.mat("lat_d", (0.85, 0.15, 0.1), 0.3, metal=0.6); cromo = K.mat("cromo_d", (0.9, 0.9, 0.92), 0.15, metal=1.0)
    K.cilindro(sc, "caja_d", 0.1, 0.05, lat, (0, 0, 0.13), (R(90), 0, 0), v=48)
    K.cilindro(sc, "esfera_d", 0.085, 0.052, K.mat("esfera_d", (0.95, 0.93, 0.85), 0.4), (0, -0.001, 0.13), (R(90), 0, 0), v=48)
    for k in range(12):
        a_ = k * math.pi / 6
        K.caja(sc, f"marca{k}", (0.004, 0.003, 0.014), K.mat("marca", (0.05, 0.05, 0.05), 0.5), (math.sin(a_) * 0.07, -0.028, 0.13 + math.cos(a_) * 0.07), (0, a_, 0))
    K.caja(sc, "aguja_h", (0.006, 0.003, 0.045), K.mat("aguja", (0.05, 0.05, 0.05), 0.5), (0.012, -0.03, 0.15), (0, R(30), 0))
    K.caja(sc, "aguja_m", (0.004, 0.003, 0.065), K.mat("aguja", (0.05, 0.05, 0.05), 0.5), (-0.01, -0.031, 0.16), (0, R(-20), 0))
    inc = 25 if PO == "b" else 0
    for sx in (-1, 1):
        K.esfera(sc, f"campana{sx}", 0.045, cromo, (sx * 0.065, 0, 0.235), (1, 1, 0.75))
        sc.objects[f"campana{sx}"].rotation_euler = (0, R(sx * (30 + inc)), 0)
        K.cilindro(sc, f"pata{sx}", 0.008, 0.06, cromo, (sx * 0.06, 0, 0.03), (0, R(sx * 20), 0))
    K.cilindro(sc, "martillo", 0.004, 0.06, cromo, (0.02 if PO == "b" else 0, 0, 0.25))
    sombra(); foto((0.1, -0.9, 0.25), (0, 0, 0.14), 50, (400, 400), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "cerbatana":                # cerbatana de hojalata (larga, en horizontal: boquilla a la izquierda)
    hoj = K.mat("hojalata", (0.55, 0.55, 0.58), 0.3, metal=0.9)
    K.cilindro(sc, "tubo", 0.012, 0.6, hoj, (0, 0, 0), (0, R(90), 0))
    K.cilindro(sc, "boquilla", 0.016, 0.04, K.mat("boquilla", (0.3, 0.2, 0.1), 0.6), (-0.31, 0, 0), (0, R(90), 0))
    K.cilindro(sc, "anillo", 0.015, 0.02, K.mat("anillo", (0.7, 0.55, 0.2), 0.3, metal=1.0), (0.29, 0, 0), (0, R(90), 0))
    foto((0, -1.5, 0.1), (0, 0, 0), 50, (700, 200), fuerza=1.1)
    PUNTOS.update(ancla=(-0.25, 0, 0), boca=(-0.33, 0, 0), punta=(0.31, 0, 0))
elif SP == "palo":                     # pértiga larga con punta de alambre (vertical; se sujeta abajo)
    mad = K.mat("pertiga", (0.45, 0.3, 0.16), 0.7)
    K.cilindro(sc, "pertiga", 0.015, 2.2, mad, (0, 0, 1.1))
    for k in range(3): K.cilindro(sc, f"alambre{k}", 0.003, 0.08, K.mat("alambre", (0.6, 0.6, 0.6), 0.3, metal=1.0), ((k - 1) * 0.015, 0, 2.24), (0, R((k - 1) * 20), 0))
    foto((0, -6.5, 1.15), (0, 0, 1.15), 50, (200, 1400), fuerza=1.1)
    PUNTOS.update(ancla=(0, 0, 0.3), mano=(0, 0, 0.3), punta=(0, 0, 2.28))
elif SP == "guisante":                 # guisante seco (verde apagado, algo arrugado)
    m = K.mat("guis_s", (0.35, 0.45, 0.12), 0.6)
    nt = m.node_tree; b_ = nt.nodes["Principled BSDF"]; nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 60.0
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.5; nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b_.inputs["Normal"])
    K.esfera(sc, "guisante", 0.02, m, (0, 0, 0.02))
    foto((0, -0.3, 0.05), (0, 0, 0.02), 50, (160, 160), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0.02)
elif SP == "vecino":                   # vecino en camisón y gorro de dormir asomado (busto, para la ventana)
    piel = K.mat("piel_v", (0.85, 0.62, 0.5), 0.5); camison = K.mat("camison", (0.92, 0.9, 0.85), 0.8, sheen=0.5)
    K.cilindro(sc, "tronco", 0.17, 0.3, camison, (0, 0, 0.15)); K.esfera(sc, "cabeza", 0.13, piel, (0, 0, 0.42), (1, 0.95, 1.05))
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.13, radius2=0.01, depth=0.3, location=(0.05, 0, 0.6)); g = bpy.context.object
    g.rotation_euler = (0, R(-35), 0); g.data.materials.append(K.mat("gorro", (0.75, 0.15, 0.12), 0.8, sheen=0.5))
    K.esfera(sc, "borla", 0.03, K.mat("borla", (0.95, 0.95, 0.9), 0.9), (0.2, 0, 0.7))
    for sx in (-1, 1):
        K.esfera(sc, f"ojo{sx}", 0.015, K.mat("ojo_v", (0.02, 0.02, 0.02), 0.1), (sx * 0.045, -0.12, 0.44))
        K.caja(sc, f"ceja{sx}", (0.05, 0.01, 0.012), K.mat("ceja_v", (0.3, 0.2, 0.1), 0.8), (sx * 0.045, -0.125, 0.475), (0, R(sx * -18 if PO == "enfadado" else 0), 0))
    K.esfera(sc, "boca_v", 0.025, K.mat("boca_v", (0.4, 0.08, 0.08), 0.5), (0, -0.125, 0.38), (1.2, 0.4, 0.6 if PO == "enfadado" else 0.3))
    if PO == "enfadado":
        for sx in (-1, 1): K.cilindro(sc, f"brazo{sx}", 0.04, 0.3, camison, (sx * 0.22, 0, 0.35), (0, R(sx * 30), 0)); K.esfera(sc, f"puno{sx}", 0.045, piel, (sx * 0.3, 0, 0.48))
    foto((0, -2.0, 0.4), (0, 0, 0.38), 50, (400, 400), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0)

elif SP == "lamina":                   # lámina de plástico de burbujas (a: plana de frente · rollo: enrollada)
    plast = K.mat("plastico", (0.85, 0.92, 0.95), 0.05)
    pb = plast.node_tree.nodes["Principled BSDF"]; pb.inputs["Transmission Weight"].default_value = 0.85; pb.inputs["IOR"].default_value = 1.3
    cara = K.mat("cara_l", (0.8, 0.88, 0.9), 0.15); cb = cara.node_tree.nodes["Principled BSDF"]; cb.inputs["Alpha"].default_value = 0.35
    W_, H_ = (0.8, 1.0) if PO == "a" else (0.6, 0.6)
    K.caja(sc, "base_l", (W_, 0.004, H_), cara, (0, 0, H_ / 2), bisel=0.0)
    paso = 0.045
    for i in range(int(W_ / paso)):
        for j in range(int(H_ / paso)):
            x = -W_ / 2 + paso / 2 + i * paso + (paso / 2 if j % 2 else 0)
            if abs(x) > W_ / 2 - 0.01: continue
            K.esfera(sc, f"b{i}_{j}", 0.017, plast, (x, -0.004, paso / 2 + j * paso), (1, 0.6, 1))
    if PO == "rollo":
        bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.join(); o = bpy.context.object
        o.rotation_euler = (0, 0, 0); m = o.modifiers.new("curva", "SIMPLE_DEFORM"); m.deform_method = "BEND"; m.angle = R(300); m.deform_axis = "Z"
    foto((0.25, -2.6, H_ / 2), (0, 0, H_ / 2), 50, (600, 700), hdr="brown_photostudio_02_2k.hdr", fuerza=1.3)
    PUNTOS.update(ancla=(0, 0, 0), centro=(0, 0, H_ / 2))
elif SP == "cortina":                  # cortina de ducha de plástico con anillas (a: azul · b: rosa)
    col = (0.3, 0.6, 0.85) if PO == "a" else (0.95, 0.55, 0.65)
    tela = K.mat("cortina", col, 0.3); tela.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.85
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0.5)); c = bpy.context.object; c.scale = (0.5, 1, 1); c.rotation_euler = (R(90), 0, 0)
    bpy.ops.object.transform_apply(scale=True, rotation=True)
    bpy.ops.object.modifier_add(type="SUBSURF"); c.modifiers[-1].levels = 4; c.modifiers[-1].subdivision_type = "SIMPLE"
    wv = c.modifiers.new("ondas", "WAVE"); wv.use_normal = False; wv.use_y = True; wv.use_x = False; wv.height = 0.03; wv.width = 0.06; wv.narrowness = 1.0
    c.data.materials.append(tela)
    for k in range(8): bpy.ops.mesh.primitive_torus_add(major_radius=0.02, minor_radius=0.004, location=(-0.44 + k * 0.125, 0, 1.0), rotation=(R(90), 0, 0)); bpy.context.object.data.materials.append(K.mat("anilla", (0.9, 0.9, 0.92), 0.2, metal=1.0))
    foto((0.2, -2.6, 0.5), (0, 0, 0.5), 50, (500, 600), fuerza=1.2)
    PUNTOS.update(ancla=(0, 0, 0), mano=(0, 0, 1.0))
elif SP == "invernadero":              # invernadero pequeño de cristal con macetas
    vid = K.mat("vid_i", (0.85, 0.95, 0.9), 0.05); vid.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.8
    marco = K.mat("marco_i", (0.9, 0.9, 0.88), 0.4)
    K.caja(sc, "cuerpo_i", (1.2, 0.8, 0.8), vid, (0, 0, 0.4), bisel=0.0)
    for sy in (-1, 1):
        K.caja(sc, f"tejado{sy}", (1.22, 0.47, 0.01), vid, (0, sy * 0.2, 0.95), (R(sy * -35), 0, 0), bisel=0.0)
    for x in (-0.6, -0.3, 0, 0.3, 0.6):
        K.caja(sc, f"mont{x}", (0.03, 0.82, 0.03), marco, (x, 0, 0.8)); K.caja(sc, f"pil{x}", (0.03, 0.03, 0.8), marco, (x, -0.4, 0.4))
    K.caja(sc, "cumbrera", (1.24, 0.04, 0.04), marco, (0, 0, 1.08))
    for k in range(4):
        K.cilindro(sc, f"maceta{k}", 0.07, 0.12, K.mat("barro", (0.65, 0.3, 0.15), 0.8), (-0.42 + k * 0.28, 0, 0.06))
        K.esfera(sc, f"planta{k}", 0.1, K.mat("planta", (0.15, 0.45, 0.1), 0.7), (-0.42 + k * 0.28, 0, 0.2), (1, 1, 1.3))
    sombra(); foto((0.6, -3.2, 0.9), (0, 0, 0.5), 50, (700, 600), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.1)
    PUNTOS.update(ancla=(0, 0, 0), techo=(0, 0, 1.1))
elif SP == "ordenador":                # ordenador de 1960: armario con bobinas de cinta y panel de luces (sin marca)
    gris = K.mat("gris_o", (0.55, 0.58, 0.6), 0.4); negro = K.mat("negro_o", (0.06, 0.06, 0.07), 0.5)
    K.caja(sc, "armario", (0.7, 0.5, 1.5), gris, (0, 0, 0.75), bisel=0.01)
    for k, z in enumerate((1.15, 0.75)):
        K.cilindro(sc, f"bobina{k}", 0.13, 0.03, negro, (-0.15 + k * 0.3, -0.26, 1.1), (R(90), 0, 0), v=48)
        K.cilindro(sc, f"buje{k}", 0.04, 0.035, K.mat("buje", (0.8, 0.8, 0.82), 0.2, metal=1.0), (-0.15 + k * 0.3, -0.27, 1.1), (R(90), 0, 0))
    K.caja(sc, "panel", (0.55, 0.02, 0.3), negro, (0, -0.255, 0.55))
    for k in range(12):
        m = K.mat(f"luz{k}", ((1, 0.2, 0.1), (1, 0.8, 0.1), (0.2, 1, 0.3))[k % 3], 0.3)
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (*((1, 0.2, 0.1), (1, 0.8, 0.1), (0.2, 1, 0.3))[k % 3], 1)
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3.0 if (k * 7) % 5 < 3 else 0.0
        K.esfera(sc, f"led{k}", 0.012, m, (-0.2 + (k % 6) * 0.08, -0.27, 0.6 - (k // 6) * 0.1))
    sombra(); foto((0.5, -3.0, 0.9), (0, 0, 0.75), 50, (500, 800), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0)

elif SP == "torre":                    # torre de hierro de 1889 (perfil exponencial, celosía triangulada, plataformas)
    import bmesh
    hierro = K.mat("hierro_t", (0.2, 0.12, 0.07), 0.45, metal=0.5)
    H = 3.0; w = lambda z: 0.58 * math.exp(-1.0 * z) + 0.02
    def cara(nombre, z0, z1, n, u0=-1.0, u1=1.0):
        me = bpy.data.meshes.new(nombre); bm = bmesh.new()
        for lado in range(4):
            ang = lado * math.pi / 2
            fil = []
            for i in range(n + 1):
                z = z0 + (z1 - z0) * i / n; ww = w(z); fila = []
                for u in (u0, u0 + (u1 - u0) / 3, u0 + 2 * (u1 - u0) / 3, u1):
                    x, y = u * ww, -ww
                    fila.append(bm.verts.new((x * math.cos(ang) - y * math.sin(ang), x * math.sin(ang) + y * math.cos(ang), z)))
                fil.append(fila)
            for i in range(n):
                for j in range(3):
                    bm.faces.new((fil[i][j], fil[i][j + 1], fil[i + 1][j + 1], fil[i + 1][j]))
        bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nombre, me); sc.collection.objects.link(o)
        o.modifiers.new("tri", "TRIANGULATE"); wf = o.modifiers.new("wf", "WIREFRAME"); wf.thickness = 0.013; wf.use_replace = True
        o.data.materials.append(hierro); return o
    for sx in (-1, 1):                 # las 4 patas (dos bandas por cara, separadas por el arco)
        cara(f"pata{sx}", 0.0, 0.53, 6, u0=sx * 1.0, u1=sx * 0.55)
    cara("tramo1", 0.53, 1.07, 8); cara("tramo2", 1.07, 2.55, 22)
    for lado in range(4):              # arcos decorativos entre patas
        ang = lado * math.pi / 2
        bpy.ops.mesh.primitive_torus_add(major_radius=0.36, minor_radius=0.012, location=(math.sin(ang) * -0.42, -math.cos(ang) * 0.42, 0.14), rotation=(R(90), 0, ang))
        bpy.context.object.data.materials.append(hierro)
    for z, ww in ((0.53, w(0.53) + 0.06), (1.07, w(1.07) + 0.04)):
        K.caja(sc, f"plat{z}", (2 * ww, 2 * ww, 0.05), hierro, (0, 0, z))
    K.caja(sc, "cabina", (0.1, 0.1, 0.12), hierro, (0, 0, 2.6)); K.cilindro(sc, "antena", 0.01, 0.4, hierro, (0, 0, 2.85))
    sombra(); foto((2.2, -6.0, 1.5), (0, 0, 1.45), 50, (520, 1300), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.3)
    PUNTOS.update(ancla=(0, 0, 0), cima=(0, 0, 3.05))
elif SP == "lona":                     # algo gigantesco tapado con una lona roja (perfil alto y estrecho, pliegues)
    import bmesh
    tela = K.mat("lona_r", (0.25, 0.015, 0.02), 0.7)
    me = bpy.data.meshes.new("lona"); bm = bmesh.new(); n, m = 40, 48; H = 3.0
    w = lambda z: 0.62 * math.exp(-1.05 * z) + 0.05
    filas = []
    for i in range(n + 1):
        z = H * i / n; fila = []
        for j in range(m):
            a_ = 2 * math.pi * j / m
            r = w(z) * (1 + 0.06 * math.sin(a_ * 9 + z * 2) * (1 - z / H)) + (0.08 * (1 - z / 0.5) if z < 0.5 else 0)
            fila.append(bm.verts.new((r * math.cos(a_), r * math.sin(a_), z)))
        filas.append(fila)
    for i in range(n):
        for j in range(m):
            bm.faces.new((filas[i][j], filas[i][(j + 1) % m], filas[i + 1][(j + 1) % m], filas[i + 1][j]))
    top = bm.verts.new((0, 0, H + 0.08))
    for j in range(m): bm.faces.new((filas[n][j], filas[n][(j + 1) % m], top))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("lona", me); sc.collection.objects.link(o); o.data.materials.append(tela)
    for pol in me.polygons: pol.use_smooth = True
    o.modifiers.new("sub", "SUBSURF").levels = 1
    for k in range(4):                 # cuerdas que la atan
        bpy.ops.mesh.primitive_torus_add(major_radius=w(0.4 + k * 0.6) + 0.01, minor_radius=0.012, location=(0, 0, 0.4 + k * 0.6))
        bpy.context.object.data.materials.append(K.mat("cuerda", (0.6, 0.48, 0.3), 0.9))
    sombra(); foto((2.2, -6.0, 1.5), (0, 0, 1.45), 50, (520, 1300), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.3)
    PUNTOS.update(ancla=(0, 0, 0), cima=(0, 0, 3.05))
elif SP == "tiburon":                  # tiburón de perfil (a: nada, cola a un lado · b: cola al otro, boca entreabierta)
    import bmesh
    m = bpy.data.materials.new("piel_tib"); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes["Principled BSDF"]
    geo = nt.nodes.new("ShaderNodeNewGeometry"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); rmp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(geo.outputs["Position"], sep.inputs["Vector"]); nt.links.new(sep.outputs["Z"], rmp.inputs["Fac"])
    rmp.color_ramp.elements[0].position = 0.43; rmp.color_ramp.elements[0].color = (0.85, 0.86, 0.85, 1)
    rmp.color_ramp.elements[1].position = 0.5; rmp.color_ramp.elements[1].color = (0.2, 0.25, 0.3, 1)
    nt.links.new(rmp.outputs["Color"], bs.inputs["Base Color"]); bs.inputs["Roughness"].default_value = 0.35
    me = bpy.data.meshes.new("tib"); bm = bmesh.new(); n, k = 40, 24; L = 2.0
    cola = 0.25 if PO == "a" else -0.25
    filas = []
    for i in range(n + 1):
        u = i / n; x = L * (0.5 - u)
        r = 0.23 * (math.sin(math.pi * min(1, u * 1.15)) ** 0.8) * (1 - 0.6 * max(0, u - 0.6)) + 0.01
        yoff = cola * max(0, u - 0.55) ** 2 * 2
        fila = []
        for j in range(k):
            a_ = 2 * math.pi * j / k
            fila.append(bm.verts.new((x, r * math.cos(a_) * 0.8 + yoff, 0.5 + r * math.sin(a_) * (1.0 if math.sin(a_) > 0 else 0.85))))
        filas.append(fila)
    for i in range(n):
        for j in range(k):
            bm.faces.new((filas[i][j], filas[i][(j + 1) % k], filas[i + 1][(j + 1) % k], filas[i + 1][j]))
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("tib", me); sc.collection.objects.link(o); o.data.materials.append(m)
    for pol in me.polygons: pol.use_smooth = True
    def aleta(nombre, pts, grosor=0.02):
        me2 = bpy.data.meshes.new(nombre); bm2 = bmesh.new(); vs = [bm2.verts.new(p) for p in pts]; f = bm2.faces.new(vs)
        bmesh.ops.extrude_face_region(bm2, geom=[f]); bm2.to_mesh(me2); bm2.free()
        ob = bpy.data.objects.new(nombre, me2); sc.collection.objects.link(ob); ob.data.materials.append(m)
        sol = ob.modifiers.new("sol", "SOLIDIFY"); sol.thickness = grosor
        return ob
    aleta("dorsal", [(0.3, 0, 0.66), (-0.2, 0, 0.66), (-0.12, 0, 0.72), (-0.02, 0, 1.1)])
    yc = cola * 0.45 ** 2 * 2
    aleta("caudal", [(-0.92, yc, 0.52), (-1.3, yc, 1.0), (-1.12, yc, 0.52), (-1.25, yc, 0.18), (-0.92, yc, 0.46)])
    aleta("pectoral", [(0.38, -0.2, 0.4), (0.12, -0.2, 0.38), (-0.1, -0.22, 0.08)])
    aleta("anal", [(-0.55, 0, 0.36), (-0.7, 0, 0.36), (-0.68, 0, 0.25)])
    for g in range(5): K.caja(sc, f"agalla{g}", (0.008, 0.01, 0.09), K.mat("agalla", (0.1, 0.12, 0.14), 0.5), (0.48 - g * 0.045, -0.17, 0.5), (0, R(10), 0))
    K.esfera(sc, "ojo_t", 0.022, K.mat("ojo_t", (0.01, 0.01, 0.01), 0.05), (0.72, -0.12, 0.56))
    if PO == "b":
        K.esfera(sc, "boca_t", 0.06, K.mat("boca_t", (0.25, 0.05, 0.06), 0.5), (0.8, -0.08, 0.41), (1.4, 0.8, 0.4))
        for d in range(6): bpy.ops.mesh.primitive_cone_add(radius1=0.012, depth=0.03, location=(0.72 + d * 0.025, -0.11, 0.43), rotation=(R(180), 0, 0)); bpy.context.object.data.materials.append(K.mat("diente", (0.95, 0.95, 0.9), 0.3))
    foto((0, -4.2, 0.55), (0, 0, 0.55), 50, (1000, 560), fuerza=1.2)
    PUNTOS.update(ancla=(0, 0, 0.5), boca=(0.85, 0, 0.45))
elif SP == "musgo":                    # mata de musgo primitivo (unos centímetros) sobre una piedra
    K.esfera(sc, "piedra_m", 0.08, C.pbr("roca_m", "rock_boulder_dry", escala=3.0), (0, 0, 0.02), (1.4, 1, 0.5))
    verde = K.mat("musgo", (0.15, 0.3, 0.05), 0.8)
    for k in range(40):
        a_ = random.uniform(0, 2 * math.pi); r = random.uniform(0, 0.1)
        K.cilindro(sc, f"tallo{k}", 0.003, random.uniform(0.02, 0.05), verde, (r * math.cos(a_) * 1.3, r * math.sin(a_), 0.06), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3), 0))
        K.esfera(sc, f"capsula{k}", 0.006, K.mat("capsula", (0.45, 0.3, 0.08), 0.6), (r * math.cos(a_) * 1.3, r * math.sin(a_), 0.09))
    sombra(); foto((0, -0.6, 0.18), (0, 0, 0.05), 50, (400, 260), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "meteorito":                # roca ardiente con estela
    K.esfera(sc, "roca_me", 0.25, C.pbr("roca_me", "rock_boulder_dry", escala=2.0, tinte=(0.35, 0.3, 0.28)), (0, 0, 0), (1.1, 1, 0.9))
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.3, radius2=0.02, depth=1.6, location=(0.9, 0, 0.6), rotation=(0, R(-56), 0)); e = bpy.context.object
    e.hide_render = True                # la estela se dibuja en 2D (brillo aditivo)
    em = K.mat("estela", (1, 0.4, 0.05), 0.5); em.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1, 0.35, 0.05, 1)
    em.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6.0
    e.data.materials.append(em)
    foto((0, -4.0, 0.3), (0.4, 0, 0.3), 50, (700, 600), fuerza=1.0)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "dino":                     # saurópodo (a: anda · b: otro paso)
    piel = C.pbr("piel_d", "rock_boulder_dry", escala=4.0, tinte=(0.45, 0.5, 0.3), bump=0.3)
    K.esfera(sc, "cuerpo_d", 0.6, piel, (0, 0, 1.3), (1.5, 0.75, 0.8))
    bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0)); cu = bpy.context.object
    pts = cu.data.splines[0].bezier_points; pts[0].co = (0.8, 0, 1.5); pts[0].handle_right = (1.3, 0, 2.2); pts[1].co = (1.6, 0, 3.0); pts[1].handle_left = (1.3, 0, 2.9)
    pts[0].handle_left = (0.3, 0, 0.8); pts[1].handle_right = (1.9, 0, 3.1); cu.data.bevel_depth = 0.16; cu.data.materials.append(piel)
    K.esfera(sc, "cabeza_d", 0.17, piel, (1.72, 0, 3.05), (1.5, 0.9, 0.8))
    bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0)); co = bpy.context.object
    p2 = co.data.splines[0].bezier_points; p2[0].co = (-0.8, 0, 1.3); p2[0].handle_right = (-1.6, 0, 1.3); p2[1].co = (-2.8, 0, 0.6); p2[1].handle_left = (-2.2, 0, 0.7)
    p2[0].handle_left = (-0.3, 0, 1.3); p2[1].handle_right = (-3.2, 0, 0.5); co.data.bevel_depth = 0.14; co.data.materials.append(piel)
    paso = 0.12 if PO == "a" else -0.12
    for k, (x, y) in enumerate(((0.55, -0.3), (0.55, 0.3), (-0.55, -0.3), (-0.55, 0.3))):
        sw = paso * (1 if k in (0, 3) else -1)
        K.cilindro(sc, f"pata_d{k}", 0.16, 1.1, piel, (x + sw * 0.5, y, 0.55), (0, sw, 0))
    sombra(); foto((0.3, -9.0, 1.6), (-0.4, 0, 1.6), 50, (900, 700), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "fosil":                    # losa de piedra con escamas fósiles diminutas y una lupa
    K.caja(sc, "losa_f", (0.5, 0.35, 0.06), C.pbr("losa_f", "concrete_wall_008", escala=2.0, tinte=(0.75, 0.68, 0.55)), (0, 0, 0.03), bisel=0.01)
    for k in range(14):
        K.esfera(sc, f"escama{k}", 0.012, K.mat("escama_f", (0.25, 0.2, 0.15), 0.4), (random.uniform(-0.15, 0.15), random.uniform(-0.1, 0.1), 0.062), (1.3, 1, 0.4))
    lat = K.mat("laton_f", (0.85, 0.65, 0.3), 0.25, metal=1.0)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.08, minor_radius=0.008, location=(0.08, -0.05, 0.12), rotation=(R(60), 0, 0)); bpy.context.object.data.materials.append(lat)
    K.cilindro(sc, "mango_f", 0.012, 0.15, K.mat("mango_f", (0.2, 0.1, 0.05), 0.5), (0.2, -0.13, 0.08), (R(60), R(50), 0))
    sombra(); foto((0, -0.9, 0.55), (0, 0, 0.05), 50, (600, 420), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "arbol":                    # el primer árbol (tipo Archaeopteris): tronco alto y ramas con frondas de helecho
    corteza = C.pbr("corteza", "rock_boulder_dry", escala=5.0, tinte=(0.35, 0.25, 0.15))
    K.cilindro(sc, "tronco_a", 0.12, 3.0, corteza, (0, 0, 1.5)); K.cilindro(sc, "base_a", 0.22, 0.4, corteza, (0, 0, 0.2))
    hoja = K.mat("fronda", (0.12, 0.32, 0.08), 0.7)
    for k in range(18):
        z = 1.6 + k * 0.08; a_ = k * 2.4; lg = 0.9 - k * 0.035
        bpy.ops.mesh.primitive_plane_add(size=1, location=(math.cos(a_) * lg / 2, math.sin(a_) * lg / 2, z + 0.1)); f = bpy.context.object
        f.scale = (lg, 0.18, 1); f.rotation_euler = (0, R(-20), a_); f.data.materials.append(hoja)
        K.cilindro(sc, f"rama_a{k}", 0.015, lg, corteza, (math.cos(a_) * lg / 2, math.sin(a_) * lg / 2, z + 0.08), (0, R(70), a_))
    sombra(); foto((0, -9.5, 1.8), (0, 0, 1.7), 50, (700, 1100), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.2)
    PUNTOS.update(ancla=(0, 0, 0))
elif SP == "conejo":                   # conejo de granja (a: sentado · b: salto · c: de frente, mira)
    pelo = K.mat("pelo_cj", (0.38, 0.24, 0.13) if PO != "c" else (0.85, 0.83, 0.8), 0.9, sheen=0.5)
    claro = K.mat("pelo_cl", (0.92, 0.88, 0.82), 0.9, sheen=0.6)
    if PO == "b":
        K.esfera(sc, "cuerpo_cj", 0.16, pelo, (0, 0, 0.2), (1.5, 0.85, 0.75)); K.esfera(sc, "cab_cj", 0.09, pelo, (0.22, 0, 0.28), (1.15, 0.9, 0.95))
        K.esfera(sc, "pataT", 0.06, pelo, (-0.24, 0, 0.12), (2.2, 0.6, 0.5)); K.esfera(sc, "pataD", 0.03, pelo, (0.2, 0, 0.1), (2.0, 0.6, 0.6))
        K.esfera(sc, "cola_cj", 0.045, claro, (-0.24, 0, 0.26)); hx, hz, rot = 0.22, 0.28, -50
    else:
        K.esfera(sc, "cuerpo_cj", 0.16, pelo, (0, 0, 0.15), (1.15, 0.9, 1.0)); K.esfera(sc, "cab_cj", 0.095, pelo, (0.12, 0, 0.32), (1.1, 0.95, 1.0))
        K.esfera(sc, "pata_cj", 0.05, pelo, (-0.08, 0, 0.04), (2.0, 1.6, 0.6)); K.esfera(sc, "cola_cj", 0.045, claro, (-0.17, 0, 0.12)); hx, hz, rot = 0.12, 0.32, -10
        K.esfera(sc, "pecho_cj", 0.07, claro, (0.12, -0.05, 0.18), (0.8, 0.8, 1.2))
    for sy in (-1, 1):
        K.esfera(sc, f"oreja{sy}", 0.03, pelo, (hx - 0.03, sy * 0.035, hz + 0.13), (0.8, 0.5, 3.0))
        K.esfera(sc, f"oreja_in{sy}", 0.02, K.mat("oreja_in", (0.85, 0.55, 0.55), 0.6), (hx - 0.02, sy * 0.035 - 0.012 * (1 if PO == "c" else 0), hz + 0.13), (0.6, 0.35, 2.6))
        K.esfera(sc, f"ojo_cj{sy}", 0.016, K.mat("ojo_cj", (0.02, 0.01, 0.01), 0.05), (hx + 0.06, sy * 0.055, hz + 0.02))
    K.esfera(sc, "nariz_cj", 0.012, K.mat("nariz_cj", (0.8, 0.45, 0.5), 0.4), (hx + 0.1, 0, hz - 0.01))
    sombra()
    if PO == "c":
        foto((0.9, -0.05, 0.3), (0, 0, 0.22), 50, (320, 360), fuerza=1.2)
    else:
        foto((0, -1.5, 0.3), (0.02, 0, 0.22), 50, (360, 320), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "bicornio":                 # sombrero bicornio de Napoleón, con escarapela
    neg = K.mat("fieltro_b", (0.03, 0.03, 0.035), 0.5, sheen=0.4)
    K.esfera(sc, "copa_bi", 0.1, neg, (0, 0, 0.1), (1.0, 0.95, 0.6))
    K.esfera(sc, "ala_bi", 0.12, neg, (0, 0, 0.1), (2.2, 0.35, 0.9))
    K.cilindro(sc, "escarapela", 0.04, 0.01, K.mat("escar", (0.08, 0.15, 0.6), 0.5), (0.0, -0.045, 0.16), (R(90), 0, 0))
    K.cilindro(sc, "escar2", 0.026, 0.012, K.mat("escar2", (0.9, 0.9, 0.9), 0.5), (0.0, -0.048, 0.16), (R(90), 0, 0))
    K.cilindro(sc, "escar3", 0.013, 0.014, K.mat("escar3", (0.7, 0.05, 0.05), 0.5), (0.0, -0.051, 0.16), (R(90), 0, 0))
    lat = K.mat("galon", (0.85, 0.65, 0.25), 0.3, metal=1.0)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.006, location=(0, 0, 0.12)); t_ = bpy.context.object; t_.scale = (2.2, 0.36, 1.0); t_.data.materials.append(lat)
    foto((0, -1.1, 0.14), (0, 0, 0.1), 50, (420, 240), fuerza=1.2)
    PUNTOS.update(ancla=(0, 0, 0))
elif SP == "carruaje":                 # carruaje imperial verde oscuro con ruedas doradas
    caja_m = K.mat("caja_car", (0.04, 0.12, 0.07), 0.35); oro = K.mat("oro_car", (0.85, 0.62, 0.22), 0.3, metal=1.0)
    K.caja(sc, "caja_car", (1.4, 0.9, 0.9), caja_m, (0, 0, 1.05), bisel=0.08)
    K.caja(sc, "techo_car", (1.5, 0.95, 0.08), K.mat("techo_car", (0.03, 0.03, 0.03), 0.4), (0, 0, 1.53), bisel=0.03)
    K.caja(sc, "ventana_car", (0.45, 0.92, 0.35), K.mat("vent_car", (0.08, 0.1, 0.12), 0.05), (0.2, 0, 1.15), bisel=0.02)
    K.caja(sc, "puerta_car", (0.5, 0.91, 0.75), caja_m, (-0.35, 0, 1.0), bisel=0.02)
    K.cilindro(sc, "escudo_car", 0.08, 0.01, oro, (-0.35, -0.46, 1.05), (R(90), 0, 0))
    K.caja(sc, "pescante", (0.5, 0.8, 0.12), caja_m, (0.95, 0, 1.0), bisel=0.02)
    for x in (-0.55, 0.6):
        for y in (-0.5, 0.5):
            r = 0.42 if x < 0 else 0.32
            bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.03, location=(x, y, r), rotation=(R(90), 0, 0)); bpy.context.object.data.materials.append(oro)
            for g in range(6): K.cilindro(sc, f"radio{x}{y}{g}", 0.012, r * 2, oro, (x, y, r), (R(90), R(g * 30), 0))
    sombra(); foto((0.4, -5.5, 1.0), (0, 0, 0.85), 50, (700, 520), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "jaula":                    # cajón de madera con rejilla (de aquí salen los conejos)
    mad = C.pbr("mad_j", "wood_table_001", escala=1.0, tinte=(0.7, 0.55, 0.4))
    K.caja(sc, "base_j", (0.7, 0.45, 0.06), mad, (0, 0, 0.03)); K.caja(sc, "techo_j", (0.7, 0.45, 0.04), mad, (0, 0, 0.42))
    for x in (-0.33, 0.33): K.caja(sc, f"lado_j{x}", (0.04, 0.45, 0.4), mad, (x, 0, 0.22))
    K.caja(sc, "fondo_j", (0.7, 0.03, 0.4), mad, (0, 0.21, 0.22))
    for k in range(8): K.cilindro(sc, f"barra_j{k}", 0.006, 0.38, K.mat("barra", (0.3, 0.3, 0.3), 0.3, metal=1.0), (-0.28 + k * 0.08, -0.22, 0.22))
    sombra(); foto((0.3, -2.0, 0.6), (0, 0, 0.22), 50, (420, 340), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "latigo":                   # látigo de cochero
    K.cilindro(sc, "mango_l", 0.015, 0.4, K.mat("mango_l", (0.25, 0.12, 0.05), 0.5), (0, 0, 0.2))
    bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0)); cu = bpy.context.object; p_ = cu.data.splines[0].bezier_points
    p_[0].co = (0, 0, 0.4); p_[0].handle_right = (0.1, 0, 0.7); p_[0].handle_left = (0, 0, 0.3); p_[1].co = (0.5, 0, 0.5); p_[1].handle_left = (0.35, 0, 0.8); p_[1].handle_right = (0.6, 0, 0.4)
    cu.data.bevel_depth = 0.005; cu.data.materials.append(K.mat("cuero_l", (0.12, 0.07, 0.04), 0.6))
    foto((0.25, -1.6, 0.4), (0.25, 0, 0.35), 50, (360, 360), fuerza=1.2)
    PUNTOS.update(ancla=(0, 0, 0.2), mano=(0, 0, 0.15))
elif SP == "piramide":                 # la Gran Pirámide de cerca: bloques de caliza escalonados
    caliza = C.pbr("caliza_p", "plastered_wall_04", escala=3.0, tinte=(0.92, 0.78, 0.55), bump=0.8)
    for k in range(18):
        w = 2.0 * (1 - k / 18); K.caja(sc, f"piso{k}", (w, w, 1 / 9), caliza, (0, 0, k / 9 + 1 / 18), (0, 0, R(45)), bisel=0.005)
    sombra(); foto((0.0, -9.0, 1.2), (0, 0, 1.0), 50, (700, 560), fuerza=1.3)
    PUNTOS.update(ancla=(0, 0, 0), cima=(0, 0, 2.0))
elif SP == "reina":                    # busto de la reina: melena negra recta, collar ancho de oro y lapislázuli, corona de disco solar con cuernos
    piel = K.mat("piel_r", (0.72, 0.5, 0.34), 0.45); pelo = K.mat("pelo_r", (0.02, 0.02, 0.025), 0.35, sheen=0.4)
    oro = K.mat("oro_r", (0.9, 0.68, 0.25), 0.25, metal=1.0); azul = K.mat("lapis", (0.05, 0.15, 0.55), 0.3)
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.2, radius2=0.09, depth=0.3, location=(0, 0, 0.15)); t_ = bpy.context.object
    t_.scale = (1.0, 0.55, 1.0); t_.data.materials.append(K.mat("lino", (0.95, 0.93, 0.86), 0.7))
    K.cilindro(sc, "cuello_r", 0.045, 0.12, piel, (0, 0, 0.34))
    for k, (r, m) in enumerate(((0.17, oro), (0.145, azul), (0.12, oro), (0.095, azul))):
        K.cilindro(sc, f"collar{k}", r, 0.02, m, (0, -0.005 * k, 0.29 + k * 0.006), v=48); bpy.context.object.scale = (1, 0.62, 1)
    K.esfera(sc, "cabeza_r", 0.095, piel, (0, 0, 0.47), (0.88, 0.95, 1.12))
    K.esfera(sc, "craneo_p", 0.108, pelo, (0, 0.03, 0.49), (1.0, 0.9, 1.05))
    for sx in (-1, 1):
        K.caja(sc, f"melena{sx}", (0.06, 0.12, 0.2), pelo, (sx * 0.085, 0.01, 0.41), bisel=0.02)
    K.caja(sc, "flequillo", (0.16, 0.05, 0.035), pelo, (0, -0.06, 0.55), bisel=0.012)
    K.cilindro(sc, "diadema", 0.105, 0.02, oro, (0, 0.01, 0.575), v=48)
    K.esfera(sc, "cobra_c", 0.018, oro, (0, -0.105, 0.6), (0.9, 0.6, 1.5))
    K.cilindro(sc, "disco", 0.09, 0.015, K.mat("disco", (0.85, 0.25, 0.1), 0.3, metal=0.6), (0, 0.02, 0.73), (R(90), 0, 0), v=48)
    for sx in (-1, 1):
        bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0)); cu = bpy.context.object; p_ = cu.data.splines[0].bezier_points
        p_[0].co = (sx * 0.03, 0.02, 0.6); p_[0].handle_left = (sx * 0.02, 0.02, 0.58); p_[0].handle_right = (sx * 0.14, 0.02, 0.62)
        p_[1].co = (sx * 0.1, 0.02, 0.82); p_[1].handle_left = (sx * 0.15, 0.02, 0.72); p_[1].handle_right = (sx * 0.08, 0.02, 0.86)
        cu.data.bevel_depth = 0.012; cu.data.materials.append(oro)
    for sx in (-1, 1):
        K.esfera(sc, f"ojo_r{sx}", 0.011, K.mat("ojo_r", (0.02, 0.02, 0.02), 0.1), (sx * 0.033, -0.083, 0.48))
        K.caja(sc, f"kohl{sx}", (0.038, 0.004, 0.006), K.mat("kohl", (0.01, 0.01, 0.01), 0.3), (sx * 0.043, -0.086, 0.485), (0, R(-12 * sx), 0), bisel=0.0)
    K.esfera(sc, "labios", 0.013, K.mat("labios", (0.55, 0.15, 0.15), 0.4), (0, -0.088, 0.425), (1.8, 0.5, 0.6))
    sombra(); foto((0, -1.9, 0.45), (0, 0, 0.44), 50, (420, 620), fuerza=1.3)
    PUNTOS.update(ancla=(0, 0, 0), cabeza=(0, 0, 0.5))
elif SP == "cohete":                   # cohete lunar blanco y negro de tres fases
    bl = K.mat("cohete_b", (0.92, 0.92, 0.9), 0.4); ng = K.mat("cohete_n", (0.03, 0.03, 0.03), 0.4)
    for k, (z, h, m) in enumerate(((0.9, 1.8, bl), (2.15, 0.7, ng), (2.95, 0.9, bl), (3.6, 0.4, ng))):
        K.cilindro(sc, f"fase{k}", 0.2 if k < 2 else 0.16, h, m, (0, 0, z))
    bpy.ops.mesh.primitive_cone_add(radius1=0.16, depth=0.5, location=(0, 0, 4.05)); bpy.context.object.data.materials.append(bl)
    K.cilindro(sc, "torre_e", 0.01, 0.4, ng, (0, 0, 4.5))
    for a_ in range(4):
        bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.25, depth=0.03, location=(math.cos(a_ * 1.57) * 0.25, math.sin(a_ * 1.57) * 0.25, 0.25), rotation=(R(90), 0, a_ * 1.57 + 1.57))
        bpy.context.object.data.materials.append(ng)
    for k in range(5): K.cilindro(sc, f"tob{k}", 0.05, 0.15, ng, (math.cos(k * 1.26) * 0.1, math.sin(k * 1.26) * 0.1, -0.06))
    K.caja(sc, "franja", (0.02, 0.41, 0.3), ng, (0, 0, 1.2), bisel=0.0)
    foto((0, -12, 2.2), (0, 0, 2.2), 50, (300, 1000), fuerza=1.3)
    PUNTOS.update(ancla=(0, 0, -0.12), cola=(0, 0, -0.12))
elif SP == "columna":                  # columna griega dórica con capitel
    marmol = K.mat("marmol_c", (0.92, 0.9, 0.86), 0.3)
    K.caja(sc, "basa", (0.6, 0.6, 0.1), marmol, (0, 0, 0.05), bisel=0.01)
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=0.22, depth=2.6, location=(0, 0, 1.4)); c_ = bpy.context.object; c_.data.materials.append(marmol)
    for k in range(20):
        a_ = k * 2 * math.pi / 20; K.cilindro(sc, f"estria{k}", 0.025, 2.6, K.mat("estria", (0.78, 0.76, 0.72), 0.4), (0.215 * math.cos(a_), 0.215 * math.sin(a_), 1.4))
    K.cilindro(sc, "equino", 0.3, 0.12, marmol, (0, 0, 2.76)); K.caja(sc, "abaco", (0.7, 0.7, 0.12), marmol, (0, 0, 2.88), bisel=0.01)
    sombra(); foto((0, -8.0, 1.5), (0, 0, 1.5), 50, (360, 1000), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP in ("aldeana", "aldeano", "musico"):   # gente de Estrasburgo en 1518 (muñecos como la niña), bailando o tocando
    piel = K.mat("piel_m", (0.85, 0.63, 0.5), 0.5); pelo = K.mat("pelo_m", (0.3, 0.17, 0.08) if SP != "aldeano" else (0.12, 0.07, 0.03), 0.6, sheen=0.4)
    mujer = SP == "aldeana"
    ropa = K.mat(f"ropa_{SP}", (0.55, 0.12, 0.1) if mujer else ((0.15, 0.3, 0.12) if SP == "aldeano" else (0.35, 0.15, 0.45)), 0.85, sheen=0.4)
    delantal = K.mat("delantal", (0.92, 0.9, 0.82), 0.8); calzas = K.mat("calzas", (0.35, 0.25, 0.15), 0.8)
    cansado = PO == "c"
    paso = {"a": 1, "b": -1}.get(PO, 0)
    root = bpy.data.objects.new("raiz", None); sc.collection.objects.link(root)
    antes = set(sc.objects)
    for sx in (-1, 1):                 # piernas: una levantada al bailar
        alza = 0.12 if sx == paso else 0.0
        K.cilindro(sc, f"pierna{sx}", 0.032, 0.32, calzas, (sx * 0.06 + sx * alza * 0.5, -alza * 0.3, 0.16 + alza), (R(-40 * (alza > 0)), R(sx * 25 * (alza > 0)), 0))
        K.esfera(sc, f"zap{sx}", 0.045, K.mat("zap_m", (0.2, 0.12, 0.06), 0.5), (sx * 0.06 + sx * alza, -0.02 - alza * 0.6, 0.025 + alza * 1.6), (0.9, 1.4, 0.6))
    if mujer:
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.24 if paso else 0.2, radius2=0.1, depth=0.5, location=(0, 0, 0.5)); f_ = bpy.context.object
        f_.data.materials.append(ropa); f_.rotation_euler = (0, R(8 * paso), 0)
        K.cilindro(sc, "faja", 0.125, 0.035, delantal, (0, 0, 0.62))
    else:
        K.cilindro(sc, "tunica", 0.14, 0.4, ropa, (0, 0, 0.5)); K.cilindro(sc, "cinturon", 0.145, 0.03, K.mat("cinto", (0.2, 0.1, 0.04), 0.5), (0, 0, 0.45))
    for sx in (-1, 1):                 # brazos: arriba al bailar, abajo si toca o está agotado
        if paso:
            arr = sx == paso
            K.cilindro(sc, f"brazo{sx}", 0.03, 0.3, ropa, (sx * 0.2, 0, 0.84 if arr else 0.72), (0, R(sx * (25 if arr else 70)), 0))
            K.esfera(sc, f"mano{sx}", 0.035, piel, (sx * (0.26 if arr else 0.33), 0, 0.99 if arr else 0.77))
        elif SP == "musico":
            K.cilindro(sc, f"brazo{sx}", 0.03, 0.26, ropa, (sx * 0.12, -0.1, 0.68), (R(70), 0, R(sx * -20)))
            K.esfera(sc, f"mano{sx}", 0.035, piel, (sx * 0.05, -0.22, 0.72 + 0.05 * sx))
        else:
            K.cilindro(sc, f"brazo{sx}", 0.03, 0.3, ropa, (sx * 0.17, 0, 0.55), (0, R(sx * -12), 0)); K.esfera(sc, f"mano{sx}", 0.035, piel, (sx * 0.2, 0, 0.4))
    K.cilindro(sc, "cuello", 0.04, 0.06, piel, (0, 0, 0.73))
    K.esfera(sc, "cabeza", 0.13, piel, (0, 0, 0.86), (1, 0.95, 1.05))
    if mujer:
        K.esfera(sc, "cofia", 0.14, delantal, (0, 0.03, 0.9), (1.05, 1.0, 0.95)); K.esfera(sc, "flequillo", 0.08, pelo, (0, -0.08, 0.95), (1.3, 0.5, 0.35))
    elif SP == "musico":
        K.esfera(sc, "gorro_m", 0.14, K.mat("gorro_m", (0.8, 0.6, 0.15), 0.6), (0, 0.02, 0.95), (1.05, 1.05, 0.6))
        bpy.ops.mesh.primitive_cone_add(radius1=0.05, depth=0.3, location=(0.0, 0.02, 1.08), rotation=(R(-30), 0, 0)); bpy.context.object.data.materials.append(K.mat("gorro_m", (0.8, 0.6, 0.15), 0.6))
        if PO == "flauta":
            K.cilindro(sc, "flauta", 0.014, 0.42, K.mat("flauta", (0.55, 0.35, 0.15), 0.4), (0, -0.33, 0.75), (R(70), 0, 0))
        else:
            K.cilindro(sc, "tambor", 0.13, 0.16, K.mat("tambor", (0.6, 0.2, 0.1), 0.5), (0, -0.2, 0.5), (R(80), 0, 0))
            K.cilindro(sc, "parche", 0.125, 0.165, K.mat("parche", (0.92, 0.88, 0.76), 0.7), (0, -0.2, 0.5), (R(80), 0, 0))
    else:
        K.esfera(sc, "pelo", 0.135, pelo, (0, 0.03, 0.89), (1.02, 1.0, 0.8)); K.esfera(sc, "capucha", 0.16, ropa, (0, 0.06, 0.8), (1.1, 0.9, 0.7))
    for sx in (-1, 1):
        if cansado:
            K.caja(sc, f"ojo{sx}", (0.035, 0.005, 0.008), K.mat("ojo", (0.02, 0.02, 0.02), 0.1), (sx * 0.045, -0.125, 0.87), bisel=0.0)
        else:
            K.esfera(sc, f"ojo{sx}", 0.016, K.mat("ojo", (0.02, 0.02, 0.02), 0.1), (sx * 0.045, -0.12, 0.87))
        K.esfera(sc, f"mejilla{sx}", 0.025, K.mat("mej", (0.95, 0.5, 0.45), 0.6), (sx * 0.075, -0.11, 0.82), (1, 0.4, 0.7))
    K.esfera(sc, "boca", 0.022, K.mat("boca", (0.5, 0.1, 0.1), 0.5), (0, -0.125, 0.8), (1.2, 0.4, 0.8 if paso else 0.3))
    if cansado:                        # tumbado, agotado
        for o in set(sc.objects) - antes:
            if o.parent is None: o.parent = root
        root.rotation_euler = (0, R(-90), 0); root.location = (0.15, 0, 0.13)
    sombra()
    if cansado:
        foto((0.0, -2.8, 0.25), (-0.45, 0, 0.15), 50, (1000, 500), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.2, rot=140)
    else:
        foto((0.25, -2.6, 0.62), (0, 0, 0.55), 50, (700, 1000), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.2, rot=140)
    PUNTOS.update(ancla=(0, 0, 0), cabeza=(0, 0, 1.0))
elif SP == "cronica":                  # crónica de 1518: libro abierto, pergamino con letra gótica y capitular roja
    perg = K.mat("perg", (0.88, 0.8, 0.62), 0.8); tapa = K.mat("tapa_c", (0.35, 0.12, 0.06), 0.6)
    for sx in (-1, 1):
        K.caja(sc, f"tapa{sx}", (0.3, 0.42, 0.02), tapa, (sx * 0.155, 0, 0.01), (0, R(sx * -6), 0), bisel=0.005)
        K.caja(sc, f"hoja{sx}", (0.28, 0.4, 0.03), perg, (sx * 0.145, 0, 0.035), (0, R(sx * -6), 0), bisel=0.01)
        for k in range(11):
            K.caja(sc, f"linea{sx}{k}", (0.22 - 0.04 * (k % 3 == 2), 0.008, 0.002), K.mat("tinta", (0.08, 0.06, 0.05), 0.6), (sx * 0.145, -0.16 + k * 0.03, 0.06 + 0.012 * (sx > 0) * 0), (0, R(sx * -6), 0), bisel=0.0)
    K.caja(sc, "capitular", (0.05, 0.05, 0.003), K.mat("capit", (0.7, 0.08, 0.06), 0.5), (-0.23, 0.13, 0.055), (0, R(6), 0), bisel=0.0)
    sombra(); foto((0, -0.7, 0.75), (0, 0.02, 0.03), 50, (600, 460), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP in ("caballo", "rival"):       # caballo de carreras de perfil con jinete (a/b: galope · c: jinete desplomado · d: sin jinete, quieto)
    rival = SP == "rival"
    pelo = K.mat(f"pelo_{SP}", (0.32, 0.17, 0.08) if not rival else (0.12, 0.08, 0.06), 0.55, sheen=0.4)
    crin = K.mat("crin", (0.05, 0.03, 0.02), 0.6)
    seda = K.mat(f"seda_{SP}", (0.75, 0.08, 0.1) if not rival else (0.1, 0.25, 0.65), 0.4, sheen=0.3)
    seda2 = K.mat(f"seda2_{SP}", (0.95, 0.95, 0.92), 0.4)
    piel = K.mat("piel_j", (0.85, 0.63, 0.5), 0.5)
    K.esfera(sc, "cuerpo_c", 0.5, pelo, (0, 0, 1.15), (1.45, 0.55, 0.58))
    estira = {"a": 1.0, "b": -1.0}.get(PO, 0.0)
    K.cilindro(sc, "cuello_c", 0.16, 0.75, pelo, (0.72, 0, 1.55), (0, R(38 - 8 * estira), 0))
    K.esfera(sc, "cabeza_c", 0.17, pelo, (1.0, 0, 1.82 - 0.04 * estira), (1.6, 0.6, 0.7)); bpy.context.object.rotation_euler = (0, R(35), 0)
    K.esfera(sc, "morro", 0.1, pelo, (1.2, 0, 1.68 - 0.04 * estira), (1.2, 0.8, 0.9))
    for sy in (-1, 1):
        bpy.ops.mesh.primitive_cone_add(radius1=0.04, depth=0.14, location=(0.9, sy * 0.06, 2.02)); bpy.context.object.data.materials.append(pelo)
        K.esfera(sc, f"ojo_c{sy}", 0.022, K.mat("ojo_c", (0.02, 0.02, 0.02), 0.1), (1.04, sy * 0.1, 1.88))
    for k in range(6):
        K.esfera(sc, f"crin{k}", 0.06, crin, (0.55 + k * 0.07, 0.02, 1.62 + k * 0.07), (1.2, 0.5, 1.0))
    bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0)); cu = bpy.context.object; p_ = cu.data.splines[0].bezier_points
    p_[0].co = (-0.7, 0, 1.3); p_[0].handle_left = (-0.6, 0, 1.35); p_[0].handle_right = (-0.9, 0, 1.3)
    p_[1].co = (-1.05, 0, 0.9 + 0.15 * abs(estira)); p_[1].handle_left = (-1.0, 0, 1.1); p_[1].handle_right = (-1.1, 0, 0.8)
    cu.data.bevel_depth = 0.05; cu.data.materials.append(crin)
    # patas: galope (a: estiradas · b: recogidas) o de pie
    patas = {"a": ((0.55, 45), (0.45, 30), (-0.55, -40), (-0.45, -25)), "b": ((0.5, -20), (0.42, -35), (-0.5, 25), (-0.42, 40))}.get(PO, ((0.5, 0), (0.5, 0), (-0.5, 0), (-0.5, 0)))
    for k, (x, ang) in enumerate(patas):
        y = -0.15 if k % 2 == 0 else 0.15
        a_ = R(ang); L = 0.85
        cx = x + math.sin(a_) * L / 2; cz = 0.95 - math.cos(a_) * L / 2
        K.cilindro(sc, f"pata{k}", 0.055, L, pelo, (cx, y, cz), (0, a_, 0))
        K.esfera(sc, f"casco{k}", 0.06, K.mat("casco", (0.1, 0.08, 0.06), 0.5), (x + math.sin(a_) * L, y, 0.95 - math.cos(a_) * L), (1.1, 1, 0.7))
    K.caja(sc, "silla", (0.45, 0.62, 0.06), K.mat("silla", (0.3, 0.15, 0.05), 0.5), (0.05, 0, 1.47), bisel=0.02)
    K.caja(sc, "manta", (0.5, 0.64, 0.25), seda2, (0.05, 0, 1.38), bisel=0.02)
    if PO in ("a", "b", "c", "e"):     # jinete
        caido = PO == "c"
        jin = bpy.data.objects.new("jinete", None); sc.collection.objects.link(jin); antes = set(sc.objects)
        K.esfera(sc, "torso_j", 0.16, seda, (0.05, 0, 0.32), (1.3, 0.85, 0.75)); bpy.context.object.rotation_euler = (0, R(-30), 0)
        for sy in (-1, 1):
            K.cilindro(sc, f"muslo{sy}", 0.05, 0.3, seda2, (0.05, sy * 0.15, 0.12), (0, R(60), 0))
            K.cilindro(sc, f"brazo_j{sy}", 0.04, 0.32, seda, (0.3, sy * 0.13, 0.32), (0, R(70 if not caido else 160), 0))
        K.esfera(sc, "cabeza_j", 0.11, piel, (0.32, 0, 0.5) if not caido else (0.32, 0, 0.32))
        K.esfera(sc, "gorra_j", 0.12, seda, (0.31, 0, 0.55) if not caido else (0.36, 0, 0.37), (1.05, 1.05, 0.8))
        K.caja(sc, "visera_j", (0.12, 0.16, 0.02), seda, (0.44, 0, 0.5) if not caido else (0.47, 0, 0.32), bisel=0.01)
        for sy in (-1, 1):
            if caido:
                K.caja(sc, f"ojo_j{sy}", (0.004, 0.03, 0.006), K.mat("ojo_j", (0.02, 0.02, 0.02), 0.1), (0.43, sy * 0.04, 0.32), bisel=0.0)
            else:
                K.esfera(sc, f"ojo_j{sy}", 0.014, K.mat("ojo_j", (0.02, 0.02, 0.02), 0.1), (0.42, sy * 0.04, 0.5))
        for o in set(sc.objects) - antes:
            if o.parent is None: o.parent = jin
        jin.location = (0.05, 0, 1.5)
        if caido: jin.rotation_euler = (0, R(25), 0)
    sombra(); foto((0.1, -7.5, 1.2), (0.1, 0, 1.15), 50, (900, 760), fuerza=1.3)
    PUNTOS.update(ancla=(0, 0, 0), jinete=(0.4, 0, 2.05), cabeza=(1.1, 0, 1.8))
elif SP == "jockey":                   # el jinete en el suelo (tras caer), ojos cerrados
    seda = K.mat("seda_caballo", (0.75, 0.08, 0.1), 0.4, sheen=0.3); seda2 = K.mat("seda2", (0.95, 0.95, 0.92), 0.4)
    piel = K.mat("piel_j", (0.85, 0.63, 0.5), 0.5)
    K.esfera(sc, "torso_j", 0.16, seda, (0, 0, 0.12), (1.4, 0.85, 0.6))
    for sy in (-1, 1):
        K.cilindro(sc, f"pierna_j{sy}", 0.05, 0.4, seda2, (-0.38, sy * 0.08, 0.06), (0, R(90), 0))
        K.esfera(sc, f"bota{sy}", 0.06, K.mat("bota", (0.05, 0.03, 0.02), 0.3), (-0.6, sy * 0.08, 0.07), (1.4, 0.8, 0.8))
        K.cilindro(sc, f"brazo_j{sy}", 0.04, 0.3, seda, (0.05, sy * 0.2, 0.08), (R(90), 0, R(20 * sy)))
    K.esfera(sc, "cabeza_j", 0.11, piel, (0.3, 0, 0.12)); K.esfera(sc, "gorra_j", 0.12, seda, (0.33, 0, 0.17), (1.05, 1.05, 0.8))
    for sy in (-1, 1): K.caja(sc, f"ojo_j{sy}", (0.03, 0.004, 0.006), K.mat("ojo_j", (0.02, 0.02, 0.02), 0.1), (0.3 + sy * 0.035, -0.105, 0.14), bisel=0.0)
    sombra(); foto((0.0, -2.2, 0.5), (0.0, 0, 0.1), 50, (700, 360), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "valla":                    # valla de carreras de obstáculos: seto con barras blancas
    seto = K.mat("seto_v", (0.12, 0.25, 0.06), 0.9)
    for k in range(9): K.esfera(sc, f"seto{k}", 0.2, seto, (-0.8 + k * 0.2, 0, 0.45), (1.0, 1.4, 1.3))
    K.caja(sc, "base_v", (1.9, 0.5, 0.2), K.mat("base_v", (0.25, 0.18, 0.1), 0.7), (0, 0, 0.1), bisel=0.02)
    bl = K.mat("barra_v", (0.95, 0.95, 0.95), 0.4)
    for k, z in enumerate((0.25, 0.55)): K.caja(sc, f"barra{k}", (2.0, 0.06, 0.07), bl, (0, -0.3, z), bisel=0.01)
    for x in (-0.95, 0.95): K.caja(sc, f"poste{x}", (0.07, 0.07, 0.75), bl, (x, -0.3, 0.37), bisel=0.01)
    sombra(); foto((0.6, -5.0, 0.8), (0, 0, 0.4), 50, (700, 380), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "aureola":                  # aureola dorada brillante
    m = K.mat("aureola", (1, 0.85, 0.4), 0.2); m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1, 0.85, 0.4, 1)
    m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3.0
    bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.015, location=(0, 0, 0), rotation=(R(70), 0, 0)); bpy.context.object.data.materials.append(m)
    foto((0, -1.0, 0.05), (0, 0, 0), 50, (300, 200), fuerza=1.0)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "wombat":                   # wómbat de perfil (a/b: anda · c: de frente, sentado, mira)
    pelo = K.mat("pelo_w", (0.2, 0.14, 0.09), 0.95, sheen=0.35)
    nariz = K.mat("nariz_w", (0.08, 0.06, 0.06), 0.3)
    if PO == "c":
        K.esfera(sc, "cuerpo_w", 0.32, pelo, (0, 0, 0.3), (1.0, 0.9, 0.95))
        K.esfera(sc, "cabeza_w", 0.2, pelo, (0, -0.2, 0.55), (1.15, 0.95, 0.9))
        K.esfera(sc, "nariz_w", 0.07, nariz, (0, -0.37, 0.52), (1.3, 0.7, 0.8))
        for sx in (-1, 1):
            K.esfera(sc, f"oreja_w{sx}", 0.06, pelo, (sx * 0.14, -0.15, 0.72), (0.8, 0.5, 1.0))
            K.esfera(sc, f"ojo_w{sx}", 0.025, K.mat("ojo_w", (0.02, 0.02, 0.02), 0.1), (sx * 0.09, -0.35, 0.6))
            K.esfera(sc, f"pata_w{sx}", 0.08, pelo, (sx * 0.16, -0.25, 0.06), (1, 1.4, 0.6))
        sombra(); foto((0, -2.6, 0.45), (0, 0, 0.38), 50, (520, 520), fuerza=1.3)
    else:
        K.esfera(sc, "cuerpo_w", 0.32, pelo, (0, 0, 0.3), (1.4, 0.85, 0.85))
        K.esfera(sc, "cabeza_w", 0.2, pelo, (0.45, 0, 0.36), (1.1, 0.95, 0.9))
        K.esfera(sc, "nariz_w", 0.075, nariz, (0.63, 0, 0.34), (0.8, 1.2, 0.9))
        K.esfera(sc, "oreja_w", 0.06, pelo, (0.4, 0, 0.55), (0.8, 0.5, 1.0))
        K.esfera(sc, "ojo_w", 0.024, K.mat("ojo_w", (0.02, 0.02, 0.02), 0.1), (0.56, -0.13, 0.42))
        paso = 0.08 if PO == "a" else -0.08
        for k, (x, y) in enumerate(((0.3, -0.15), (0.3, 0.15), (-0.3, -0.15), (-0.3, 0.15))):
            sw = paso * (1 if k in (0, 3) else -1)
            K.esfera(sc, f"pata_w{k}", 0.075, pelo, (x + sw, y, 0.07), (1.1, 1, 1.2))
        sombra(); foto((0.1, -3.0, 0.35), (0.1, 0, 0.3), 50, (640, 420), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "cubos":                    # caquitas cúbicas (a: montoncito sobre una roca · b: una sola · c: sobre un tronco)
    caca = C.pbr("caca_w", "rock_boulder_dry", escala=6.0, tinte=(0.3, 0.2, 0.12), bump=0.4)
    def cubo(n, x, y, z, r=0.0):
        K.caja(sc, n, (0.075, 0.075, 0.068), caca, (x, y, z + 0.034), (0, 0, R(r)), bisel=0.012)
    if PO == "a":
        K.esfera(sc, "roca_w", 0.2, C.pbr("roca_w", "rock_boulder_dry", escala=1.5, tinte=(0.6, 0.45, 0.35)), (0, 0, 0.1), (1.3, 1.0, 0.65))
        for k, (x, y, z, r) in enumerate(((0, 0, 0.225, 10), (0.085, 0.01, 0.22, -15), (-0.085, -0.01, 0.22, 25), (0.03, 0.0, 0.29, -5), (0.0, 0.08, 0.22, 40))):
            cubo(f"c{k}", x, y, z, r)
        sombra(); foto((0, -1.3, 0.4), (0, 0, 0.2), 50, (520, 360), fuerza=1.3)
    elif PO == "c":
        mad = C.pbr("tronco_w", "rock_boulder_dry", escala=3.0, tinte=(0.55, 0.45, 0.35), bump=0.8)
        K.cilindro(sc, "tronco_w", 0.14, 1.1, mad, (0, 0, 0.14), (0, R(90), 0))
        for k, (x, r) in enumerate(((0, 10), (0.09, -20), (-0.09, 30))): cubo(f"c{k}", x, 0, 0.275, r)
        sombra(); foto((0, -1.8, 0.4), (0, 0, 0.18), 50, (640, 300), fuerza=1.3)
    else:
        cubo("c0", 0, 0, 0, 15)
        sombra(); foto((0.12, -0.35, 0.12), (0, 0, 0.022), 50, (300, 260), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "fabrica":                  # fábrica de ladrillo con chimenea (para el «no, no es una fábrica»)
    lad = C.pbr("lad_f", "castle_brick_07", escala=1.0, tinte=(0.8, 0.45, 0.35))
    K.caja(sc, "nave", (1.6, 0.8, 0.8), lad, (0, 0, 0.4), bisel=0.01)
    for k in range(3):
        bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.3, depth=0.8, location=(-0.53 + k * 0.53, 0, 0.88), rotation=(R(90), 0, R(90)))
        bpy.context.object.scale = (1, 1, 1); bpy.context.object.data.materials.append(K.mat("tejado_f", (0.25, 0.25, 0.28), 0.5))
    K.cilindro(sc, "chimenea_f", 0.1, 1.4, lad, (0.6, 0.2, 1.1))
    for k in range(4): K.caja(sc, f"vent_f{k}", (0.22, 0.02, 0.25), K.mat("vent_f", (0.1, 0.12, 0.15), 0.1), (-0.6 + k * 0.4, -0.4, 0.4), bisel=0.0)
    sombra(); foto((0.6, -5.0, 1.1), (0, 0, 0.8), 50, (640, 560), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "intestino":                # tramo de intestino (tubo rosado en zigzag) con un cubo saliendo
    tubo = K.mat("intest", (0.85, 0.45, 0.45), 0.35, sheen=0.3)
    bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0)); cu = bpy.context.object; sp_ = cu.data.splines[0]
    sp_.bezier_points.add(3)
    for k, (x, z) in enumerate(((-0.6, 0.6), (-0.2, 0.2), (0.2, 0.6), (0.6, 0.2), (0.9, 0.35))[:4]):
        pt = sp_.bezier_points[k]; pt.co = (x, 0, z); pt.handle_left_type = pt.handle_right_type = "AUTO"
    sp_.bezier_points[3].co = (0.75, 0, 0.3)
    cu.data.bevel_depth = 0.09; cu.data.bevel_resolution = 6; cu.data.materials.append(tubo)
    sombra(); foto((0.05, -3.5, 0.4), (0.05, 0, 0.4), 50, (700, 400), fuerza=1.3)
    PUNTOS.update(ancla=(0, 0, 0), salida=(0.75, 0, 0.3))
elif SP == "pulpo":                    # pulpo (a/b: brazos ondulando · c: pálido, otro color · d: un solo brazo que toca)
    col = {"c": (0.85, 0.78, 0.7), "d": (0.7, 0.18, 0.1)}.get(PO, (0.7, 0.18, 0.1))
    piel = K.mat(f"piel_p{PO}", col, 0.35, sheen=0.3)
    vent = K.mat("ventosa", (0.95, 0.85, 0.75), 0.5)
    fase = 0.0 if PO in ("a", "c") else 1.2
    def brazo(n, ang, largo=1.1, ondas=1.0, z0=0.25):
        bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0)); cu = bpy.context.object; spl = cu.data.splines[0]
        spl.bezier_points.add(3); dx, dy = math.cos(ang), math.sin(ang)
        for k in range(5):
            u = k / 4; r = 0.15 + u * largo
            w = 0.18 * math.sin(u * 3.2 * ondas + fase + ang * 2)
            pt = spl.bezier_points[k]; pt.co = (dx * r - dy * w, dy * r + dx * w, z0 * (1 - u) + 0.05 * math.sin(u * 5 + fase) + 0.04)
            pt.handle_left_type = pt.handle_right_type = "AUTO"
        cu.data.bevel_depth = 0.07; cu.data.bevel_resolution = 4; cu.data.materials.append(piel)
        cu.data.splines[0].bezier_points[4].radius = 0.15; cu.data.splines[0].bezier_points[0].radius = 1.0
        for k in range(1, 5): cu.data.splines[0].bezier_points[k].radius = 1.0 - k * 0.2
        cu.name = n
    if PO == "d":
        brazo("brazo_solo", R(10), 1.6, 1.4, 0.1)
        foto((0.8, -3.2, 0.6), (0.8, 0, 0.1), 50, (800, 400), fuerza=1.3)
    else:
        for k in range(8): brazo(f"brazo{k}", R(-90 + (k - 3.5) * 24), 1.0 + 0.1 * (k % 2))
        K.esfera(sc, "manto", 0.38, piel, (0, 0.05, 0.75), (0.9, 0.95, 1.25))
        K.esfera(sc, "cabeza_p", 0.27, piel, (0, -0.05, 0.38), (1.15, 1.0, 0.85))
        for sx in (-1, 1):
            K.esfera(sc, f"ojo_p{sx}", 0.07, K.mat("ojo_pb", (0.95, 0.9, 0.7), 0.3), (sx * 0.16, -0.25, 0.48))
            K.caja(sc, f"pupila{sx}", (0.07, 0.02, 0.025), K.mat("pupila", (0.02, 0.02, 0.02), 0.1), (sx * 0.16, -0.315, 0.48), bisel=0.008)
        for k in range(10):
            K.esfera(sc, f"mota{k}", 0.03, K.mat(f"mota{PO}", tuple(c * 0.7 for c in col), 0.4), (random.uniform(-0.25, 0.25), -0.28 + random.uniform(0, 0.1), random.uniform(0.6, 1.1)))
        foto((0, -4.2, 0.9), (0, 0, 0.55), 50, (700, 700), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "corazon":                  # corazón (de dibujo, con volumen) azulado
    m = K.mat(f"corazon{PO}", (0.15, 0.3, 0.75) if PO != "r" else (0.75, 0.1, 0.12), 0.3, sheen=0.3)
    for sx in (-1, 1): K.esfera(sc, f"lobulo{sx}", 0.165, m, (sx * 0.14, 0, 0.46), (1, 0.62, 1))
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.3, depth=0.5, location=(0, 0, 0.22), rotation=(R(180), 0, 0)); c_ = bpy.context.object
    c_.scale = (1.0, 0.6, 1); c_.data.materials.append(m)
    for pol in c_.data.polygons: pol.use_smooth = True
    bpy.ops.object.select_all(action="SELECT"); bpy.context.view_layer.objects.active = c_
    foto((0, -2.6, 0.32), (0, 0, 0.3), 50, (360, 340), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "gota":                     # gota de sangre azul
    m = K.mat("gota_a", (0.05, 0.25, 0.85), 0.05); m.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.3
    K.esfera(sc, "gota", 0.2, m, (0, 0, 0.2))
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.17, depth=0.3, location=(0, 0, 0.42)); bpy.context.object.data.materials.append(m)
    foto((0, -2.0, 0.3), (0, 0, 0.3), 50, (300, 380), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP in ("cobre", "hierro"):        # lingote de cobre / de hierro
    m = K.mat(SP, (0.85, 0.45, 0.25) if SP == "cobre" else (0.45, 0.45, 0.48), 0.25, metal=1.0)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.35, radius2=0.25, depth=0.16, location=(0, 0, 0.08), rotation=(0, 0, R(45))); o = bpy.context.object
    o.scale = (1.6, 0.8, 1); o.data.materials.append(m)
    sombra(); foto((0.4, -2.2, 0.8), (0, 0, 0.05), 50, (460, 300), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "cerebro":                  # cerebrito rosa (pequeño)
    m = K.mat("cerebro", (0.9, 0.55, 0.6), 0.4)
    for k in range(16):
        a_ = k * 0.39; K.esfera(sc, f"giro{k}", 0.08, m, (0.18 * math.cos(a_), 0.1 * math.sin(a_), 0.15 + 0.05 * math.sin(a_ * 2)))
    K.esfera(sc, "nucleo", 0.17, m, (0, 0, 0.15), (1.2, 0.8, 0.8))
    foto((0, -1.6, 0.2), (0, 0, 0.15), 50, (360, 280), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "pollo":                    # Mike, el pollo sin cabeza (a/b: andando · c: picoteando al aire · d: de frente). Sin sangre:
    pl = K.mat("pluma_p", (0.95, 0.93, 0.88), 0.8, sheen=0.5)     # el cuello acaba en una venda blanca con una tirita
    pata = K.mat("pata_p", (0.95, 0.65, 0.15), 0.5)
    inc = {"a": 0, "b": 0, "c": 25, "d": 0}[PO]
    K.esfera(sc, "cuerpo_p", 0.22, pl, (0, 0, 0.42), (1.3, 0.95, 1.0))
    K.esfera(sc, "cola_p", 0.12, pl, (-0.27, 0, 0.6), (0.7, 0.4, 1.2))
    for sy in (-1, 1): K.esfera(sc, f"ala_p{sy}", 0.13, K.mat("ala_p", (0.88, 0.85, 0.8), 0.8, sheen=0.5), (0.0, sy * 0.2, 0.45), (1.4, 0.35, 0.8))
    cx, cz = 0.2 + 0.08 * math.sin(R(inc)), 0.66
    K.cilindro(sc, "cuello_p", 0.07, 0.24, pl, (cx, 0, cz), (0, R(20 + inc), 0))
    vx, vz = cx + 0.11 * math.sin(R(20 + inc)), cz + 0.11 * math.cos(R(20 + inc))
    K.cilindro(sc, "venda_p", 0.078, 0.07, K.mat("venda", (0.98, 0.98, 0.96), 0.6), (vx, 0, vz), (0, R(20 + inc), 0))
    K.caja(sc, "tirita_p", (0.05, 0.19, 0.012), K.mat("tirita", (0.9, 0.7, 0.55), 0.5), (vx + 0.036 * math.sin(R(20 + inc)), 0, vz + 0.036 * math.cos(R(20 + inc))), (0, R(20 + inc), 0), bisel=0.004)
    paso = {"a": 25, "b": -25, "c": 0, "d": 0}[PO]
    for k, sy in enumerate((-1, 1)):
        a_ = R(paso * sy)
        K.cilindro(sc, f"pata_p{sy}", 0.018, 0.24, pata, (0.02 + 0.1 * math.sin(a_), sy * 0.08, 0.14), (0, a_, 0))
        K.caja(sc, f"pie_p{sy}", (0.12, 0.06, 0.015), pata, (0.06 + 0.2 * math.sin(a_), sy * 0.08, 0.02), bisel=0.005)
    sombra()
    if PO == "d": foto((1.6, -0.1, 0.5), (0, 0, 0.42), 50, (360, 380), fuerza=1.2)
    else: foto((0, -2.0, 0.5), (0, 0, 0.42), 50, (420, 400), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "tocon":                    # tocón con el hacha clavada
    K.cilindro(sc, "tocon", 0.3, 0.45, C.pbr("tocon", "wood_table_001", escala=1.0, tinte=(0.9, 0.72, 0.5)), (0, 0, 0.225))
    K.cilindro(sc, "anillos", 0.29, 0.01, K.mat("anillos", (0.75, 0.6, 0.42), 0.7), (0, 0, 0.455))
    K.caja(sc, "mango", (0.05, 0.04, 0.6), K.mat("mango", (0.55, 0.38, 0.2), 0.6), (0.12, 0, 0.72), (0, R(25), 0), bisel=0.01)
    K.caja(sc, "hoja_h", (0.2, 0.025, 0.14), K.mat("hoja_h", (0.6, 0.6, 0.62), 0.25, metal=1.0), (0.0, 0, 0.47), (0, R(25), 0), bisel=0.01)
    sombra(); foto((0.3, -2.0, 0.7), (0, 0, 0.4), 50, (360, 420), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "cuentagotas":              # cuentagotas de cristal con perilla roja
    vid = K.mat("vidrio_cg", (0.85, 0.92, 0.95), 0.05); vid.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.6
    K.cilindro(sc, "tubo_cg", 0.025, 0.3, vid, (0, 0, 0.2)); K.esfera(sc, "pera_cg", 0.045, K.mat("pera_cg", (0.75, 0.08, 0.06), 0.4), (0, 0, 0.38), (1, 1, 1.4))
    K.cilindro(sc, "punta_cg", 0.01, 0.08, vid, (0, 0, 0.02)); K.cilindro(sc, "liquido", 0.02, 0.15, K.mat("liq_cg", (0.85, 0.75, 0.45), 0.2), (0, 0, 0.12))
    foto((0, -1.2, 0.2), (0, 0, 0.2), 50, (200, 420), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "transatlantico":           # transatlántico de cuatro chimeneas (a: navegando · b: hundiéndose de proa · c: luces de noche)
    casco = K.mat("casco_t", (0.03, 0.03, 0.035), 0.4); rojo = K.mat("fondo_t", (0.45, 0.06, 0.04), 0.5)
    blanco = K.mat("super_t", (0.92, 0.9, 0.85), 0.5); ocre = K.mat("chim_t", (0.85, 0.6, 0.25), 0.5); neg = K.mat("chim_n", (0.02, 0.02, 0.02), 0.5)
    root = bpy.data.objects.new("raiz_t", None); sc.collection.objects.link(root); antes = set(sc.objects)
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0.45)); h = bpy.context.object; h.scale = (2.6, 0.3, 0.3); h.data.materials.append(casco)
    bpy.ops.object.modifier_add(type="BEVEL"); h.modifiers[0].width = 0.08; h.modifiers[0].segments = 3
    K.caja(sc, "proa_t", (0.6, 0.6, 0.6), casco, (2.75, 0, 0.45), (0, 0, R(45)), bisel=0.04)
    K.caja(sc, "linea_r", (5.4, 0.61, 0.12), rojo, (0, 0, 0.2), bisel=0.01)
    K.caja(sc, "cubierta1", (4.4, 0.5, 0.22), blanco, (-0.1, 0, 0.86), bisel=0.02)
    K.caja(sc, "cubierta2", (3.4, 0.42, 0.18), blanco, (-0.2, 0, 1.06), bisel=0.02)
    K.caja(sc, "puente", (0.5, 0.44, 0.2), blanco, (1.25, 0, 1.25), bisel=0.02)
    luz = K.mat("ojo_buey", (1.0, 0.85, 0.5), 0.3)
    if PO == "c":
        luz.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1, 0.8, 0.45, 1); luz.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6.0
    for k in range(26):
        K.esfera(sc, f"ojo{k}", 0.025, luz, (-2.3 + k * 0.18, -0.305, 0.55)); K.esfera(sc, f"ojoc{k}", 0.022, luz, (-2.1 + k * 0.16, -0.255, 0.88))
    for k in range(4):
        x = 0.75 - k * 0.62
        K.cilindro(sc, f"chim{k}", 0.13, 0.6, ocre, (x, 0, 1.45), (0, R(-8), 0)); K.cilindro(sc, f"chimn{k}", 0.135, 0.1, neg, (x - 0.04, 0, 1.73), (0, R(-8), 0))
    for x in (1.7, -1.9): K.cilindro(sc, f"mastil{x}", 0.015, 1.4, K.mat("mastil", (0.3, 0.25, 0.2), 0.5), (x, 0, 1.5))
    for o in set(sc.objects) - antes:
        if o.parent is None: o.parent = root
    if PO == "b": root.rotation_euler = (0, R(14), 0); root.location = (0, 0, -0.55)
    foto((0, -9.0, 0.7), (0, 0, 0.8), 50, (900, 380), fuerza=1.3 if PO != "c" else 0.5)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "buque":                    # buque de guerra gris (crucero HMS Hawke) con torretas
    gris = K.mat("gris_b", (0.16, 0.18, 0.2), 0.5)
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0.3)); h = bpy.context.object; h.scale = (1.8, 0.22, 0.22); h.data.materials.append(gris)
    K.caja(sc, "espolon", (0.45, 0.44, 0.44), gris, (1.9, 0, 0.3), (0, 0, R(45)), bisel=0.03)
    K.caja(sc, "puente_b", (0.6, 0.3, 0.35), gris, (0.5, 0, 0.7), bisel=0.02)
    for k, x in enumerate((1.1, -1.1)):
        K.cilindro(sc, f"torreta{k}", 0.16, 0.15, gris, (x, 0, 0.6)); K.cilindro(sc, f"canon{k}", 0.03, 0.5, gris, (x + 0.25 * (1 if x > 0 else -1), 0, 0.62), (0, R(90), 0))
    for k in range(2): K.cilindro(sc, f"chim_b{k}", 0.09, 0.5, K.mat("chim_b", (0.2, 0.2, 0.2), 0.5), (-0.1 - k * 0.35, 0, 0.85))
    foto((0, -7.0, 0.5), (0, 0, 0.5), 50, (700, 300), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "iceberg":                  # iceberg facetado, blanco azulado
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1.0, location=(0, 0, 0.5)); ib = bpy.context.object
    for v in ib.data.vertices: v.co *= random.uniform(0.75, 1.15)
    ib.scale = (1.3, 0.9, 1.25); ib.data.materials.append(K.mat("hielo", (0.82, 0.92, 1.0), 0.15))
    foto((0, -6.0, 0.8), (0, 0, 0.8), 50, (520, 480), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "lancha":                   # bote salvavidas de madera blanca
    m = K.mat("bote", (0.92, 0.9, 0.85), 0.5)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(0, 0, 0.42)); b = bpy.context.object; b.scale = (0.9, 0.32, 0.42); b.data.materials.append(m)
    bpy.ops.mesh.primitive_cube_add(size=4, location=(0, 0, 2.44)); c_ = bpy.context.object
    mod = b.modifiers.new("corte", "BOOLEAN"); mod.object = c_; mod.operation = "DIFFERENCE"; bpy.context.view_layer.objects.active = b; bpy.ops.object.modifier_apply(modifier="corte"); bpy.data.objects.remove(c_)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.035, location=(0, 0, 0.44)); t_ = bpy.context.object; t_.scale = (0.9, 0.32, 1); t_.data.materials.append(K.mat("borda", (0.5, 0.33, 0.18), 0.6))
    for k in range(3): K.caja(sc, f"banco{k}", (0.08, 0.56, 0.03), K.mat("borda", (0.5, 0.33, 0.18), 0.6), (-0.5 + k * 0.5, 0, 0.36), bisel=0.005)
    foto((0.3, -3.0, 1.0), (0, 0, 0.22), 50, (520, 320), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "mina":                     # mina naval con púas
    m = K.mat("mina", (0.12, 0.12, 0.12), 0.35, metal=0.8)
    K.esfera(sc, "mina", 0.3, m, (0, 0, 0.35))
    for k in range(14):
        th = math.acos(1 - 2 * (k + 0.5) / 14); ph = k * 2.39996
        d = (math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th))
        K.cilindro(sc, f"pua{k}", 0.025, 0.14, m, (d[0] * 0.33, d[1] * 0.33, 0.35 + d[2] * 0.33), (math.acos(d[2]), 0, math.atan2(d[1], d[0]) + R(90)))
    K.cilindro(sc, "cadena", 0.01, 0.6, K.mat("cad", (0.3, 0.3, 0.3), 0.4, metal=1.0), (0, 0, -0.25))
    foto((0, -2.4, 0.4), (0, 0, 0.25), 50, (360, 460), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "camarera":                 # camarera/enfermera de 1911: vestido negro, delantal y cofia blancos (a: de pie · b: con chaleco salvavidas)
    piel = K.mat("piel_cm", (0.88, 0.7, 0.58), 0.5); negro = K.mat("vestido_cm", (0.05, 0.05, 0.07), 0.7); bl = K.mat("delantal_cm", (0.95, 0.95, 0.93), 0.7)
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=0.2, radius2=0.1, depth=0.6, location=(0, 0, 0.32)); bpy.context.object.data.materials.append(negro)
    K.caja(sc, "delantal", (0.18, 0.02, 0.42), bl, (0, -0.16, 0.32), (R(-10), 0, 0), bisel=0.01)
    K.cilindro(sc, "torso_cm", 0.1, 0.22, negro, (0, 0, 0.7))
    if PO == "b": K.cilindro(sc, "chaleco", 0.125, 0.2, K.mat("chaleco", (0.9, 0.45, 0.1), 0.7), (0, 0, 0.7))
    for sx in (-1, 1):
        K.cilindro(sc, f"brazo_cm{sx}", 0.028, 0.3, negro, (sx * 0.13, 0, 0.66), (0, R(sx * 12), 0)); K.esfera(sc, f"mano_cm{sx}", 0.03, piel, (sx * 0.16, 0, 0.5))
    K.esfera(sc, "cabeza_cm", 0.1, piel, (0, 0, 0.92)); K.esfera(sc, "pelo_cm", 0.104, K.mat("pelo_cm", (0.25, 0.14, 0.07), 0.6), (0, 0.02, 0.95), (1, 1, 0.9))
    K.esfera(sc, "mono_cm", 0.05, K.mat("pelo_cm", (0.25, 0.14, 0.07), 0.6), (0, 0.06, 1.03))
    K.caja(sc, "cofia", (0.17, 0.08, 0.04), bl, (0, -0.02, 1.02), (R(-20), 0, 0), bisel=0.01)
    for sx in (-1, 1): K.esfera(sc, f"ojo_cm{sx}", 0.012, K.mat("ojo_cm", (0.03, 0.02, 0.02), 0.2), (sx * 0.035, -0.094, 0.93))
    K.esfera(sc, "boca_cm", 0.01, K.mat("boca_cm", (0.7, 0.3, 0.3), 0.4), (0, -0.098, 0.88), (2, 1, 0.6))
    sombra(); foto((0, -2.4, 0.6), (0, 0, 0.55), 50, (300, 460), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "medusa":                   # medusa inmortal: campana translúcida con el centro rojo (a: abierta · b: contraída · c: encogida, vieja)
    gel = K.mat(f"gel{PO}", (0.85, 0.3, 0.55), 0.2); g = gel.node_tree.nodes["Principled BSDF"]
    g.inputs["Alpha"].default_value = 0.5; g.inputs["Emission Color"].default_value = (1.0, 0.35, 0.65, 1); g.inputs["Emission Strength"].default_value = 0.25
    nuc = K.mat("nucleo_m", (0.85, 0.1, 0.12), 0.3); n_ = nuc.node_tree.nodes["Principled BSDF"]; n_.inputs["Emission Color"].default_value = (1, 0.2, 0.2, 1); n_.inputs["Emission Strength"].default_value = 0.8
    ab = {"a": 1.0, "b": 0.8, "c": 0.55}[PO]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(0, 0, 0.9)); b = bpy.context.object; b.scale = (1.15 * ab, 1.15 * ab, 0.8 / ab ** 0.3)
    b.scale = (1.15 * ab, 1.15 * ab, 0.55 / ab ** 0.3); b.data.materials.clear(); b.data.materials.append(gel); b.active_material = gel
    for pol in b.data.polygons: pol.use_smooth = True
    K.esfera(sc, "estomago", 0.09 * ab, nuc, (0, 0, 0.95), (1, 1, 1.3))
    for k in range(4): K.esfera(sc, f"gonada{k}", 0.05 * ab, nuc, (0.12 * ab * math.cos(k * 1.57), 0.12 * ab * math.sin(k * 1.57), 0.92), (1.3, 0.6, 1.0))
    n = 24
    for k in range(n):
        a_ = k / n * 2 * math.pi; r = 0.33 * ab
        bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0)); cu = bpy.context.object; sp = cu.data.splines[0]; sp.bezier_points.add(2)
        for i in range(4):
            u = i / 3; pt = sp.bezier_points[i]
            pt.co = (math.cos(a_) * r * (1 - 0.2 * u) + 0.04 * math.sin(u * 6 + k), math.sin(a_) * r * (1 - 0.2 * u), 0.86 - u * (0.65 if PO != "c" else 0.35))
            pt.handle_left_type = pt.handle_right_type = "AUTO"
        cu.data.bevel_depth = 0.006; cu.data.materials.append(gel)
    foto((0, -3.0, 0.75), (0, 0, 0.65), 50, (440, 520), fuerza=1.0)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "polipo":                   # colonia de pólipos (la medusa «bebé») sobre una piedra
    K.esfera(sc, "piedra_p", 0.4, C.pbr("piedra_p", "rock_boulder_dry", escala=1.5, tinte=(0.45, 0.45, 0.42)), (0, 0, 0), (1.4, 1, 0.5))
    gel = K.mat("gel_p", (0.95, 0.75, 0.85), 0.2); g = gel.node_tree.nodes["Principled BSDF"]; g.inputs["Emission Color"].default_value = (1.0, 0.6, 0.8, 1); g.inputs["Emission Strength"].default_value = 0.5
    for k in range(7):
        x = -0.35 + k * 0.12; h = random.uniform(0.18, 0.32)
        K.cilindro(sc, f"tallo{k}", 0.012, h, gel, (x, 0, 0.18 + h / 2), (0, R(random.uniform(-12, 12)), 0))
        K.esfera(sc, f"cabeza_pp{k}", 0.035, gel, (x, 0, 0.2 + h), (1, 1, 1.2))
        for t in range(6):
            K.cilindro(sc, f"tent{k}{t}", 0.004, 0.06, gel, (x + 0.035 * math.cos(t), 0.035 * math.sin(t), 0.24 + h), (R(40) * math.sin(t), R(40) * math.cos(t), 0))
    foto((0, -2.0, 0.4), (0, 0, 0.25), 50, (480, 320), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "reloj_arena":              # reloj de arena de madera y cristal
    mad = K.mat("mad_r", (0.45, 0.28, 0.12), 0.5); vid = K.mat("vid_r", (0.9, 0.95, 1.0), 0.05); vid.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.8
    for z in (0.02, 0.62): K.cilindro(sc, f"tapa{z}", 0.2, 0.04, mad, (0, 0, z))
    for k in range(3): K.cilindro(sc, f"vara{k}", 0.012, 0.6, mad, (0.17 * math.cos(k * 2.09), 0.17 * math.sin(k * 2.09), 0.32))
    for z, sg in ((0.17, 1), (0.47, -1)):
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0.13, radius2=0.015, depth=0.28, location=(0, 0, z), rotation=(0 if sg > 0 else R(180), 0, 0)); bpy.context.object.data.materials.append(vid)
    arena = K.mat("arena_r", (0.9, 0.75, 0.45), 0.8)
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0.11, radius2=0.0, depth=0.12, location=(0, 0, 0.1)); bpy.context.object.data.materials.append(arena)
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0.05, radius2=0.0, depth=0.06, location=(0, 0, 0.36), rotation=(R(180), 0, 0)); bpy.context.object.data.materials.append(arena)
    sombra(); foto((0, -2.2, 0.4), (0, 0, 0.32), 50, (300, 420), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "reloj_pared":              # esfera de reloj grande, de latón, SIN agujas (las agujas se dibujan en 2D)
    lat = K.mat("laton_r", (0.85, 0.62, 0.25), 0.3, metal=1.0); esf = K.mat("esfera_r", (0.97, 0.95, 0.88), 0.4)
    K.cilindro(sc, "aro_r", 0.5, 0.08, lat, (0, 0, 0.5), (R(90), 0, 0), v=64); K.cilindro(sc, "esfera_r", 0.45, 0.09, esf, (0, -0.005, 0.5), (R(90), 0, 0), v=64)
    neg = K.mat("marcas_r", (0.05, 0.05, 0.05), 0.4)
    for k in range(12):
        a_ = k * math.pi / 6; L = 0.09 if k % 3 == 0 else 0.05
        K.caja(sc, f"marca{k}", (0.025 if k % 3 == 0 else 0.015, 0.01, L), neg, (0.37 * math.sin(a_), -0.055, 0.5 + 0.37 * math.cos(a_)), (0, -a_, 0), bisel=0.002)
    K.cilindro(sc, "eje_r", 0.025, 0.02, lat, (0, -0.06, 0.5), (R(90), 0, 0))
    foto((0, -3.0, 0.5), (0, 0, 0.5), 50, (440, 440), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0.5)
elif SP == "sultan":                   # sultán con túnica y turbante (a: de pie, brazos cruzados · b: corriendo · c: sentado en el trono)
    piel = K.mat("piel_s", (0.45, 0.3, 0.2), 0.5); tun = K.mat("tunica_s", (0.95, 0.93, 0.88), 0.7); fajin = K.mat("fajin_s", (0.75, 0.1, 0.1), 0.6)
    tur = K.mat("turbante_s", (0.85, 0.75, 0.35), 0.6); oro = K.mat("oro_s", (0.85, 0.62, 0.22), 0.3, metal=1.0)
    root = bpy.data.objects.new("raiz_s", None); sc.collection.objects.link(root); antes = set(sc.objects)
    if PO == "c":
        K.caja(sc, "trono_asiento", (0.5, 0.45, 0.12), oro, (0, 0.05, 0.4), bisel=0.02); K.caja(sc, "trono_resp", (0.5, 0.08, 0.8), K.mat("tercio", (0.6, 0.05, 0.08), 0.6), (0, 0.25, 0.8), bisel=0.03)
        K.caja(sc, "trono_marco", (0.56, 0.06, 0.9), oro, (0, 0.29, 0.82), bisel=0.03)
        for sx in (-1, 1): K.caja(sc, f"pata_t{sx}", (0.06, 0.06, 0.4), oro, (sx * 0.22, -0.12, 0.2), bisel=0.01)
        z0 = 0.46
        K.cilindro(sc, "muslos_s", 0.11, 0.3, tun, (0, -0.08, z0 + 0.06), (R(90), 0, 0)); K.cilindro(sc, "piernas_s", 0.1, 0.4, tun, (0, -0.25, 0.22))
    else:
        z0 = 0.0
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0.2, radius2=0.12, depth=0.8, location=(0, 0, 0.4)); bpy.context.object.data.materials.append(tun)
    K.cilindro(sc, "torso_s", 0.13, 0.35, tun, (0, 0, 0.92 if PO != "c" else z0 + 0.48))
    K.cilindro(sc, "fajin", 0.135, 0.06, fajin, (0, 0, 0.78 if PO != "c" else z0 + 0.34))
    zt = 1.1 if PO != "c" else z0 + 0.66
    K.esfera(sc, "cabeza_s", 0.11, piel, (0, 0, zt + 0.15)); K.esfera(sc, "barba_s", 0.07, K.mat("barba_s", (0.15, 0.12, 0.1), 0.6), (0, -0.07, zt + 0.08), (1.1, 0.8, 1.0))
    K.esfera(sc, "turbante", 0.13, tur, (0, 0.0, zt + 0.27), (1.1, 1.1, 0.75)); K.esfera(sc, "joya", 0.025, K.mat("joya", (0.1, 0.4, 0.8), 0.2), (0, -0.13, zt + 0.27))
    for sx in (-1, 1): K.esfera(sc, f"ojo_s{sx}", 0.012, K.mat("ojo_s", (0.03, 0.02, 0.02), 0.2), (sx * 0.04, -0.1, zt + 0.17))
    if PO == "a":
        K.cilindro(sc, "brazos_x", 0.04, 0.3, tun, (0, -0.13, zt - 0.12), (0, R(90), 0))
    elif PO == "b":
        for sx in (-1, 1): K.cilindro(sc, f"brazo_s{sx}", 0.035, 0.32, tun, (sx * 0.17, sx * 0.08, zt - 0.1), (R(sx * 50), 0, 0))
    else:
        for sx in (-1, 1): K.cilindro(sc, f"brazo_s{sx}", 0.035, 0.3, tun, (sx * 0.17, -0.06, zt - 0.12), (R(20), R(sx * 10), 0))
    for o in set(sc.objects) - antes:
        if o.parent is None: o.parent = root
    if PO == "b": root.rotation_euler = (0, R(-14), 0)
    sombra(); foto((0.8, -3.0, 0.7) if PO == "c" else (0, -3.0, 0.7), (0, 0, 0.65), 50, (360, 520), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "acorazado":                # crucero victoriano: casco negro con línea roja, superestructura blanca, chimeneas ocre, mástiles
    negro = K.mat("casco_v", (0.04, 0.04, 0.05), 0.5); rojo = K.mat("linea_v", (0.55, 0.06, 0.05), 0.6); blanco = K.mat("super_v", (0.92, 0.9, 0.85), 0.5)
    ocre = K.mat("chim_v", (0.8, 0.6, 0.3), 0.5); madera = K.mat("cub_v", (0.6, 0.45, 0.3), 0.7); gris = K.mat("canon_v", (0.25, 0.25, 0.27), 0.4, metal=0.6)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=1.0, depth=0.5, location=(0, 0, 0.25)); h = bpy.context.object; h.scale = (2.2, 0.32, 1); h.data.materials.append(negro)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=1.0, depth=0.08, location=(0, 0, 0.04)); r_ = bpy.context.object; r_.scale = (2.21, 0.325, 1); r_.data.materials.append(rojo)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=1.0, depth=0.02, location=(0, 0, 0.5)); c_ = bpy.context.object; c_.scale = (2.15, 0.3, 1); c_.data.materials.append(madera)
    K.caja(sc, "super1", (1.6, 0.36, 0.22), blanco, (0.1, 0, 0.62), bisel=0.02); K.caja(sc, "puente_v", (0.4, 0.4, 0.2), blanco, (0.75, 0, 0.83), bisel=0.02)
    for k in range(5): K.esfera(sc, f"ojo_buey{k}", 0.025, K.mat("buey", (0.9, 0.85, 0.6), 0.3), (-1.2 + k * 0.6, -0.33, 0.3))
    for k, x in enumerate((-0.15, 0.25)): K.cilindro(sc, f"chim_v{k}", 0.1, 0.65, ocre, (x, 0, 1.05)); K.cilindro(sc, f"chimt{k}", 0.105, 0.08, negro, (x, 0, 1.38))
    for k, x in enumerate((1.45, -1.45)):
        K.cilindro(sc, f"torre_v{k}", 0.17, 0.16, gris, (x, 0, 0.6)); K.cilindro(sc, f"canon_v{k}", 0.035, 0.6, gris, (x + 0.35 * (1 if x > 0 else -1), 0, 0.64), (0, R(90), 0))
    for k, x in enumerate((0.95, -0.75)): K.cilindro(sc, f"mastil_v{k}", 0.025, 1.6, madera, (x, 0, 1.3)); K.cilindro(sc, f"verga_v{k}", 0.015, 0.5, madera, (x, 0, 1.75), (R(90), 0, 0))
    K.caja(sc, "insignia", (0.3, 0.01, 0.18), K.mat("ens", (0.75, 0.1, 0.1), 0.6), (-0.9, 0, 2.0), bisel=0.0)
    foto((0, -8.0, 0.8), (0, 0, 0.8), 50, (760, 400), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "granjero":                 # granjero de 1922 con peto vaquero y sombrero (a: de pie · b: brazos arriba levantando · c: hipo, saltito y ojos como platos)
    piel = K.mat("piel_g", (0.95, 0.75, 0.62), 0.5); camisa = K.mat("camisa_g", (0.85, 0.82, 0.75), 0.8); peto = K.mat("peto_g", (0.2, 0.3, 0.55), 0.85, sheen=0.3)
    botas = K.mat("botas_g", (0.25, 0.15, 0.08), 0.5); paja = K.mat("paja_g", (0.85, 0.72, 0.4), 0.8)
    root = bpy.data.objects.new("raiz_g", None); sc.collection.objects.link(root); antes = set(sc.objects)
    z0 = 0.08 if PO == "c" else 0.0
    for sx in (-1, 1):
        K.cilindro(sc, f"pierna_g{sx}", 0.045, 0.36, peto, (sx * 0.07, 0, z0 + 0.2), (0, R(sx * 6 if PO == "c" else 0), 0)); K.esfera(sc, f"bota_g{sx}", 0.055, botas, (sx * 0.075, -0.02, z0 + 0.03), (0.9, 1.4, 0.6))
    K.cilindro(sc, "cuerpo_g", 0.15, 0.36, camisa, (0, 0, z0 + 0.55)); K.caja(sc, "peto_frente", (0.22, 0.02, 0.2), peto, (0, -0.15, z0 + 0.5), bisel=0.01)
    K.cilindro(sc, "cadera_g", 0.155, 0.12, peto, (0, 0, z0 + 0.42))
    for sx in (-1, 1): K.caja(sc, f"tirante{sx}", (0.03, 0.01, 0.2), peto, (sx * 0.07, -0.152, z0 + 0.66), bisel=0.003)
    for sx in (-1, 1):
        if PO == "b":
            K.cilindro(sc, f"brazo_g{sx}", 0.035, 0.32, camisa, (sx * 0.2, 0, z0 + 0.86), (0, R(sx * 15), 0)); K.esfera(sc, f"mano_g{sx}", 0.04, piel, (sx * 0.24, 0, z0 + 1.03))
        elif PO == "c":
            K.cilindro(sc, f"brazo_g{sx}", 0.035, 0.3, camisa, (sx * 0.24, 0, z0 + 0.66), (0, R(sx * 60), 0)); K.esfera(sc, f"mano_g{sx}", 0.04, piel, (sx * 0.36, 0, z0 + 0.74))
        else:
            K.cilindro(sc, f"brazo_g{sx}", 0.035, 0.3, camisa, (sx * 0.19, 0, z0 + 0.55), (0, R(sx * -8), 0)); K.esfera(sc, f"mano_g{sx}", 0.04, piel, (sx * 0.21, 0, z0 + 0.39))
    K.esfera(sc, "cabeza_g", 0.13, piel, (0, 0, z0 + 0.86), (1, 0.95, 1.05))
    K.cilindro(sc, "ala_g", 0.22, 0.015, paja, (0, 0, z0 + 0.96)); K.cilindro(sc, "copa_g", 0.12, 0.1, paja, (0, 0, z0 + 1.01)); K.cilindro(sc, "cinta_g", 0.122, 0.025, K.mat("cinta_g", (0.5, 0.1, 0.08), 0.6), (0, 0, 0.985 + z0))
    K.esfera(sc, "bigote_g", 0.05, K.mat("bigote_g", (0.35, 0.22, 0.12), 0.6), (0, -0.12, z0 + 0.82), (1.4, 0.4, 0.35))
    ojo = 0.024 if PO == "c" else 0.015
    for sx in (-1, 1):
        if PO == "c": K.esfera(sc, f"blanco_g{sx}", ojo + 0.012, K.mat("blanco_g", (1, 1, 1), 0.3), (sx * 0.045, -0.115, z0 + 0.88))
        K.esfera(sc, f"ojo_g{sx}", ojo * (0.6 if PO == "c" else 1), K.mat("ojo_g", (0.02, 0.02, 0.02), 0.1), (sx * 0.045, -0.127 if PO == "c" else -0.12, z0 + 0.88))
        K.esfera(sc, f"mej_g{sx}", 0.025, K.mat("mej_g", (0.95, 0.5, 0.45), 0.6), (sx * 0.08, -0.105, z0 + 0.83), (1, 0.4, 0.7))
    if PO == "c": K.esfera(sc, "boca_g", 0.022, K.mat("boca_g", (0.4, 0.05, 0.05), 0.5), (0, -0.125, z0 + 0.77), (0.8, 0.4, 1.0))
    for o in set(sc.objects) - antes:
        if o.parent is None: o.parent = root
    sombra(); foto((0.25, -2.6, 0.62), (0, 0, 0.56), 50, (700, 1000), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.2, rot=140)
    PUNTOS.update(ancla=(0, 0, 0), cabeza=(0, 0, 1.05), manos=(0, 0, 1.03))
elif SP == "cerdo":                    # cerdo rosa enorme
    rosa = K.mat("cerdo", (0.95, 0.6, 0.62), 0.6, sheen=0.3); osc = K.mat("cerdo_o", (0.7, 0.35, 0.4), 0.6)
    K.esfera(sc, "cuerpo_c", 0.4, rosa, (0, 0, 0.42), (1.35, 0.95, 0.9))
    K.esfera(sc, "cabeza_c", 0.24, rosa, (-0.55, 0, 0.5)); K.cilindro(sc, "hocico", 0.1, 0.08, osc, (-0.78, 0, 0.47), (0, R(90), 0))
    for sy in (-1, 1):
        K.esfera(sc, f"orificio{sy}", 0.02, K.mat("ori", (0.3, 0.1, 0.12), 0.5), (-0.82, sy * 0.035, 0.47))
        K.esfera(sc, f"ojo_c{sy}", 0.025, K.mat("ojo_c", (0.02, 0.02, 0.02), 0.1), (-0.72, sy * 0.1, 0.58))
        bpy.ops.mesh.primitive_cone_add(radius1=0.08, depth=0.14, location=(-0.5, sy * 0.13, 0.75), rotation=(R(sy * -25), R(-20), 0)); bpy.context.object.data.materials.append(rosa)
    for k, (x, y) in enumerate(((-0.3, -0.2), (-0.3, 0.2), (0.3, -0.2), (0.3, 0.2))): K.cilindro(sc, f"pata_c{k}", 0.07, 0.2, rosa, (x, y, 0.1))
    bpy.ops.curve.primitive_bezier_circle_add(radius=0.06, location=(0.6, 0, 0.55), rotation=(R(90), 0, 0)); c_ = bpy.context.object; c_.data.bevel_depth = 0.012; c_.data.materials.append(rosa)
    sombra(); foto((-0.3, -3.2, 0.6), (0, 0, 0.42), 50, (700, 480), hdr="kloofendal_overcast_puresky_2k.hdr", fuerza=1.2, rot=140)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "calendario":               # calendario de pared con anilla y hoja de año (el año se escribe en 2D)
    papel = K.mat("papel_cal", (0.97, 0.96, 0.92), 0.8); rojo = K.mat("rojo_cal", (0.8, 0.1, 0.1), 0.6)
    K.caja(sc, "hoja_cal", (0.8, 0.03, 1.0), papel, (0, 0, 0.5), bisel=0.01); K.caja(sc, "cab_cal", (0.8, 0.035, 0.22), rojo, (0, -0.002, 0.89), bisel=0.01)
    for k in range(6): K.cilindro(sc, f"anilla{k}", 0.025, 0.04, K.mat("anilla", (0.7, 0.7, 0.72), 0.3, metal=1.0), (-0.3 + k * 0.12, -0.02, 1.0), (R(90), 0, 0))
    for f in range(4):
        for c in range(6): K.caja(sc, f"dia{f}{c}", (0.08, 0.005, 0.06), K.mat("dia", (0.7, 0.7, 0.7), 0.8), (-0.3 + c * 0.12, -0.02, 0.18 + f * 0.1), bisel=0.0)
    foto((0, -3.0, 0.5), (0, 0, 0.5), 50, (440, 520), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0.5)
elif SP == "vaso":                     # vaso de agua
    vid = K.mat("vidrio_v", (0.85, 0.95, 1.0), 0.05); g = vid.node_tree.nodes["Principled BSDF"]; g.inputs["Transmission Weight"].default_value = 1.0
    agua = K.mat("agua_v", (0.5, 0.75, 0.95), 0.05); a = agua.node_tree.nodes["Principled BSDF"]; a.inputs["Alpha"].default_value = 0.6
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.2, depth=0.5, location=(0, 0, 0.25)); v = bpy.context.object; v.data.materials.append(vid)
    m = v.modifiers.new("hueco", "SOLIDIFY"); m.thickness = 0.015
    K.cilindro(sc, "agua_v", 0.185, 0.36, agua, (0, 0, 0.2))
    sombra(); foto((0, -3.0, 0.6), (0, 0, 0.25), 50, (300, 420), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "tarta":                    # tarta de boda de tres pisos
    nata = K.mat("nata", (0.98, 0.96, 0.9), 0.5); rosa = K.mat("rosa_t", (0.95, 0.6, 0.7), 0.5)
    for k, (r, h) in enumerate(((0.5, 0.3), (0.36, 0.26), (0.24, 0.22))):
        z = sum(x[1] for x in ((0.5, 0.3), (0.36, 0.26), (0.24, 0.22))[:k])
        K.cilindro(sc, f"piso{k}", r, h, nata, (0, 0, z + h / 2), v=64)
        for j in range(14): K.esfera(sc, f"perla{k}{j}", 0.03, rosa, (r * math.cos(j * 0.449), r * math.sin(j * 0.449), z + h))
    for sx in (-1, 1):
        K.esfera(sc, f"novio{sx}", 0.05, K.mat("nov", (0.1, 0.1, 0.1) if sx < 0 else (1, 1, 1), 0.5), (sx * 0.06, 0, 0.88), (1, 1, 1.4))
        K.esfera(sc, f"cab_n{sx}", 0.035, K.mat("piel_n", (0.95, 0.75, 0.62), 0.5), (sx * 0.06, 0, 0.98))
    sombra(); foto((0, -3.2, 0.7), (0, 0, 0.48), 50, (500, 560), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "mantis":                   # galera mantis (Odontodactylus): cuerpo segmentado multicolor, ojos en pedúnculo, mazas (a: plegadas · b: golpe extendido)
    cols = [(0.05, 0.6, 0.2), (0.08, 0.65, 0.25), (0.12, 0.7, 0.3), (0.15, 0.7, 0.35), (0.2, 0.65, 0.4), (0.25, 0.6, 0.5), (0.95, 0.45, 0.05), (1.0, 0.35, 0.05)]
    for k, c in enumerate(cols):
        x = -0.6 + k * 0.17; z = 0.26 + 0.06 * math.sin(k / 7 * math.pi)
        K.esfera(sc, f"seg{k}", 0.2, K.mat(f"seg{k}", c, 0.25, sheen=0.3), (x, 0, z), (0.55, 0.95, 0.62 - abs(k - 3) * 0.03))
        K.esfera(sc, f"anillo{k}", 0.2, K.mat("anillo_m", (0.05, 0.25, 0.1), 0.4), (x + 0.07, 0, z - 0.005), (0.12, 0.97, 0.6 - abs(k - 3) * 0.03))
    for k in range(3):
        K.esfera(sc, f"cola{k}", 0.2, K.mat("cola_m", (0.15, 0.3, 0.95) if k != 1 else (0.95, 0.5, 0.1), 0.3), (0.9, (k - 1) * 0.16, 0.22), (1.1, 0.5, 0.15)); bpy.context.object.rotation_euler = (0, R(-10), R((k - 1) * 30))
    naranja = K.mat("maza", (0.95, 0.35, 0.3), 0.35); piel_m = K.mat("cabeza_m", (0.1, 0.5, 0.25), 0.35)
    K.esfera(sc, "cabeza_m", 0.14, piel_m, (-0.78, 0, 0.3), (1.0, 0.9, 0.8))
    for sy in (-1, 1):
        K.cilindro(sc, f"ped{sy}", 0.025, 0.2, piel_m, (-0.88, sy * 0.06, 0.46), (R(sy * 15), 0, 0))
        K.esfera(sc, f"ojo_m{sy}", 0.06, K.mat("ojo_m", (0.35, 0.15, 0.55), 0.2, metal=0.3), (-0.88, sy * 0.09, 0.58), (1.0, 0.8, 1.2))
        K.caja(sc, f"banda{sy}", (0.11, 0.01, 0.02), K.mat("banda_m", (0.9, 0.85, 0.3), 0.3), (-0.88, sy * 0.09 - sy * 0.06 * 0, 0.58), bisel=0.002)
        for k in range(2): K.cilindro(sc, f"antena{sy}{k}", 0.008, 0.45, K.mat("antena", (0.9, 0.5, 0.2), 0.4), (-1.05, sy * (0.04 + 0.06 * k), 0.42 + 0.08 * k), (0, R(-60 - 10 * k), R(sy * 15)))
        if PO == "b":
            K.cilindro(sc, f"brazo_m{sy}", 0.045, 0.35, naranja, (-1.05, sy * 0.1, 0.25), (0, R(90), 0)); K.esfera(sc, f"maza{sy}", 0.075, naranja, (-1.28, sy * 0.1, 0.25), (1.3, 0.9, 0.9))
        else:
            K.cilindro(sc, f"brazo_m{sy}", 0.045, 0.25, naranja, (-0.86, sy * 0.13, 0.15), (R(sy * 10), R(30), 0)); K.esfera(sc, f"maza{sy}", 0.07, naranja, (-0.95, sy * 0.15, 0.06), (1.1, 0.9, 1.2))
    for k in range(6):
        K.cilindro(sc, f"pata_m{k}", 0.015, 0.15, K.mat("pata_m", (0.95, 0.4, 0.3), 0.4), (-0.4 + k * 0.15, -0.12, 0.06), (R(25), 0, 0))
    sombra(); foto((-1.6, -3.6, 1.7), (-0.2, 0, 0.25), 50, (1000, 560), fuerza=1.0)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "concha":                   # caparazón de caracol en espiral (a: entero · b: roto en trozos)
    m = K.mat("concha", (0.85, 0.65, 0.4), 0.4, sheen=0.2); r_ = K.mat("concha_r", (0.55, 0.3, 0.15), 0.5)
    if PO == "a":
        for k in range(60):
            t = k / 59; ang = t * 3.2 * 2 * math.pi; rad = 0.3 * (1 - t) + 0.02
            K.esfera(sc, f"esp{k}", 0.2 * (1 - t) + 0.03, m if (k // 4) % 2 else r_, (rad * math.cos(ang), rad * math.sin(ang), 0.18 + t * 0.55))
    else:
        for k in range(9):
            x, z = random.uniform(-0.5, 0.5), random.uniform(0.0, 0.1)
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(0.06, 0.12), location=(x, random.uniform(-0.2, 0.2), z + 0.05)); o = bpy.context.object
            o.scale = (1.2, 1.0, 0.5); o.rotation_euler = (random.random(), random.random(), random.random()); o.data.materials.append(m if k % 2 else r_)
    sombra(); foto((0, -3.0, 0.5), (0, 0, 0.3), 50, (420, 380), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "cangrejo":                 # cangrejo rojo con pinzas
    m = K.mat("cangrejo", (0.85, 0.2, 0.1), 0.4)
    K.esfera(sc, "capa_c", 0.3, m, (0, 0, 0.22), (1.3, 0.9, 0.5))
    for sx in (-1, 1):
        for k in range(3): K.cilindro(sc, f"pata_cg{sx}{k}", 0.025, 0.35, m, (sx * 0.42, -0.1 + k * 0.12, 0.1), (0, R(sx * 60), 0))
        K.cilindro(sc, f"brazo_cg{sx}", 0.04, 0.25, m, (sx * 0.38, -0.25, 0.22), (R(60), R(sx * -30), 0)); K.esfera(sc, f"pinza{sx}", 0.1, m, (sx * 0.45, -0.4, 0.3), (1.0, 0.7, 1.3))
        K.cilindro(sc, f"ped_cg{sx}", 0.015, 0.12, m, (sx * 0.08, -0.22, 0.38)); K.esfera(sc, f"ojo_cg{sx}", 0.035, K.mat("ojo_cg", (0.02, 0.02, 0.02), 0.1), (sx * 0.08, -0.22, 0.45))
    sombra(); foto((0, -3.0, 1.2), (0, 0, 0.2), 50, (520, 380), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "pecera":                   # pecera rectangular de acuario con arena y planta (vista frontal)
    vid = K.mat("vidrio_p", (0.8, 0.95, 1.0), 0.05); g = vid.node_tree.nodes["Principled BSDF"]; g.inputs["Alpha"].default_value = 0.18
    agua = K.mat("agua_p", (0.3, 0.65, 0.85), 0.1); a = agua.node_tree.nodes["Principled BSDF"]; a.inputs["Alpha"].default_value = 0.35
    K.caja(sc, "cristal", (1.6, 0.6, 1.0), vid, (0, 0, 0.5), bisel=0.01); K.caja(sc, "agua_p", (1.56, 0.56, 0.85), agua, (0, 0, 0.45), bisel=0.0)
    K.caja(sc, "arena_p", (1.56, 0.56, 0.12), K.mat("arena_p", (0.85, 0.75, 0.55), 0.9), (0, 0, 0.07), bisel=0.0)
    K.caja(sc, "marco_t", (1.64, 0.64, 0.05), K.mat("marco_p", (0.1, 0.1, 0.1), 0.5), (0, 0, 1.0), bisel=0.005); K.caja(sc, "marco_b", (1.64, 0.64, 0.05), K.mat("marco_p", (0.1, 0.1, 0.1), 0.5), (0, 0, 0.0), bisel=0.005)
    for k in range(4): K.esfera(sc, f"alga{k}", 0.08, K.mat("alga", (0.15, 0.55, 0.2), 0.6), (0.55, 0.1, 0.18 + k * 0.13), (0.6, 0.6, 1.4))
    foto((0, -4.0, 0.6), (0, 0, 0.5), 50, (700, 480), fuerza=1.3)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "capsula":                  # cápsula FOTON: esfera de reentrada con módulo cilíndrico, antenas y la muestra pegada por fuera
    metal = K.mat("capsula_m", (0.75, 0.75, 0.72), 0.35, metal=0.7); osc = K.mat("capsula_o", (0.25, 0.22, 0.2), 0.6)
    K.esfera(sc, "esfera_c", 0.9, metal, (0, 0, 1.4)); K.cilindro(sc, "modulo_c", 0.75, 0.9, osc, (0, 0, 0.45), v=48)
    K.cilindro(sc, "anillo_c", 0.8, 0.08, metal, (0, 0, 0.92), v=48)
    for k in range(3): K.cilindro(sc, f"antena_c{k}", 0.015, 0.7, metal, (0.5 * math.cos(k * 2.1), 0.5 * math.sin(k * 2.1), 2.4), (R(20) * math.cos(k * 2.1), R(20) * math.sin(k * 2.1), 0))
    K.cilindro(sc, "escotilla", 0.25, 0.04, osc, (0, -0.88, 1.5), (R(90), 0, 0))
    K.caja(sc, "biopan", (0.35, 0.06, 0.25), K.mat("biopan", (0.85, 0.65, 0.15), 0.4, metal=0.8), (0.45, -0.78, 1.0), (0, 0, R(-25)), bisel=0.02)
    foto((0, -6.0, 1.3), (0, 0, 1.2), 50, (560, 680), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 1.2)
elif SP == "tardigrado":               # tardígrado regordete de 8 patas (a: andando · b: «tonel», bolita seca y arrugada)
    piel = K.mat("tardi", (0.88, 0.72, 0.55), 0.55, sheen=0.4); garra = K.mat("garra_t", (0.3, 0.2, 0.12), 0.4)
    if PO == "a":
        for k in range(5): K.esfera(sc, f"seg_t{k}", 0.3 - abs(k - 2) * 0.03, piel, (-0.5 + k * 0.25, 0, 0.36), (0.75, 0.9, 0.85))
        K.esfera(sc, "cabeza_t", 0.22, piel, (-0.78, 0, 0.36), (0.9, 0.85, 0.85)); K.cilindro(sc, "boca_t", 0.06, 0.08, K.mat("boca_t", (0.55, 0.35, 0.3), 0.5), (-0.98, 0, 0.33), (0, R(90), 0))
        for sy in (-1, 1):
            K.esfera(sc, f"ojo_t{sy}", 0.03, K.mat("ojo_t", (0.05, 0.03, 0.02), 0.2), (-0.88, sy * 0.1, 0.48))
            for k in range(4):
                x = -0.45 + k * 0.3; z = 0.1 + 0.03 * math.sin(k * 1.7 + sy)
                K.esfera(sc, f"pata_t{sy}{k}", 0.08, piel, (x, sy * 0.22, z), (0.9, 0.9, 1.3))
                for g in range(2): K.cilindro(sc, f"garra_t{sy}{k}{g}", 0.008, 0.07, garra, (x - 0.03 + g * 0.05, sy * 0.25 - 0.03, 0.02), (R(70), 0, 0))
    else:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(0, 0, 0.26)); b = bpy.context.object; b.scale = (1.2, 0.95, 0.8); b.data.materials.append(K.mat("tonel", (0.7, 0.55, 0.38), 0.7))
        tx = bpy.data.textures.new("arruga", "CLOUDS"); tx.noise_scale = 0.08; d = b.modifiers.new("arr", "DISPLACE"); d.texture = tx; d.strength = 0.05
        b.modifiers.new("sub", "SUBSURF").levels = 2
    sombra(); foto((-0.3, -2.8, 1.1), (-0.15, 0, 0.3), 50, (640, 420), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "lupa":                     # lupa con mango de madera
    bpy.ops.mesh.primitive_torus_add(major_radius=0.42, minor_radius=0.04, location=(0, 0, 1.0), rotation=(R(90), 0, 0)); bpy.context.object.data.materials.append(K.mat("aro_l", (0.15, 0.15, 0.15), 0.4, metal=0.5))
    vid = K.mat("lente", (0.75, 0.9, 1.0), 0.05); g = vid.node_tree.nodes["Principled BSDF"]; g.inputs["Alpha"].default_value = 0.35; g.inputs["Emission Color"].default_value = (0.8, 0.92, 1.0, 1); g.inputs["Emission Strength"].default_value = 0.3
    K.cilindro(sc, "lente", 0.39, 0.03, vid, (0, 0, 1.0), (R(90), 0, 0), v=64)
    K.cilindro(sc, "mango_l", 0.06, 0.6, K.mat("mango_l", (0.45, 0.25, 0.1), 0.6), (0.45, 0, 0.45), (0, R(-31), 0))
    foto((0, -3.0, 0.8), (0.1, 0, 0.8), 50, (420, 560), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 1.0)
elif SP == "medico":                   # patólogo de 1955: bata blanca, gafas, pelo engominado (a: de pie · b: cargando una caja)
    piel = K.mat("piel_md", (0.95, 0.78, 0.65), 0.5); bata = K.mat("bata", (0.96, 0.96, 0.94), 0.7); pant = K.mat("pant_md", (0.25, 0.25, 0.3), 0.7)
    for sx in (-1, 1):
        K.cilindro(sc, f"pierna_md{sx}", 0.045, 0.4, pant, (sx * 0.07, 0, 0.2)); K.esfera(sc, f"zap_md{sx}", 0.055, K.mat("zap_md", (0.08, 0.06, 0.05), 0.3), (sx * 0.075, -0.02, 0.03), (0.9, 1.4, 0.6))
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0.19, radius2=0.14, depth=0.6, location=(0, 0, 0.62)); bpy.context.object.data.materials.append(bata)
    K.caja(sc, "corbata", (0.04, 0.01, 0.2), K.mat("corbata", (0.5, 0.1, 0.12), 0.5), (0, -0.145, 0.78), bisel=0.005)
    for sx in (-1, 1):
        if PO == "b":
            K.cilindro(sc, f"brazo_md{sx}", 0.035, 0.28, bata, (sx * 0.15, -0.12, 0.72), (R(70), 0, 0)); K.esfera(sc, f"mano_md{sx}", 0.04, piel, (sx * 0.15, -0.26, 0.7))
        else:
            K.cilindro(sc, f"brazo_md{sx}", 0.035, 0.32, bata, (sx * 0.18, 0, 0.66), (0, R(sx * -8), 0)); K.esfera(sc, f"mano_md{sx}", 0.04, piel, (sx * 0.2, 0, 0.48))
    K.esfera(sc, "cabeza_md", 0.13, piel, (0, 0, 1.06), (1, 0.95, 1.05)); K.esfera(sc, "pelo_md", 0.135, K.mat("pelo_md", (0.15, 0.1, 0.06), 0.25), (0, 0.025, 1.11), (1.02, 1.0, 0.75))
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.035, minor_radius=0.007, location=(sx * 0.05, -0.125, 1.08), rotation=(R(90), 0, 0)); bpy.context.object.data.materials.append(K.mat("gafas", (0.05, 0.05, 0.05), 0.3))
        K.esfera(sc, f"ojo_md{sx}", 0.012, K.mat("ojo_md", (0.02, 0.02, 0.02), 0.1), (sx * 0.05, -0.12, 1.08))
    K.esfera(sc, "boca_md", 0.02, K.mat("boca_md", (0.5, 0.15, 0.12), 0.5), (0, -0.125, 0.99), (1.3, 0.4, 0.3))
    sombra(); foto((0.25, -2.6, 0.7), (0, 0, 0.62), 50, (700, 1000), hdr="brown_photostudio_02_2k.hdr", fuerza=1.0)
    PUNTOS.update(ancla=(0, 0, 0), manos=(0, -0.26, 0.7))
elif SP == "tarro":                    # tarro de cristal con trocitos rosados en formol
    vid = K.mat("vid_t", (0.85, 0.95, 0.9), 0.05); g = vid.node_tree.nodes["Principled BSDF"]; g.inputs["Alpha"].default_value = 0.3
    liq = K.mat("formol", (0.9, 0.85, 0.55), 0.1); l = liq.node_tree.nodes["Principled BSDF"]; l.inputs["Alpha"].default_value = 0.45
    K.cilindro(sc, "tarro", 0.25, 0.55, vid, (0, 0, 0.28), v=48); K.cilindro(sc, "liq_t", 0.23, 0.45, liq, (0, 0, 0.24), v=48)
    K.cilindro(sc, "tapa_t", 0.26, 0.08, K.mat("tapa_t", (0.7, 0.7, 0.72), 0.3, metal=1.0), (0, 0, 0.59), v=48)
    for k in range(9): K.caja(sc, f"trozo{k}", (0.07, 0.07, 0.03), K.mat("trozo", (0.92, 0.6, 0.62), 0.6), (random.uniform(-0.12, 0.12), random.uniform(-0.12, 0.12), 0.05 + k * 0.045), (random.random(), random.random(), 0), bisel=0.01)
    K.caja(sc, "etiqueta_t", (0.24, 0.01, 0.12), K.mat("etiq_t", (0.95, 0.92, 0.8), 0.8), (0, -0.25, 0.32), bisel=0.0)
    sombra(); foto((0, -3.0, 0.6), (0, 0, 0.32), 50, (300, 420), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "caja_sidra":               # caja de sidra de madera con letrero rojo
    mad = C.pbr("caja_s", "wood_table_001", escala=1.0, tinte=(0.85, 0.7, 0.5))
    for k in range(3): K.caja(sc, f"listón{k}", (0.8, 0.5, 0.13), mad, (0, 0, 0.08 + k * 0.15), bisel=0.01)
    K.caja(sc, "letrero_s", (0.42, 0.01, 0.16), K.mat("letrero_s", (0.75, 0.12, 0.1), 0.6), (0, -0.255, 0.24), bisel=0.0)
    K.esfera(sc, "manzana_s", 0.05, K.mat("manzana", (0.85, 0.15, 0.1), 0.4), (-0.14, -0.262, 0.24), (1, 0.4, 1))
    sombra(); foto((0.6, -3.0, 1.2), (0, 0, 0.2), 50, (460, 360), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "coche50":                  # coche americano de los 50, de perfil, verde menta
    c = K.mat("coche50", (0.45, 0.75, 0.65), 0.25, metal=0.4); cromo = K.mat("cromo50", (0.85, 0.85, 0.88), 0.1, metal=1.0); neg = K.mat("rueda50", (0.05, 0.05, 0.05), 0.6)
    K.caja(sc, "chasis50", (2.6, 0.9, 0.45), c, (0, 0, 0.5), bisel=0.18); K.caja(sc, "cabina50", (1.4, 0.82, 0.45), c, (-0.1, 0, 0.92), bisel=0.18)
    for sx in (-1, 1): K.caja(sc, f"ventana50{sx}", (0.55, 0.84, 0.3), K.mat("cristal50", (0.2, 0.25, 0.3), 0.05), (-0.1 + sx * 0.34, 0, 0.95), bisel=0.08)
    K.caja(sc, "paragolpes50", (2.75, 0.92, 0.08), cromo, (0, 0, 0.32), bisel=0.03)
    for x in (-0.85, 0.85): K.cilindro(sc, f"rueda50{x}", 0.24, 0.2, neg, (x, -0.42, 0.24), (R(90), 0, 0)); K.cilindro(sc, f"tapacubos{x}", 0.12, 0.21, cromo, (x, -0.42, 0.24), (R(90), 0, 0))
    K.esfera(sc, "faro50", 0.08, K.mat("faro50", (1, 1, 0.85), 0.1), (1.32, -0.25, 0.55))
    sombra(); foto((0, -6.0, 0.7), (0, 0, 0.55), 50, (760, 380), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "maquina":                  # máquina de escribir negra
    neg = K.mat("maq", (0.06, 0.06, 0.07), 0.3, metal=0.3); tecla = K.mat("tecla", (0.92, 0.9, 0.85), 0.4)
    K.caja(sc, "cuerpo_mq", (0.8, 0.6, 0.25), neg, (0, 0, 0.13), bisel=0.05); K.cilindro(sc, "rodillo", 0.07, 0.95, neg, (0, 0.25, 0.32), (0, R(90), 0))
    K.caja(sc, "papel_mq", (0.55, 0.01, 0.5), K.mat("papel_mq", (0.97, 0.96, 0.92), 0.8), (0, 0.27, 0.6), (R(-10), 0, 0), bisel=0.0)
    for f in range(3):
        for c in range(8): K.cilindro(sc, f"tecla{f}{c}", 0.025, 0.04, tecla, (-0.28 + c * 0.08 + f * 0.03, -0.2 + f * 0.09, 0.27 + f * 0.02))
    sombra(); foto((0, -2.6, 1.3), (0, 0, 0.3), 50, (460, 420), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "genio":                    # busto con el famoso peinado alborotado blanco y bigote (para silueta y desvelo)
    piel = K.mat("piel_gn", (0.95, 0.78, 0.66), 0.5); pelo = K.mat("pelo_gn", (0.95, 0.95, 0.93), 0.8); jersey = K.mat("jersey_gn", (0.18, 0.18, 0.22), 0.85, sheen=0.4)
    K.esfera(sc, "hombros_gn", 0.35, jersey, (0, 0, 0.3), (1.3, 0.6, 0.75)); K.cilindro(sc, "cuello_gn", 0.07, 0.12, piel, (0, 0, 0.55))
    K.esfera(sc, "cabeza_gn", 0.17, piel, (0, 0, 0.72), (0.95, 0.95, 1.08))
    for k in range(40):
        a_ = random.uniform(-2.0, 2.0); r_ = random.uniform(0.17, 0.3)
        K.esfera(sc, f"mecha{k}", random.uniform(0.04, 0.08), pelo, (r_ * math.sin(a_), random.uniform(0.0, 0.12), 0.74 + r_ * math.cos(a_) * 0.8), (1.6, 0.9, 0.7))
        bpy.context.object.rotation_euler = (0, -a_ + random.uniform(-0.4, 0.4), 0)
    K.esfera(sc, "bigote_gn", 0.06, pelo, (0, -0.16, 0.66), (1.5, 0.5, 0.45))
    for sx in (-1, 1):
        K.esfera(sc, f"ojo_gn{sx}", 0.015, K.mat("ojo_gn", (0.02, 0.02, 0.02), 0.1), (sx * 0.055, -0.155, 0.75))
        K.esfera(sc, f"ceja_gn{sx}", 0.025, pelo, (sx * 0.055, -0.155, 0.8), (1.4, 0.4, 0.4))
    sombra(); foto((0, -2.6, 0.7), (0, 0, 0.55), 50, (600, 700), hdr="brown_photostudio_02_2k.hdr", fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "birrete":                  # birrete de graduado con borla
    neg = K.mat("birrete", (0.05, 0.05, 0.07), 0.6)
    K.cilindro(sc, "gorro_b", 0.28, 0.2, neg, (0, 0, 0.1)); K.caja(sc, "tabla_b", (0.75, 0.75, 0.04), neg, (0, 0, 0.22), (0, 0, R(45)), bisel=0.005)
    K.esfera(sc, "boton_b", 0.03, K.mat("borla", (0.9, 0.7, 0.15), 0.4), (0, 0, 0.25))
    K.cilindro(sc, "cordon_b", 0.008, 0.35, K.mat("borla", (0.9, 0.7, 0.15), 0.4), (0.2, -0.2, 0.15), (0, R(15), 0)); K.esfera(sc, "borla_b", 0.04, K.mat("borla", (0.9, 0.7, 0.15), 0.4), (0.24, -0.2, -0.02), (0.8, 0.8, 1.6))
    sombra(); foto((0.3, -2.6, 1.3), (0, 0, 0.12), 50, (440, 340), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "carabela":                 # carabela con tres velas (Colón)
    mad = K.mat("casco_cb", (0.22, 0.12, 0.05), 0.7); vela = K.mat("vela_cb", (0.95, 0.92, 0.82), 0.8)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(0, 0, 0.3)); h = bpy.context.object; h.scale = (1.4, 0.4, 0.4); h.data.materials.append(mad)
    bpy.ops.mesh.primitive_cube_add(size=4, location=(0, 0, 2.6)); c_ = bpy.context.object
    mo = h.modifiers.new("corte", "BOOLEAN"); mo.object = c_; mo.operation = "DIFFERENCE"; bpy.context.view_layer.objects.active = h; bpy.ops.object.modifier_apply(modifier="corte"); bpy.data.objects.remove(c_)
    K.caja(sc, "castillo_cb", (0.6, 0.7, 0.35), mad, (-1.0, 0, 0.75), bisel=0.02)
    for k, (x, hm) in enumerate(((-0.6, 1.6), (0.2, 2.0), (0.9, 1.4))):
        K.cilindro(sc, f"mastil_cb{k}", 0.03, hm, mad, (x, 0, 0.6 + hm / 2))
        K.caja(sc, f"vela_cb{k}", (0.6 * hm / 1.6, 0.03, 0.7 * hm / 1.6), vela, (x, -0.04, 0.8 + hm * 0.55), bisel=0.02)
        K.caja(sc, f"cruz_cb{k}", (0.16, 0.035, 0.16), K.mat("cruz_cb", (0.8, 0.1, 0.1), 0.6), (x, -0.06, 0.8 + hm * 0.55), (0, R(45), 0), bisel=0.0)
    foto((0, -6.0, 1.4), (0, 0, 1.2), 50, (560, 520), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "imprenta":                 # prensa de imprenta de madera con husillo
    mad = C.pbr("imprenta", "wood_table_001", escala=1.0, tinte=(0.7, 0.5, 0.32)); hierro = K.mat("hierro_i", (0.25, 0.25, 0.27), 0.4, metal=0.8)
    for sx in (-1, 1): K.caja(sc, f"poste_i{sx}", (0.15, 0.3, 1.8), mad, (sx * 0.5, 0, 0.9), bisel=0.02)
    K.caja(sc, "travesaño_i", (1.2, 0.32, 0.18), mad, (0, 0, 1.75), bisel=0.02); K.caja(sc, "mesa_i", (1.2, 0.8, 0.12), mad, (0, -0.1, 0.7), bisel=0.02)
    K.cilindro(sc, "husillo", 0.06, 0.6, hierro, (0, 0, 1.4)); K.caja(sc, "platina", (0.6, 0.45, 0.08), hierro, (0, 0, 1.08), bisel=0.01)
    K.cilindro(sc, "palanca", 0.025, 0.8, hierro, (0.3, -0.2, 1.4), (0, R(80), R(30)))
    K.caja(sc, "hoja_i", (0.5, 0.35, 0.01), K.mat("hoja_i", (0.97, 0.95, 0.9), 0.8), (0, -0.15, 0.77), bisel=0.0)
    sombra(); foto((0.6, -4.0, 1.3), (0, 0, 0.95), 50, (460, 560), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "reloj_bolsillo":           # reloj de bolsillo de oro con cadena
    oro = K.mat("oro_rb", (0.95, 0.72, 0.25), 0.25, metal=1.0)
    K.cilindro(sc, "caja_rb", 0.4, 0.1, oro, (0, 0, 0.5), (R(90), 0, 0), v=64); K.cilindro(sc, "esfera_rb", 0.34, 0.11, K.mat("esfera_rb", (0.97, 0.95, 0.9), 0.4), (0, -0.003, 0.5), (R(90), 0, 0), v=64)
    K.cilindro(sc, "corona_rb", 0.06, 0.1, oro, (0, 0, 0.95)); bpy.ops.mesh.primitive_torus_add(major_radius=0.08, minor_radius=0.018, location=(0, 0, 1.06), rotation=(R(90), 0, 0)); bpy.context.object.data.materials.append(oro)
    for k in range(12): K.caja(sc, f"m_rb{k}", (0.015, 0.01, 0.05), K.mat("m_rb", (0.05, 0.05, 0.05), 0.4), (0.28 * math.sin(k * math.pi / 6), -0.06, 0.5 + 0.28 * math.cos(k * math.pi / 6)), (0, -k * math.pi / 6, 0), bisel=0.0)
    for ang, L in ((R(-60), 0.15), (R(40), 0.22)): K.caja(sc, f"aguja_rb{L}", (0.02, 0.01, L), K.mat("aguja_rb", (0.05, 0.05, 0.05), 0.4), (math.sin(ang) * L / 2, -0.065, 0.5 + math.cos(ang) * L / 2), (0, -ang, 0), bisel=0.0)
    foto((0, -3.0, 0.6), (0, 0, 0.6), 50, (380, 480), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0.5)
elif SP == "viga":                     # tramo suelto de viga de celosía remachada (la «chatarra»)
    hierro = K.mat("hierro_v", (0.2, 0.12, 0.07), 0.45, metal=0.5)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.12)); o = bpy.context.object; o.scale = (1.2, 0.22, 0.22)
    bpy.ops.object.transform_apply(scale=True)
    o.modifiers.new("sub", "SUBSURF").levels = 0
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.subdivide(number_cuts=7); bpy.ops.object.mode_set(mode="OBJECT")
    o.modifiers.new("tri", "TRIANGULATE"); wf = o.modifiers.new("wf", "WIREFRAME"); wf.thickness = 0.02
    o.data.materials.append(hierro); o.rotation_euler = (0, R(-8), R(15))
    sombra(); foto((0.3, -2.4, 0.6), (0, 0, 0.15), 50, (700, 300), fuerza=1.2)
    PUNTOS["ancla"] = (0, 0, 0)
elif SP == "contrato":                 # contrato de venta con sello de lacre y cinta
    papel = K.mat("papel_c", (0.93, 0.89, 0.78), 0.8)
    K.caja(sc, "hoja", (0.42, 0.003, 0.58), papel, (0, 0, 0.29), bisel=0.0)
    tinta = K.mat("tinta", (0.08, 0.06, 0.05), 0.6)
    texto("CONTRAT DE VENTE", 0.04, tinta, (0, -0.003, 0.52))
    for k in range(9): K.caja(sc, f"linea{k}", (0.32 - (k % 3) * 0.04, 0.001, 0.006), tinta, (-(k % 3) * 0.02, -0.003, 0.45 - k * 0.035))
    K.cilindro(sc, "lacre", 0.045, 0.012, K.mat("lacre", (0.6, 0.05, 0.05), 0.35), (0.12, -0.008, 0.08), (R(90), 0, 0), v=32)
    K.caja(sc, "cinta", (0.02, 0.002, 0.12), K.mat("cinta_c", (0.15, 0.25, 0.6), 0.5), (0.12, -0.012, 0.03), (0, R(15), 0))
    K.caja(sc, "firma", (0.12, 0.001, 0.004), tinta, (-0.1, -0.004, 0.09), (0, R(8), 0))
    foto((0, -1.2, 0.3), (0, 0, 0.3), 50, (420, 560), fuerza=1.2)
    PUNTOS.update(ancla=(0, 0, 0), mano=(0, 0, 0.05))
elif SP == "fajo":                     # fajo de billetes antiguos con faja
    bill = K.mat("billete", (0.78, 0.72, 0.55), 0.7)
    for k in range(3): K.caja(sc, f"fajo{k}", (0.18, 0.09, 0.03), bill, (k * 0.02 - 0.02, k * 0.01, 0.015 + k * 0.03), (0, 0, R(k * 7 - 7)), bisel=0.002)
    for k in range(3): K.caja(sc, f"faja{k}", (0.03, 0.092, 0.032), K.mat("faja", (0.6, 0.15, 0.1), 0.5), (k * 0.02 - 0.02, k * 0.01, 0.015 + k * 0.03), (0, 0, R(k * 7 - 7)))
    sombra(); foto((0.2, -0.7, 0.35), (0, 0, 0.04), 50, (400, 300), fuerza=1.2)
    PUNTOS.update(ancla=(0, 0, 0), mano=(0, 0, 0.05))
elif SP == "chistera":                 # sombrero de copa (disfraz de funcionario)
    neg = K.mat("fieltro_n", (0.03, 0.03, 0.035), 0.5, sheen=0.4)
    K.cilindro(sc, "copa", 0.1, 0.18, neg, (0, 0, 0.1), v=48); K.cilindro(sc, "ala", 0.17, 0.012, neg, (0, 0, 0.006), v=48)
    K.cilindro(sc, "cinta_s", 0.101, 0.035, K.mat("cinta_s", (0.25, 0.05, 0.05), 0.5), (0, 0, 0.03), v=48)
    foto((0, -1.0, 0.25), (0, 0, 0.09), 50, (300, 260), fuerza=1.2)
    PUNTOS.update(ancla=(0, 0, 0))
elif SP == "chatarrero":               # chatarrero de 1925 (busto con bombín y bigote): a = escucha · b = paga (sonrisa)
    piel = K.mat("piel_ch", (0.82, 0.6, 0.48) if PO == "a" else (0.75, 0.55, 0.42), 0.5)
    traje = K.mat("traje_ch", (0.22, 0.2, 0.18) if PO == "a" else (0.3, 0.26, 0.2), 0.8)
    K.cilindro(sc, "tronco", 0.2, 0.34, traje, (0, 0, 0.17)); K.esfera(sc, "cabeza", 0.13, piel, (0, 0, 0.46), (1, 0.95, 1.05))
    K.caja(sc, "cuello_c", (0.12, 0.02, 0.06), K.mat("camisa", (0.95, 0.95, 0.92), 0.6), (0, -0.19, 0.33))
    K.esfera(sc, "bombin", 0.12, K.mat("bombin", (0.05, 0.05, 0.05), 0.4), (0, 0, 0.56), (1, 1, 0.75)); K.cilindro(sc, "ala_b", 0.16, 0.01, K.mat("bombin", (0.05, 0.05, 0.05), 0.4), (0, 0, 0.535))
    for sx in (-1, 1):
        K.esfera(sc, f"ojo{sx}", 0.014, K.mat("ojo_c", (0.02, 0.02, 0.02), 0.1), (sx * 0.045, -0.12, 0.48))
        K.esfera(sc, f"bigote{sx}", 0.03, K.mat("bigote", (0.25, 0.15, 0.08), 0.8), (sx * 0.03, -0.125, 0.425), (1.4, 0.5, 0.5))
    if PO == "b": K.esfera(sc, "sonrisa", 0.03, K.mat("boca_c", (0.4, 0.08, 0.08), 0.5), (0, -0.125, 0.39), (1.4, 0.4, 0.35))
    foto((0.25, -2.0, 0.42), (0, 0, 0.36), 50, (400, 400), fuerza=1.1)
    PUNTOS["ancla"] = (0, 0, 0)

sc.render.image_settings.color_mode = "RGBA"; sc.render.image_settings.color_depth = "8"
nombre = f"{SP}_{PO}"
sc.render.filepath = f"{OUT}/{nombre}.png"; bpy.ops.render.render(write_still=True)
bpy.context.view_layer.update()
pj = f"{OUT}/_puntos.json"
datos = json.load(open(pj)) if os.path.exists(pj) else {}
rx, ry = sc.render.resolution_x, sc.render.resolution_y
datos[nombre] = {k: (round(world_to_camera_view(sc, sc.camera, Vector(v)).x * rx, 1),
                     round((1 - world_to_camera_view(sc, sc.camera, Vector(v)).y) * ry, 1)) for k, v in PUNTOS.items()}
json.dump(datos, open(pj, "w"), indent=1)
print("OK", sc.render.filepath, datos[nombre])
