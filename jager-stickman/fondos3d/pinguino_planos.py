"""Fondos de cine del reel t4_01_pinguino, planos 02-07 (el 01 es pinguino_01_recinto.py; el 08 = el 01, para el bucle).
Uso: blender -b --python fondos3d/pinguino_planos.py -- --plano 02 [--muestras 32 --escala 100]
02 contrapicado del pingüino general en el recinto · 03 patio de armas con la Guardia Real en fila ·
04 detalle de la espada ceremonial sobre cojín rojo · 05 pasillo entre las filas, con el pingüino pasando revista ·
06 estatua de bronce del pingüino en su pedestal · 07 garita de la guardia."""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K, fauna, cine3d as C  # noqa: E402
P = K.arg("--plano", "02"); VACIO = "--vacio" in sys.argv; OUT = f"{K.AQ}/t4_01_pinguino/{P}" + ("v" if VACIO else "")
sc = K.escena(); random.seed(3)
frente = []

M_metal = C.metal_cepillado("metal", (0.62, 0.64, 0.66), 0.35)
M_roca = C.pbr("roca", "rock_boulder_dry", escala=0.6, tinte=(0.55, 0.55, 0.58), rough_mult=0.35)


def recinto_basico():
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 6, 0)); bpy.context.object.data.materials.append(
        C.pbr("grava", "gravel_floor_02", escala=0.28, tinte=(0.78, 0.76, 0.72), bump=1.2, rough_mult=0.55))
    muro = C.pbr("muro", "concrete_wall_008", escala=0.7, tinte=(0.72, 0.84, 0.9))
    K.caja(sc, "muro", (26, 0.6, 1.5), muro, (0, 13.5, 0.75))
    agua = K.mat("agua", (0.03, 0.12, 0.16), 0.04); bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 7.5, 0.02)); a = bpy.context.object; a.scale = (14, 6, 1); a.data.materials.append(agua)
    for i, (x, y, r) in enumerate(((2.4, 8.0, 1.0), (-4.5, 9.5, 1.3), (0.6, 10.6, 0.9), (-1.6, 6.2, 0.6), (3.4, 5.5, 0.5))):
        K.roca(sc, f"roca{i}", r, M_roca, (x, y, r * 0.18), i * 3 + 1)
    K.cielo(sc, "cloudy_vondelpark_4k.hdr", 1.1, 240, (2.6, 40, -35))


def soldado(nombre, x, y, rz=0.0, h=1.82):
    """Guardia Real a media distancia (siempre desenfocado): uniforme azul noche, cinturón blanco, casco negro con penacho."""
    azul = K.mat("uniforme", (0.02, 0.03, 0.07), 0.6, sheen=0.3); blanco = K.mat("correaje", (0.85, 0.85, 0.82), 0.4)
    piel = K.mat("piel", (0.62, 0.42, 0.32), 0.5); negro = K.mat("casco", (0.01, 0.01, 0.012), 0.25)
    s = h / 1.82
    for sx in (-1, 1): K.cilindro(sc, f"{nombre}_p{sx}", 0.075 * s, 0.9 * s, azul, (x + sx * 0.1 * s, y, 0.45 * s))
    K.cilindro(sc, f"{nombre}_t", 0.2 * s, 0.62 * s, azul, (x, y, 1.21 * s))
    K.cilindro(sc, f"{nombre}_c", 0.205 * s, 0.06 * s, blanco, (x, y, 0.93 * s))
    for sx in (-1, 1): K.cilindro(sc, f"{nombre}_b{sx}", 0.055 * s, 0.6 * s, azul, (x + sx * 0.25 * s, y, 1.2 * s))
    K.esfera(sc, f"{nombre}_cab", 0.11 * s, piel, (x, y, 1.65 * s))
    K.cilindro(sc, f"{nombre}_casco", 0.12 * s, 0.14 * s, negro, (x, y, 1.76 * s))
    K.esfera(sc, f"{nombre}_pen", 0.07 * s, K.mat("penacho", (0.02, 0.02, 0.02), 0.9, sheen=1.0), (x, y - 0.02, 1.88 * s), (0.7, 0.7, 1.6))


def patio():
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 10, 0)); bpy.context.object.data.materials.append(
        C.pbr("adoquin", "cobblestone_floor_08", escala=0.5, rough_mult=0.6))
    piedra = C.pbr("piedra", "castle_brick_07", escala=1.4, tinte=(0.75, 0.72, 0.7))
    K.caja(sc, "fachada", (30, 1.0, 9), piedra, (0, 22, 4.5))
    for i in range(9):          # ventanas oscuras con marco claro
        x = -12 + i * 3
        for z in (2.5, 6.0):
            K.caja(sc, f"marco{i}{z}", (1.3, 0.1, 1.8), K.mat("marco", (0.85, 0.82, 0.75), 0.6), (x, 21.45, z))
            K.caja(sc, f"vidrio{i}{z}", (1.1, 0.12, 1.6), C.cristal(f"v{i}{z}", (0.3, 0.35, 0.4), 0.05), (x, 21.42, z))
    K.cielo(sc, "cloudy_vondelpark_4k.hdr", 1.2, 60, (2.4, 35, 20))


if P == "02":       # contrapicado del pingüino general: cámara a ras de suelo, el pingüino domina el cuadro
    recinto_basico()
    fauna.pinguino_rey(sc, (0.15, 1.6, 0), math.radians(-12), 0.98, mirar=-0.15, nombre="general")
    for i, (x, y) in enumerate(((-1.2, 5.5), (1.8, 6.2), (-0.3, 7.8))): fauna.pinguino_rey(sc, (x, y, 0.05), math.radians(random.uniform(-40, 40)), 0.92, nombre=f"p{i}")
    K.camara(sc, (0.1, 0.4, 0.18), (106, 0, 0), 24, (0.15, 1.6, 0.6), 2.8)
