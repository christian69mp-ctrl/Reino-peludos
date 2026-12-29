"""Kit común para los fondos de cine de los reels (Blender 5, Cycles CPU). Escena vacía, primitivas con bisel,
cantos rodados, cielo HDRI, cámara con foco y render por capas (fondo + frente con alfa)."""
import bpy, bmesh, math, os, random, sys
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import cine3d as C  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
arg = lambda k, d: type(d)(argv[argv.index(k) + 1]) if k in argv else d


def escena(muestras=None, escala=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = escala or arg("--escala", 100)
    sc.cycles.samples = muestras or arg("--muestras", 32); sc.cycles.use_adaptive_sampling = True
    return sc


def obj(sc, nombre, malla, mat=None, loc=(0, 0, 0), rot=(0, 0, 0), esc=(1, 1, 1)):
    o = bpy.data.objects.new(nombre, malla); sc.collection.objects.link(o)
    o.location, o.rotation_euler, o.scale = loc, rot, esc
    if mat: o.data.materials.append(mat)
    return o


def caja(sc, nombre, tam, mat, loc, rot=(0, 0, 0), bisel=0.02):
    m = bpy.data.meshes.new(nombre); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(m); bm.free()
    o = obj(sc, nombre, m, mat, loc, rot, tam)
    if bisel: C.bisel(o, bisel, 2)
    return o


def cilindro(sc, nombre, r, h, mat, loc, rot=(0, 0, 0), v=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=loc, rotation=rot); o = bpy.context.object; o.name = nombre
    if mat: o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = True
    return o


def esfera(sc, nombre, r, mat, loc, esc=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc); o = bpy.context.object; o.name = nombre; o.scale = esc
    if mat: o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = True
    return o


def roca(sc, nombre, r, mat, loc, semilla):
    m = bpy.data.meshes.new(nombre); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1.0)
    rnd = random.Random(semilla)
    for v in bm.verts:
        n = v.co.normalized(); k = 1 + 0.18 * math.sin(3 * n.x + semilla) * math.cos(2 * n.y) + rnd.uniform(-0.04, 0.04)
        v.co = v.co * k; v.co.z *= 0.62
    bm.to_mesh(m); bm.free()
    o = obj(sc, nombre, m, mat, loc, (0, 0, rnd.uniform(0, 6.28)), (r, r * rnd.uniform(0.8, 1.2), r))
    for p in o.data.polygons: p.use_smooth = True
    return o


def mat(nombre, color, rough=0.5, metal=0.0, sheen=0.0):
    m = bpy.data.materials.new(nombre); b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    try: b.inputs["Sheen Weight"].default_value = sheen
    except Exception: pass
    return m


def cielo(sc, hdr, fuerza=1.1, rot=0.0, sol=None):
    w = bpy.data.worlds.new("cielo"); sc.world = w; nt = w.node_tree
    env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(C.PH + hdr)
    mp = nt.nodes.new("ShaderNodeMapping"); tc = nt.nodes.new("ShaderNodeTexCoord"); mp.inputs["Rotation"].default_value = (0, 0, math.radians(rot))
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], env.inputs["Vector"])
    nt.links.new(env.outputs["Color"], nt.nodes["Background"].inputs["Color"]); nt.nodes["Background"].inputs["Strength"].default_value = fuerza
    if sol:
        energia, elev, azim = sol
        bpy.ops.object.light_add(type="SUN", rotation=(math.radians(90 - elev), 0, math.radians(azim))); s = bpy.context.object
        s.data.energy = energia; s.data.angle = math.radians(12); s.data.color = (1.0, 0.95, 0.88)


def camara(sc, loc, rot_deg, lens=32, foco=None, fstop=2.8, **cine):
    cd = bpy.data.cameras.new("cam"); cd.lens = lens
    cam = obj(sc, "cam", cd, None, loc, tuple(math.radians(a) for a in rot_deg)); sc.camera = cam
    f = None
    if foco is not None:
        f = bpy.data.objects.new("foco", None); f.location = foco; sc.collection.objects.link(f)
    kw = dict(niebla=(0.80, 0.84, 0.88), niebla_ini=15.0, niebla_prof=80.0, niebla_fuerza=0.05, glare=0.3, mblur=False,
              look="AgX - High Contrast", exposicion=-0.35)
    kw.update(cine); C.cine(sc, cam_foco=[(cam, f, fstop)], **kw)
    return cam


def render(sc, out, frente=()):
    os.makedirs(out, exist_ok=True)
    for o in frente: o.hide_render = True
    sc.render.filepath = f"{out}/fondo.png"; sc.render.image_settings.color_depth = "16"; bpy.ops.render.render(write_still=True)
    if frente:
        for o in frente: o.hide_render = False
        for o in sc.objects:
            if o not in frente and o.type == "MESH": o.is_holdout = True
        sc.render.film_transparent = True; sc.render.image_settings.color_mode = "RGBA"
        sc.render.filepath = f"{out}/frente.png"; bpy.ops.render.render(write_still=True)
    print("OK", out)


def render_capas(sc, out, cerca=2.5, lejos=25.0):
    """Render en tres capas de profundidad para paralaje 2.5D en el compositor:
    lejos.png (todo, con cielo) · fondo.png (suelo y objetos medios, alfa) · frente.png (lo que está a < `cerca` m, alfa).
    Los objetos a > `lejos` m solo salen en lejos.png."""
    os.makedirs(out, exist_ok=True)
    cam = sc.camera.matrix_world.translation
    banda = {}
    for o in sc.objects:
        if o.type not in ("MESH", "CURVE"):
            continue
        from mathutils import Vector
        pts = [o.matrix_world @ Vector(v) for v in o.bound_box]
        lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
        cerc = Vector([min(max(cam[i], lo[i]), hi[i]) for i in range(3)])     # punto de la caja más cercano a la cámara
        dmin = (cerc - cam).length; d = ((lo + hi) / 2 - cam).length
        r = max(o.dimensions) / 2
        if r > 9:
            banda[o] = "suelo"                              # planos grandes: van con el fondo
        elif dmin < cerca:
            banda[o] = "cerca"
        elif d > lejos:
            banda[o] = "lejos"
        else:
            banda[o] = "medio"
    s = sc.render; s.image_settings.color_mode = "RGBA"; s.image_settings.color_depth = "8"
    # 1) lejos: todo menos lo cercano
    for o, b in banda.items(): o.hide_render = (b == "cerca")
    s.film_transparent = False; s.filepath = f"{out}/lejos.png"; bpy.ops.render.render(write_still=True)
    # 2) fondo: suelo + medio (lo lejano oculto → transparente, se ve la capa lejana)
    for o, b in banda.items(): o.hide_render = b in ("lejos", "cerca"); o.is_holdout = False
    s.film_transparent = True; s.filepath = f"{out}/fondo.png"; bpy.ops.render.render(write_still=True)
    # 3) frente: solo lo cercano, el resto como recorte
    if any(b == "cerca" for b in banda.values()):
        for o, b in banda.items(): o.hide_render = (b == "lejos"); o.is_holdout = (b != "cerca")
        s.filepath = f"{out}/frente.png"; bpy.ops.render.render(write_still=True)
    print("OK capas", out, {b: sum(1 for v in banda.values() if v == b) for b in set(banda.values())})
