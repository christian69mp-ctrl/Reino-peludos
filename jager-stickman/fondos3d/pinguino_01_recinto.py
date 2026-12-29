"""Fondo realista t4_01_pinguino · plano 01: recinto de pingüinos de un zoo, día nublado (D-087).
Jager (2D) se compone encima en el montaje; aquí solo decorado, con el suelo visible en y ≈ 1500 px.
Salidas (1080x1920) en fondos3d/t4_01_pinguino/01_recinto/: fondo.png (todo), frente.png (barandilla en
primer término, con alfa, para el parallax) y prof.png (pase Mist: 0 cerca, 1 lejos).
Uso: blender -b --python fondos3d/pinguino_01_recinto.py [-- --muestras 48 --escala 100]"""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import cine3d as C  # noqa: E402
import fauna  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
arg = lambda k, d: type(d)(argv[argv.index(k) + 1]) if k in argv else d
MUESTRAS, ESCALA, ROT_HDRI = arg("--muestras", 48), arg("--escala", 100), arg("--rot", 240.0)
OUT = f"{AQ}/t4_01_pinguino/01_recinto" + ("_vacio" if "--vacio" in sys.argv else ""); os.makedirs(OUT, exist_ok=True)
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, ESCALA
sc.cycles.samples = MUESTRAS; sc.cycles.use_adaptive_sampling = True


def obj(nombre, malla, mat=None, loc=(0, 0, 0), rot=(0, 0, 0), esc=(1, 1, 1)):
    o = bpy.data.objects.new(nombre, malla); sc.collection.objects.link(o)
    o.location, o.rotation_euler, o.scale = loc, rot, esc
    if mat: o.data.materials.append(mat)
    return o


def caja(nombre, tam, mat, loc, rot=(0, 0, 0)):
    m = bpy.data.meshes.new(nombre); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(m); bm.free()
    o = obj(nombre, m, mat, loc, rot, tam); C.bisel(o, 0.02, 2); return o


def roca(nombre, r, mat, loc, semilla):
    m = bpy.data.meshes.new(nombre); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1.0)
    rnd = random.Random(semilla)
    for v in bm.verts:   # forma irregular de canto rodado
        n = v.co.normalized(); k = 1 + 0.18 * math.sin(3 * n.x + semilla) * math.cos(2 * n.y) + rnd.uniform(-0.04, 0.04)
        v.co = v.co * k; v.co.z *= 0.62
    bm.to_mesh(m); bm.free()
    o = obj(nombre, m, mat, loc, (0, 0, rnd.uniform(0, 6.28)), (r, r * rnd.uniform(0.8, 1.2), r))
    for p in o.data.polygons: p.use_smooth = True
    return o


# ---------- materiales
M_suelo = C.pbr("grava", "gravel_floor_02", escala=0.28, tinte=(0.78, 0.76, 0.72), bump=1.2, rough_mult=0.55)
M_roca = C.pbr("roca", "rock_boulder_dry", escala=0.6, tinte=(0.55, 0.55, 0.58), rough_mult=0.35)   # roca mojada
M_muro = C.pbr("muro", "concrete_wall_008", escala=0.7, tinte=(0.72, 0.84, 0.9))
M_metal = C.metal_cepillado("barandilla", (0.62, 0.64, 0.66), 0.35)
M_cristal = C.cristal("cristal", (0.92, 0.96, 1.0), 0.02)
M_agua = bpy.data.materials.new("agua"); M_agua.use_nodes = True
b = M_agua.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (0.03, 0.12, 0.16, 1)
b.inputs["Roughness"].default_value = 0.04; b.inputs["IOR"].default_value = 1.33
tx = M_agua.node_tree.nodes.new("ShaderNodeTexNoise"); tx.inputs["Scale"].default_value = 14
bp = M_agua.node_tree.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.08
M_agua.node_tree.links.new(tx.outputs["Fac"], bp.inputs["Height"]); M_agua.node_tree.links.new(bp.outputs["Normal"], b.inputs["Normal"])
M_hojas = C.hojas("hojas", (0.10, 0.22, 0.08))
M_tronco = bpy.data.materials.new("tronco"); M_tronco.use_nodes = True
M_tronco.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.12, 0.09, 0.07, 1)

# ---------- decorado
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 6, 0)); suelo = bpy.context.object; suelo.data.materials.append(M_suelo)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0.0, 5.6, 0.02)); agua = bpy.context.object; agua.scale = (14.0, 6.4, 1); agua.data.materials.append(M_agua)
caja("borde_piscina", (16.0, 0.3, 0.12), M_muro, (0.0, 2.45, 0.05))                 # bordillo delantero de la piscina
caja("muro_fondo", (26, 0.6, 1.5), M_muro, (0, 13.5, 0.75))                            # muro del recinto (pintado de hielo)
for i, x in enumerate((-9, -5, -1, 3, 7, 11)):                                       # contrafuertes del muro
    caja(f"pilar{i}", (0.5, 0.8, 1.7), M_muro, (x, 13.1, 0.85))
