"""Fondo realista t4_01_pinguino · plano 01: recinto de pingüinos de un zoo, día nublado (D-087).
Jager (2D) se compone encima en el montaje; aquí solo decorado, con el suelo visible en y ≈ 1500 px.
Salidas (1080x1920) en fondos3d/t4_01_pinguino/01_recinto/: fondo.png (todo), frente.png (barandilla en
primer término, con alfa, para el parallax) y prof.png (pase Mist: 0 cerca, 1 lejos).
Uso: blender -b --python fondos3d/pinguino_01_recinto.py [-- --muestras 48 --escala 100]"""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import cine3d as C  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
arg = lambda k, d: type(d)(argv[argv.index(k) + 1]) if k in argv else d
MUESTRAS, ESCALA, ROT_HDRI = arg("--muestras", 48), arg("--escala", 100), arg("--rot", 240.0)
OUT = f"{AQ}/t4_01_pinguino/01_recinto"; os.makedirs(OUT, exist_ok=True)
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
M_suelo = C.pbr("grava", "gravel_floor_02", escala=0.28, tinte=(1.0, 0.97, 0.92), bump=1.2)
M_roca = C.pbr("roca", "rock_boulder_dry", escala=0.6, tinte=(0.85, 0.85, 0.88))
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
bpy.ops.mesh.primitive_plane_add(size=1, location=(-1.0, 8.0, 0.02)); agua = bpy.context.object; agua.scale = (9.0, 4.0, 1); agua.data.materials.append(M_agua)
caja("borde_piscina", (18.2, 0.35, 0.22), M_muro, (-1.0, 5.85, 0.1))                 # bordillo delantero de la piscina
caja("muro_fondo", (26, 0.6, 1.5), M_muro, (0, 13.5, 0.75))                            # muro del recinto (pintado de hielo)
for i, x in enumerate((-9, -5, -1, 3, 7, 11)):                                       # contrafuertes del muro
    caja(f"pilar{i}", (0.5, 0.8, 1.7), M_muro, (x, 13.1, 0.85))
for i, (x, y, r) in enumerate(((2.8, 6.5, 0.9), (4.2, 8.8, 1.4), (-6.5, 9.5, 1.2), (1.2, 10.5, 0.8), (6.5, 11.2, 1.6), (-0.4, 4.8, 0.35), (3.6, 4.2, 0.28))):
    roca(f"roca{i}", r, M_roca, (x, y, r * 0.18), i * 3 + 1)
# un «iceberg» falso de hormigón blanco y la rampa de los pingüinos
for i, (x, y, r) in enumerate(((-2.3, 0.6, 0.5), (2.6, 0.9, 0.42), (-1.5, 2.6, 0.22), (2.3, 3.6, 0.6), (-3.5, 4.5, 0.75), (1.0, 1.4, 0.12), (-0.6, 2.0, 0.1), (3.2, 2.2, 0.3))):   # rocas en primer término que enmarcan
    roca(f"roca_fr{i}", r, M_roca, (x, y, r * 0.15), 40 + i)
roca("iceberg", 1.7, C.pbr("hielo", "concrete_wall_008", escala=0.4, tinte=(0.95, 0.98, 1.0)), (-5.2, 10.8, 0.6), 99)
# barandilla con cristal en primer término (capa «frente»)
frente = []
for i, x in enumerate((-1.9, -0.9)):
    frente.append(caja(f"poste{i}", (0.06, 0.06, 1.05), M_metal, (x, 0.6, 0.52)))
frente.append(caja("pasamanos", (1.6, 0.07, 0.07), M_metal, (-1.6, 0.6, 1.06)))
frente.append(caja("cristal", (1.5, 0.02, 0.85), M_cristal, (-1.6, 0.63, 0.5)))

# ---------- luz y cámara
w = bpy.data.worlds.new("cielo"); sc.world = w; w.use_nodes = True
env = w.node_tree.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(C.PH + "cloudy_vondelpark_4k.hdr")
mp = w.node_tree.nodes.new("ShaderNodeMapping"); tcw = w.node_tree.nodes.new("ShaderNodeTexCoord"); mp.inputs["Rotation"].default_value = (0, 0, math.radians(ROT_HDRI))
w.node_tree.links.new(tcw.outputs["Generated"], mp.inputs["Vector"]); w.node_tree.links.new(mp.outputs["Vector"], env.inputs["Vector"])
w.node_tree.links.new(env.outputs["Color"], w.node_tree.nodes["Background"].inputs["Color"]); w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.1
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), 0, math.radians(-35))); sol = bpy.context.object
sol.data.energy = 2.6; sol.data.angle = math.radians(12); sol.data.color = (1.0, 0.95, 0.88)        # sol velado y cálido
cam_d = bpy.data.cameras.new("cam"); cam_d.lens = 30; cam = obj("cam", cam_d, None, (0.2, -2.6, 1.3), (math.radians(83), 0, 0)); sc.camera = cam
foco = bpy.data.objects.new("foco", None); foco.location = (0.2, 2.0, 0.4); sc.collection.objects.link(foco)
C.cine(sc, niebla=(0.80, 0.84, 0.88), niebla_ini=12.0, niebla_prof=60.0, niebla_fuerza=0.12, glare=0.3, cam_foco=[(cam, foco, 2.8)], mblur=False, look='AgX - High Contrast', exposicion=-0.35)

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