elif P in ("03", "05"):     # Guardia Real en fila; en el 05 el pingüino pasa revista por el pasillo
    patio()
    for i in range(12):
        soldado(f"izq{i}", -1.1, 2.5 + i * 1.1); soldado(f"der{i}", 1.1, 2.5 + i * 1.1)
    if P == "03":
        K.camara(sc, (-2.6, -1.0, 1.1), (88, 0, -28), 35, (-1.6, 0.8, 1.0), 1.0)
    else:
        if not VACIO: fauna.pinguino_rey(sc, (0.0, 4.2, 0), math.radians(0), 0.95, mirar=0.25, nombre="general")
        K.camara(sc, (0.0, -1.2, 0.8), (88, 0, 0), 30, (0.0, 4.2, 0.6), 1.2)
elif P == "04":     # espada ceremonial sobre cojín de terciopelo rojo
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0)); bpy.context.object.data.materials.append(C.pbr("mesa", "wood_table_001", escala=1.2))
    terciopelo = K.mat("terciopelo", (0.22, 0.01, 0.02), 0.8, sheen=0.5)
    cj = K.caja(sc, "cojin", (0.9, 0.5, 0.12), terciopelo, (0, 0.3, 0.06), bisel=0.05)
    
    for x in (-0.45, 0.45):
        K.esfera(sc, f"borla{x}", 0.03, K.mat("oro", (1.0, 0.75, 0.3), 0.25, metal=1.0), (x, 0.05, 0.08))
    hoja = C.metal_cepillado("hoja", (0.85, 0.86, 0.88), 0.12, 0.3); oro = K.mat("oro_empunadura", (1.0, 0.72, 0.28), 0.2, metal=1.0)
    K.caja(sc, "hoja", (0.95, 0.035, 0.008), hoja, (0.12, 0.3, 0.14), (0, 0, math.radians(8)), bisel=0.004)
    K.caja(sc, "guarda", (0.03, 0.18, 0.025), oro, (-0.38, 0.23, 0.145), (0, 0, math.radians(8)), bisel=0.008)
    K.cilindro(sc, "puno", 0.016, 0.16, K.mat("cuero", (0.08, 0.04, 0.02), 0.6), (-0.47, 0.22, 0.145), (0, math.radians(90), math.radians(8)))
    K.esfera(sc, "pomo", 0.026, oro, (-0.56, 0.2, 0.145))
    K.cielo(sc, "brown_photostudio_02_2k.hdr", 0.8)
    bpy.ops.object.light_add(type="AREA", location=(0.6, -0.4, 1.0)); l = bpy.context.object; l.data.energy = 40; l.data.size = 0.6; l.rotation_euler = (math.radians(40), math.radians(30), 0)
    K.camara(sc, (-0.75, -0.45, 0.42), (66, 0, -28), 40, (-0.38, 0.23, 0.15), 2.4)
elif P == "06":     # estatua de bronce del pingüino sobre pedestal de piedra, en el recinto
    recinto_basico()
    K.caja(sc, "pedestal", (0.7, 0.7, 0.9), C.pbr("piedra_ped", "castle_brick_07", escala=4.0, tinte=(0.7, 0.68, 0.65)), (0.4, 2.0, 0.45), bisel=0.03)
    K.caja(sc, "placa_ped", (0.4, 0.02, 0.14), K.mat("placa", (0.7, 0.5, 0.25), 0.3, metal=1.0), (0.4, 1.64, 0.6))
    if not VACIO: fauna.pinguino_rey(sc, (0.4, 2.0, 0.9), math.radians(-15), 0.95, mirar=0.2, nombre="estatua")
    bronce = K.mat("bronce", (0.42, 0.28, 0.14), 0.35, metal=1.0)
    for o in bpy.data.objects:
        if o.name.startswith("estatua") and o.type == "MESH": o.data.materials.clear(); o.data.materials.append(bronce)
    K.camara(sc, (0.1, -1.6, 0.9), (85, 0, -6), 32, (0.4, 2.0, 1.3), 2.8)
elif P == "07":     # garita de la guardia junto al patio
    patio()
    madera = C.pbr("garita_mad", "wood_table_001", escala=0.8, tinte=(0.75, 0.7, 0.65))
    for x in (-0.55, 0.55): K.caja(sc, f"lado{x}", (0.06, 1.0, 2.4), madera, (0.6 + x, 3.0, 1.2))
    K.caja(sc, "trasera", (1.16, 0.06, 2.4), madera, (0.6, 3.5, 1.2))
    K.caja(sc, "tejado", (1.4, 1.3, 0.12), K.mat("tejado", (0.08, 0.2, 0.12), 0.5), (0.6, 2.95, 2.45), (math.radians(-6), 0, 0))
    K.caja(sc, "franja", (1.18, 0.07, 0.25), K.mat("franja_r", (0.7, 0.08, 0.1), 0.5), (0.6, 2.47, 2.1))
    soldado("centinela", 2.6, 6.5)
    K.camara(sc, (-0.4, -1.4, 1.0), (87, 0, -8), 32, (0.6, 3.0, 1.2), 3.2)
if VACIO:
    K.render_capas(sc, OUT, cerca=K.arg("--cerca", 2.6), lejos=K.arg("--lejos", 40.0))
else:
    K.render(sc, OUT, frente)