for i, (x, y, r) in enumerate(((2.4, 8.0, 1.0), (4.0, 9.8, 1.5), (-4.5, 9.5, 1.3), (0.6, 10.6, 0.9), (6.0, 11.2, 1.6), (-1.6, 7.2, 0.6), (3.4, 6.0, 0.5), (-2.8, 6.0, 0.45))):
    roca(f"roca{i}", r, M_roca, (x, y, r * 0.18), i * 3 + 1)
# un «iceberg» falso de hormigón blanco y la rampa de los pingüinos
for i, (x, y, r) in enumerate(((2.0, 1.6, 0.35), (-1.8, 2.3, 0.3), (2.3, 3.0, 0.45), (0.3, 1.0, 0.08), (-0.8, 1.7, 0.07), (0.9, 2.6, 0.25))):   # rocas en primer término que enmarcan
    roca(f"roca_fr{i}", r, M_roca, (x, y, r * 0.15), 40 + i)
roca("iceberg", 1.7, C.pbr("hielo", "concrete_wall_008", escala=0.4, tinte=(0.95, 0.98, 1.0)), (-5.2, 10.8, 0.6), 99)
# pingüinos reales al fondo (grupo) y un cartel informativo sin texto legible
for i, (x, y, rz, h, m) in enumerate(((-1.2, 7.4, 10, 0.92, 0.2), (-0.6, 7.9, -30, 0.95, -0.3), (1.6, 7.0, 40, 0.88, 0.0), (2.2, 8.6, -60, 0.93, 0.4),
                                      (-2.6, 5.8, 70, 0.9, -0.2), (3.0, 5.2, -15, 0.9, 0.3), (0.4, 9.6, 5, 0.92, 0.0), (0.85, 2.1, -20, 0.97, -0.35))):
    if "--vacio" not in sys.argv: fauna.pinguino_rey(sc, (x, y, 0.0 if y < 3 else (0.05 if y < 6.3 else 0.12)), math.radians(rz), h, mirar=m, nombre=f"ping{i}")
cartel_m = C.pintura("cartel", (0.08, 0.32, 0.45), escamas=False, metal=0.0)
caja("cartel", (1.1, 0.05, 0.7), cartel_m, (-3.6, 12.6, 1.2)); caja("poste_cartel", (0.06, 0.06, 1.0), M_metal, (-3.6, 12.65, 0.5))
caja("franja_cartel", (0.9, 0.06, 0.1), C.pintura("franja", (0.95, 0.95, 0.9), escamas=False, metal=0.0), (-3.6, 12.58, 1.4))
# barandilla con cristal en primer término (capa «frente»)
frente = []
for i, x in enumerate((0.78, 1.5)):
    frente.append(caja(f"poste{i}", (0.05, 0.05, 1.2), M_metal, (x, -0.6, 0.6)))
frente.append(caja("pasamanos", (0.9, 0.06, 0.06), M_metal, (1.15, -0.6, 1.2)))
frente.append(caja("cristal", (0.66, 0.02, 1.0), M_cristal, (1.12, -0.58, 0.6)))

# ---------- luz y cámara
w = bpy.data.worlds.new("cielo"); sc.world = w; w.use_nodes = True
env = w.node_tree.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(C.PH + "cloudy_vondelpark_4k.hdr")
mp = w.node_tree.nodes.new("ShaderNodeMapping"); tcw = w.node_tree.nodes.new("ShaderNodeTexCoord"); mp.inputs["Rotation"].default_value = (0, 0, math.radians(ROT_HDRI))
w.node_tree.links.new(tcw.outputs["Generated"], mp.inputs["Vector"]); w.node_tree.links.new(mp.outputs["Vector"], env.inputs["Vector"])
w.node_tree.links.new(env.outputs["Color"], w.node_tree.nodes["Background"].inputs["Color"]); w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.1
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), 0, math.radians(-35))); sol = bpy.context.object
sol.data.energy = 2.6; sol.data.angle = math.radians(12); sol.data.color = (1.0, 0.95, 0.88)        # sol velado y cálido
cam_d = bpy.data.cameras.new("cam"); cam_d.lens = 32; cam = obj("cam", cam_d, None, (0.2, -2.2, 0.78), (math.radians(87), 0, 0)); sc.camera = cam
foco = bpy.data.objects.new("foco", None); foco.location = (0.85, 2.1, 0.6); sc.collection.objects.link(foco)
C.cine(sc, niebla=(0.80, 0.84, 0.88), niebla_ini=15.0, niebla_prof=80.0, niebla_fuerza=0.05, glare=0.3, cam_foco=[(cam, foco, 2.8)], mblur=False, look='AgX - High Contrast', exposicion=-0.35)

# ---------- render 1: fondo completo, sin la barandilla
for o in frente: o.hide_render = True
sc.render.filepath = f"{OUT}/fondo.png"; sc.render.image_settings.color_depth = "16"; bpy.ops.render.render(write_still=True)
# ---------- render 2: solo la barandilla con alfa (lo demás como «holdout»)
for o in frente: o.hide_render = False
for o in sc.objects:
    if o not in frente and o.type == "MESH": o.is_holdout = True
sc.render.film_transparent = True; sc.render.image_settings.color_mode = "RGBA"
sc.render.filepath = f"{OUT}/frente.png"; bpy.ops.render.render(write_still=True)
print("OK", OUT)
