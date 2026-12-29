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
elif ES in ("salon30", "aula"):         # salón de los años 30 (toma limpio/sucio, MISMA cámara) · aula de escuela
    mad = C.pbr("suelo_m", "wood_table_001", escala=0.9, tinte=(0.6, 0.42, 0.28))
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 5, 0)); bpy.context.object.data.materials.append(mad)
    def papel_pintado(sucio):
        m = bpy.data.materials.new("papel"); nt = m.node_tree; b_ = nt.nodes["Principled BSDF"]
        tc = nt.nodes.new("ShaderNodeTexCoord")
        wv = nt.nodes.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "X"; wv.inputs["Scale"].default_value = 30.0
        vo = nt.nodes.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 60.0
        mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"
        mx.inputs[6].default_value = (0.72, 0.6, 0.38, 1); mx.inputs[7].default_value = (0.32, 0.42, 0.28, 1)
        nt.links.new(tc.outputs["Object"], wv.inputs["Vector"]); nt.links.new(tc.outputs["Object"], vo.inputs["Vector"])
        nt.links.new(wv.outputs["Fac"], mx.inputs[0])
        mx2 = nt.nodes.new("ShaderNodeMix"); mx2.data_type = "RGBA"
        nt.links.new(mx.outputs[2], mx2.inputs[6]); mx2.inputs[7].default_value = (0.7, 0.25, 0.2, 1)
        lt_ = nt.nodes.new("ShaderNodeMath"); lt_.operation = "LESS_THAN"; lt_.inputs[1].default_value = 0.12
        nt.links.new(vo.outputs["Distance"], lt_.inputs[0]); nt.links.new(lt_.outputs[0], mx2.inputs[0])
        col = mx2.outputs[2]
        if sucio:                      # hollín: oscurece mucho, más arriba que abajo, con manchas
            sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"], sep.inputs[0])
            nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0
            nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
            ad = nt.nodes.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; ad.inputs[1].default_value = 0.3
            nt.links.new(sep.outputs["Z"], ad.inputs[0]); nt.links.new(nz.outputs["Fac"], ad.inputs[2])
            ad2 = nt.nodes.new("ShaderNodeMath"); ad2.operation = "ADD"; ad2.inputs[1].default_value = 0.55
            nt.links.new(ad.outputs[0], ad2.inputs[0]); ad = ad2
            cl = nt.nodes.new("ShaderNodeClamp"); nt.links.new(ad.outputs[0], cl.inputs[0])
            mx3 = nt.nodes.new("ShaderNodeMix"); mx3.data_type = "RGBA"; mx3.inputs[7].default_value = (0.05, 0.045, 0.04, 1)
            nt.links.new(cl.outputs[0], mx3.inputs[0]); nt.links.new(col, mx3.inputs[6]); col = mx3.outputs[2]
        nt.links.new(col, b_.inputs["Base Color"]); b_.inputs["Roughness"].default_value = 0.8
        return m
    if ES == "salon30":
        pared = K.caja(sc, "pared", (12, 0.15, 3.2), papel_pintado(TOMA == "sucio"), (0, 3.2, 1.6), bisel=0.0)
        K.caja(sc, "rodapie", (12, 0.2, 0.18), C.pbr("rod", "wood_table_001", escala=1.0, tinte=(0.35, 0.22, 0.14)), (0, 3.08, 0.09))
        hierro = K.mat("hierro_e", (0.05, 0.05, 0.055), 0.5, metal=0.7)
        K.cilindro(sc, "estufa", 0.3, 0.8, hierro, (-1.3, 2.6, 0.5)); K.cilindro(sc, "tapa_e", 0.34, 0.06, hierro, (-1.3, 2.6, 0.93))
        K.cilindro(sc, "tubo_e", 0.07, 2.2, hierro, (-1.3, 2.6, 2.05))
        K.caja(sc, "boca_e", (0.25, 0.03, 0.2), K.mat("fuego", (1.0, 0.4, 0.05), 0.5), (-1.3, 2.3, 0.45))
        bpy.ops.object.light_add(type="POINT", location=(-1.3, 2.1, 0.45)); f = bpy.context.object; f.data.energy = 120; f.data.color = (1.0, 0.45, 0.12)
        K.caja(sc, "cuadro", (0.7, 0.04, 0.5), C.pbr("marco_c", "wood_table_001", escala=2.0, tinte=(0.5, 0.35, 0.15)), (0.9, 3.1, 1.85))
        K.caja(sc, "lienzo", (0.6, 0.05, 0.4), K.mat("lienzo", (0.3, 0.4, 0.5), 0.7), (0.9, 3.09, 1.85))
        K.caja(sc, "mesita", (0.6, 0.45, 0.04), C.pbr("mes", "wood_table_001", escala=1.0), (1.4, 2.6, 0.7))
        for sx in (-1, 1):
            for sy in (-1, 1): K.cilindro(sc, f"pata{sx}{sy}", 0.02, 0.7, K.mat("pata_m", (0.2, 0.12, 0.07), 0.5), (1.4 + sx * 0.25, 2.6 + sy * 0.18, 0.35))
        bpy.ops.object.light_add(type="AREA", location=(2.5, 0.0, 2.5)); a_ = bpy.context.object; a_.data.energy = 500; a_.data.size = 2.0
        a_.rotation_euler = (R(55), 0, R(40)); a_.data.color = (1.0, 0.9, 0.75)
        K.cielo(sc, "brown_photostudio_02_2k.hdr", 0.35)
        cam((0.1, -2.0, 1.25), (0, 3.0, 1.45), 28, 5.0, niebla_fuerza=0.0)
    else:                              # aula: pizarra, pupitres, ventana con luz
        yeso = C.pbr("yeso_a", "plastered_wall_04", escala=1.2, tinte=(0.85, 0.82, 0.7))
        K.caja(sc, "pared", (12, 0.15, 3.4), yeso, (0, 3.6, 1.7))
        K.caja(sc, "pizarra", (2.6, 0.05, 1.2), K.mat("pizarra", (0.06, 0.18, 0.12), 0.85), (0.2, 3.5, 1.65))
        K.caja(sc, "marco_p", (2.75, 0.04, 1.35), C.pbr("marco_p", "wood_table_001", escala=1.0, tinte=(0.5, 0.33, 0.2)), (0.2, 3.52, 1.65))
        for k, (x, z, w) in enumerate(((-0.6, 1.9, 0.5), (0.3, 1.75, 0.8), (0.9, 1.45, 0.4))):   # tiza (garabatos)
            K.caja(sc, f"tiza{k}", (w, 0.02, 0.025), K.mat("tiza", (0.9, 0.9, 0.85), 0.9), (x, 3.47, z), (0, R(-8 + k * 9), 0))
        mesa = C.pbr("pupitre", "wood_table_001", escala=1.0, tinte=(0.7, 0.5, 0.32))
        for k, (x, y) in enumerate(((-1.1, 1.6), (0.9, 1.6), (-1.4, 2.6), (1.2, 2.6))):
            K.caja(sc, f"tablero{k}", (0.8, 0.5, 0.04), mesa, (x, y, 0.62))
            for sx in (-1, 1): K.caja(sc, f"lado{k}{sx}", (0.04, 0.45, 0.6), K.mat("hierro_p", (0.12, 0.12, 0.12), 0.5, metal=0.6), (x + sx * 0.36, y, 0.31))
        bpy.ops.object.light_add(type="AREA", location=(-3.5, 1.5, 2.5)); a_ = bpy.context.object; a_.data.energy = 1500; a_.data.size = 2.5
        a_.rotation_euler = (0, R(-65), 0); a_.data.color = (1.0, 0.95, 0.85)
        K.cielo(sc, "brown_photostudio_02_2k.hdr", 0.7)
        cam((0.1, -1.8, 1.3), (0, 3.0, 1.35), 26, 5.0, niebla_fuerza=0.0)
    CERCA = -100.0
elif ES == "parque":                   # parque de Seattle (campus), nublado: césped, camino, banco, farola; árboles reales del HDRI
    cesped = C.pbr("cesped_p", "aerial_rocks_02", escala=0.3, tinte=(0.18, 0.32, 0.1), rough_mult=1.2) if False else K.mat("cesped_p", (0.06, 0.12, 0.03), 0.9)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 30, 0)); bpy.context.object.data.materials.append(cesped)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0.3, 6, 0.01)); cam_ = bpy.context.object; cam_.scale = (2.2, 40, 1)
    cam_.data.materials.append(C.pbr("camino", "concrete_wall_008", escala=0.6, tinte=(0.6, 0.6, 0.58)))
    hb = espiga_malla(); hb.data.materials.clear(); hb.data.materials.append(K.mat("hierba_p", (0.05, 0.11, 0.025), 0.8))
    for i in range(7000):
        y = random.uniform(0.6, 25); x = random.uniform(-0.6, 0.6) * (5 + y * 1.2)
        if abs(x - 0.3) < 1.2: continue
        o = bpy.data.objects.new(f"hp{i}", hb.data); sc.collection.objects.link(o)
        o.location = (x, y, 0); o.scale = (0.8, 0.8, random.uniform(0.15, 0.3)); o.rotation_euler = (R(random.uniform(-20, 20)), R(random.uniform(-20, 20)), random.uniform(0, 6.28))
    hb.location = (100, 100, -10)
    mad = C.pbr("banco_p", "wood_table_001", escala=1.0, tinte=(0.5, 0.35, 0.22)); hierro = K.mat("hierro_b", (0.04, 0.05, 0.05), 0.4, metal=0.7)
    for k in range(3): K.caja(sc, f"tabla{k}", (1.6, 0.12, 0.04), mad, (2.6, 4.0 + k * 0.14, 0.45), bisel=0.01)
    for k in range(2): K.caja(sc, f"resp{k}", (1.6, 0.04, 0.12), mad, (2.6, 4.38, 0.62 + k * 0.17), bisel=0.01)
    for sx in (-1, 1): K.caja(sc, f"pata_b{sx}", (0.06, 0.45, 0.45), hierro, (2.6 + sx * 0.7, 4.15, 0.22))
    K.cilindro(sc, "farola", 0.05, 3.4, hierro, (-1.6, 5.0, 1.7)); K.esfera(sc, "farol", 0.16, K.mat("farol", (0.95, 0.9, 0.75), 0.2), (-1.6, 5.0, 3.5))
    corteza = C.pbr("corteza", "bark_willow", escala=1.0) if False else K.mat("corteza", (0.12, 0.08, 0.05), 0.9)
    hojas = [K.mat(f"hojas{k}", c, 0.85, sheen=0.4) for k, c in enumerate(((0.05, 0.13, 0.03), (0.08, 0.16, 0.04), (0.04, 0.1, 0.03)))]
    random.seed(7)
    for i, (x, y, h) in enumerate(() and ((-3.2, 6, 5.5), (4.6, 8, 6.5), (-5.5, 12, 7), (6.5, 14, 7.5), (-2.8, 18, 6), (2.5, 22, 7), (-7, 20, 8), (8, 24, 8), (-1, 30, 9), (5, 34, 9))):
        K.cilindro(sc, f"tronco{i}", 0.12 + h * 0.015, h * 0.6, corteza, (x, y, h * 0.3))
        for k in range(9):
            r = random.uniform(0.9, 1.4) * h / 5.5
            K.esfera(sc, f"copa{i}_{k}", r, hojas[k % 3], (x + random.uniform(-1, 1) * h / 6, y + random.uniform(-0.6, 0.6), h * 0.62 + random.uniform(-0.3, 0.9) * h / 5.5),
                     (1, 1, random.uniform(0.8, 1.1)))
    K.cielo(sc, "cloudy_vondelpark_4k.hdr", 0.8, 200, (2.0, 40, -35))
    if TOMA == "a":
        cam((0.2, -1.2, 1.35), (0.3, 8, 2.2), 26, 4.0, niebla=(0.7, 0.74, 0.78), niebla_ini=20.0, niebla_prof=80.0, niebla_fuerza=0.03)
    else:                              # contrapicado: mucho cielo para los cuervos
        cam((0.6, -0.8, 0.5), (0.3, 8, 4.5), 22, 4.0, niebla=(0.7, 0.74, 0.78), niebla_ini=20.0, niebla_prof=80.0, niebla_fuerza=0.03)
    CERCA = -100.0
elif ES == "lab":                      # laboratorio: mesa de acero, osciloscopio con ondas verdes, estantes con frascos
    azulejo = C.pbr("azulejo", "plastered_wall_04", escala=1.0, tinte=(0.32, 0.52, 0.52))
    K.caja(sc, "pared", (12, 0.15, 3.4), azulejo, (0, 3.0, 1.7))
    K.caja(sc, "techo", (12, 8, 0.1), K.mat("techo_l", (0.6, 0.62, 0.62), 0.8), (0, 0, 3.4))
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 5, 0)); bpy.context.object.data.materials.append(K.mat("suelo_l", (0.18, 0.2, 0.2), 0.4))
    acero = K.mat("acero", (0.7, 0.72, 0.74), 0.25, metal=1.0)
    K.caja(sc, "mesa", (3.2, 0.9, 0.05), acero, (0, 1.4, 0.92), bisel=0.01)
    K.caja(sc, "mueble", (3.1, 0.8, 0.88), K.mat("mueble_l", (0.6, 0.64, 0.64), 0.4), (0, 1.45, 0.45))
    for k in range(4): K.caja(sc, f"cajon{k}", (0.7, 0.01, 0.35), K.mat("cajon_l", (0.78, 0.82, 0.82), 0.4), (-1.15 + k * 0.77, 1.04, 0.62))
    # osciloscopio: caja + pantalla emisiva con ondas
    K.caja(sc, "osc", (0.7, 0.5, 0.45), K.mat("osc", (0.2, 0.22, 0.24), 0.4), (0.9, 1.6, 1.17))
    pm = bpy.data.materials.new("pantalla"); nt = pm.node_tree; nt.nodes.remove(nt.nodes["Principled BSDF"])
    em = nt.nodes.new("ShaderNodeEmission"); wv = nt.nodes.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = 3.0
    wv.inputs["Distortion"].default_value = 6.0; wv.inputs["Detail"].default_value = 3.0
    ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].position = 0.9; ramp.color_ramp.elements[0].color = (0, 0.04, 0.02, 1)
    ramp.color_ramp.elements[1].color = (0.2, 1.0, 0.4, 1)
    nt.links.new(wv.outputs["Fac"], ramp.inputs[0]); nt.links.new(ramp.outputs[0], em.inputs[0]); em.inputs[1].default_value = 3.0
    nt.links.new(em.outputs[0], nt.nodes["Material Output"].inputs[0])
    K.caja(sc, "pant", (0.5, 0.01, 0.3), pm, (0.85, 1.345, 1.2), bisel=0.0)
    for k in range(3): K.cilindro(sc, f"boton{k}", 0.02, 0.02, K.mat("boton", (0.8, 0.2, 0.1), 0.4), (1.17, 1.345, 1.3 - k * 0.09), (R(90), 0, 0))
    vidrio = K.mat("vidrio", (0.8, 0.95, 0.95), 0.05); vidrio.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.6
    liq = [K.mat(f"liq{k}", c, 0.1) for k, c in enumerate(((0.1, 0.6, 0.9), (0.9, 0.3, 0.6), (0.3, 0.85, 0.3)))]
    for k in range(9):                 # estantes con frascos y matraces
        z = 1.75 + (k // 3) * 0.45; x = -1.4 + (k % 3) * 0.35 + (k // 3) * 0.05
        K.cilindro(sc, f"fr{k}", 0.06, 0.2, vidrio, (x, 2.85, z + 0.1)); K.cilindro(sc, f"lq{k}", 0.055, 0.12, liq[k % 3], (x, 2.85, z + 0.06))
    for z in (1.75, 2.2, 2.65): K.caja(sc, f"estante{z}", (1.3, 0.3, 0.03), acero, (-1.05, 2.85, z))
    K.cilindro(sc, "matraz", 0.09, 0.14, vidrio, (-0.9, 1.5, 1.02)); K.cilindro(sc, "matraz_l", 0.085, 0.08, liq[0], (-0.9, 1.5, 0.99))
    K.caja(sc, "jaula", (0.55, 0.35, 0.3), K.mat("jaula", (0.75, 0.75, 0.78), 0.3, metal=0.9), (-0.3, 1.65, 1.1), bisel=0.005)
    for k in range(10): K.cilindro(sc, f"barrote{k}", 0.004, 0.3, acero, (-0.55 + k * 0.055, 1.47, 1.1))
    for k in range(3):                 # fluorescentes del techo
        bpy.ops.object.light_add(type="AREA", location=(-1.2 + k * 1.2, 0.8, 3.0)); l_ = bpy.context.object; l_.data.energy = 160
        l_.data.shape = "RECTANGLE"; l_.data.size = 1.2; l_.data.size_y = 0.2; l_.data.color = (0.9, 1.0, 1.0)
    K.cielo(sc, "brown_photostudio_02_2k.hdr", 0.25)
    cam((0.1, -1.4, 1.35), (0, 2.5, 1.15), 28, 4.0, niebla_fuerza=0.0)
    CERCA = -100.0
elif ES == "bosque":                   # bosque de Virginia con tormenta: sendero de tierra, torre de vigilancia, cartel
    tierra = C.pbr("tierra", "aerial_rocks_02", escala=0.25, tinte=(0.35, 0.28, 0.2)) if False else K.mat("tierra", (0.22, 0.17, 0.12), 0.9)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 30, 0)); bpy.context.object.data.materials.append(K.mat("hierba_b", (0.03, 0.06, 0.02), 0.9))
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0.2, 8, 0.01)); sd = bpy.context.object; sd.scale = (1.8, 40, 1); sd.data.materials.append(tierra)
    hb = espiga_malla(); hb.data.materials.clear(); hb.data.materials.append(K.mat("hierba_bb", (0.04, 0.08, 0.02), 0.8))
    for i in range(6000):
        y = random.uniform(0.6, 25); x = random.uniform(-0.6, 0.6) * (5 + y * 1.2)
        if abs(x - 0.2) < 1.0: continue
        o = bpy.data.objects.new(f"hb{i}", hb.data); sc.collection.objects.link(o)
        o.location = (x, y, 0); o.scale = (0.8, 0.8, random.uniform(0.2, 0.45)); o.rotation_euler = (R(random.uniform(-25, 25)), R(random.uniform(-25, 25)), random.uniform(0, 6.28))
    hb.location = (100, 100, -10)
    mad = C.pbr("torre", "wood_table_001", escala=1.0, tinte=(0.4, 0.28, 0.18))
    tx, ty = 3.2, 12.0                 # torre de vigilancia de guardabosques
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = K.cilindro(sc, f"poste{sx}{sy}", 0.08, 7.0, mad, (tx + sx * 0.9, ty + sy * 0.9, 3.5))
    for z in (2.0, 4.0): 
        for sy in (-1, 1): K.caja(sc, f"trav{z}{sy}", (2.0, 0.08, 0.08), mad, (tx, ty + sy * 0.9, z), (0, R(30), 0))
    K.caja(sc, "cabina", (2.2, 2.2, 1.3), mad, (tx, ty, 7.6)); K.caja(sc, "techo_t", (2.6, 2.6, 0.12), K.mat("chapa", (0.25, 0.2, 0.18), 0.5, metal=0.5), (tx, ty, 8.35))
    K.caja(sc, "ventana_t", (1.6, 0.05, 0.5), K.mat("vent_t", (1.0, 0.8, 0.45), 0.3), (tx, ty - 1.11, 7.8))
    bpy.ops.object.light_add(type="POINT", location=(tx, ty - 1.4, 7.8)); f = bpy.context.object; f.data.energy = 300; f.data.color = (1.0, 0.7, 0.35)
    K.cilindro(sc, "pararrayos", 0.02, 1.2, K.mat("hierro_t", (0.3, 0.3, 0.3), 0.4, metal=0.8), (tx, ty, 9.0))
    for sx in (-1, 1): K.cilindro(sc, f"poste_c{sx}", 0.05, 1.4, mad, (-1.6 + sx * 0.5, 3.0, 0.7))
    K.caja(sc, "cartel", (1.3, 0.06, 0.55), mad, (-1.6, 3.0, 1.2))
    K.caja(sc, "cartel_txt", (1.1, 0.07, 0.35), K.mat("cartel_t", (0.85, 0.75, 0.45), 0.6), (-1.6, 2.99, 1.2))
    pinos = [K.mat(f"pino{k}", c, 0.85) for k, c in enumerate(((0.02, 0.05, 0.025), (0.03, 0.065, 0.03), (0.025, 0.045, 0.02)))]
    for p_ in pinos:
        nt = p_.node_tree; b_ = nt.nodes["Principled BSDF"]; nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 30.0
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.8
        nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b_.inputs["Normal"])
    random.seed(21); corteza = K.mat("corteza_p", (0.08, 0.05, 0.03), 0.9)
    for i in range(140):               # pinar: conos apilados a ambos lados del sendero, cada vez más lejos
        y = random.uniform(4, 45); lado = random.choice((-1, 1)); x = lado * random.uniform(2.6 + y * 0.12, 6 + y * 0.9)
        if abs(x - tx) < 2 and abs(y - ty) < 2: continue
        h = random.uniform(6, 13)
        K.cilindro(sc, f"tp{i}", 0.12, h * 0.3, corteza, (x, y, h * 0.15))
        for k in range(4):
            bpy.ops.mesh.primitive_cone_add(vertices=14, radius1=h * (0.24 - k * 0.04), radius2=0, depth=h * 0.38, location=(x, y, h * (0.25 + k * 0.17)))
            o = bpy.context.object; o.data.materials.append(pinos[(i + k) % 3]); o.rotation_euler.z = random.uniform(0, 6.28)
    K.cielo(sc, "cloudy_vondelpark_4k.hdr", 0.55, 200)
    bpy.ops.object.light_add(type="SUN", rotation=(R(50), 0, R(30))); s_ = bpy.context.object; s_.data.energy = 2.2; s_.data.color = (0.6, 0.7, 0.95)
    if TOMA == "a":
        cam((0.2, -1.2, 1.35), (0.3, 8, 2.2), 26, 4.0, niebla=(0.2, 0.23, 0.28), niebla_ini=12.0, niebla_prof=60.0, niebla_fuerza=0.06)
    else:                              # contrapicado al cielo con la torre
        cam((0.6, -0.8, 0.5), (1.5, 8, 4.8), 22, 4.0, niebla=(0.2, 0.23, 0.28), niebla_ini=12.0, niebla_prof=60.0, niebla_fuerza=0.06)
    CERCA = -100.0
elif ES == "botica":                   # botica de 1830: mostrador de madera, estantería de tarros, balanza y mortero
    mad = C.pbr("mad_b", "wood_table_001", escala=1.0, tinte=(0.5, 0.3, 0.17))
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 5, 0)); bpy.context.object.data.materials.append(C.pbr("suelo_b", "wood_table_001", escala=0.8, tinte=(0.35, 0.22, 0.13)))
    K.caja(sc, "pared", (12, 0.15, 3.4), C.pbr("yeso_b", "plastered_wall_04", escala=1.2, tinte=(0.75, 0.65, 0.5)), (0, 3.4, 1.7))
    K.caja(sc, "mostrador", (3.0, 0.7, 0.95), mad, (0, 1.3, 0.475), bisel=0.02)
    K.caja(sc, "tablero_b", (3.1, 0.8, 0.05), C.pbr("tab_b", "wood_table_001", escala=1.0, tinte=(0.4, 0.24, 0.12)), (0, 1.3, 0.975), bisel=0.01)
    for k in range(4): K.caja(sc, f"panel{k}", (0.6, 0.02, 0.6), C.pbr("panel_b", "wood_table_001", escala=1.5, tinte=(0.42, 0.25, 0.14)), (-1.08 + k * 0.72, 0.94, 0.48))
    colores = [(0.55, 0.28, 0.05), (0.1, 0.25, 0.55), (0.15, 0.4, 0.2), (0.7, 0.7, 0.68), (0.55, 0.1, 0.1)]
    vids = []
    for k, c in enumerate(colores):
        m = K.mat(f"tarro{k}", c, 0.08); m.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.4; vids.append(m)
    loza = K.mat("loza", (0.92, 0.9, 0.84), 0.2); etq = K.mat("etq_b", (0.9, 0.82, 0.6), 0.7)
    for f in range(4):                 # estantería con tarros de botica
        z = 1.25 + f * 0.48
        K.caja(sc, f"balda{f}", (3.4, 0.3, 0.04), mad, (0, 3.18, z))
        for i in range(11):
            x = -1.55 + i * 0.31 + random.uniform(-0.03, 0.03); h = random.uniform(0.2, 0.32)
            if (i + f) % 3 == 0:
                K.cilindro(sc, f"albarelo{f}{i}", 0.09, h, loza, (x, 3.15, z + h / 2 + 0.02), v=24)
                K.cilindro(sc, f"albe{f}{i}", 0.0905, h * 0.35, K.mat("azul_l", (0.1, 0.2, 0.55), 0.3), (x, 3.15, z + h * 0.5), v=24)
            else:
                K.cilindro(sc, f"tarro{f}{i}", 0.075, h, vids[(i * 3 + f) % 5], (x, 3.15, z + h / 2 + 0.02), v=24)
                K.cilindro(sc, f"tapa{f}{i}", 0.05, 0.04, K.mat("corcho_b", (0.55, 0.4, 0.25), 0.9), (x, 3.15, z + h + 0.04), v=16)
            K.caja(sc, f"etq{f}{i}", (0.1, 0.01, 0.05), etq, (x, 3.07, z + h * 0.45))
    for sx in (-1, 1): K.caja(sc, f"lateral{sx}", (0.06, 0.32, 2.1), mad, (sx * 1.72, 3.18, 2.0))
    lat = K.mat("laton_b", (0.85, 0.6, 0.25), 0.25, metal=1.0)
    K.cilindro(sc, "mortero", 0.1, 0.12, K.mat("marmol", (0.85, 0.83, 0.8), 0.3), (-1.1, 1.35, 1.06), v=32)
    K.cilindro(sc, "maja", 0.02, 0.22, K.mat("marmol2", (0.8, 0.78, 0.75), 0.3), (-1.08, 1.35, 1.17), (0, R(25), 0))
    K.cilindro(sc, "lampara", 0.012, 0.8, lat, (0.0, 1.8, 2.9)); K.esfera(sc, "globo", 0.14, K.mat("globo", (1.0, 0.9, 0.7), 0.3), (0, 1.8, 2.45))
    bpy.ops.object.light_add(type="POINT", location=(0, 1.6, 2.4)); l_ = bpy.context.object; l_.data.energy = 220; l_.data.color = (1.0, 0.8, 0.55)
    bpy.ops.object.light_add(type="AREA", location=(-2.5, 0.0, 2.2)); a_ = bpy.context.object; a_.data.energy = 600; a_.data.size = 2.0
    a_.rotation_euler = (R(60), 0, R(-50)); a_.data.color = (1.0, 0.88, 0.7)
    K.cielo(sc, "brown_photostudio_02_2k.hdr", 0.3)
    cam((0.1, -1.6, 1.35), (0, 3.0, 1.45), 28, 4.0, niebla_fuerza=0.0)
    CERCA = -100.0
elif ES == "londres":                  # calle obrera de Londres hacia 1900, de madrugada (toma noche) o de día (toma dia), misma cámara
    noche = TOMA != "dia"
    ladrillo = C.pbr("ladrillo", "castle_brick_07", escala=1.6, tinte=(0.8, 0.5, 0.4))
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 8, 0)); bpy.context.object.data.materials.append(C.pbr("adoquin", "cobblestone_floor_08", escala=0.4, tinte=(0.6, 0.58, 0.55)))
    K.caja(sc, "acera", (20, 1.2, 0.15), C.pbr("acera", "concrete_wall_008", escala=0.8, tinte=(0.5, 0.5, 0.48)), (0, 2.6, 0.075))
    K.caja(sc, "fachada", (20, 0.3, 7.0), ladrillo, (0, 3.4, 3.5))
    marco = K.mat("marco_v", (0.9, 0.88, 0.82), 0.5)
    for i, x in enumerate((-4.2, -2.1, 0.0, 2.1, 4.2)):
        K.caja(sc, f"puerta{i}", (0.95, 0.08, 2.1), K.mat(f"puerta{i}", ((0.1, 0.2, 0.15), (0.35, 0.08, 0.06), (0.08, 0.1, 0.25))[i % 3], 0.4), (x - 0.5, 3.23, 1.2))
        K.caja(sc, f"escalon{i}", (1.2, 0.35, 0.15), C.pbr("piedra", "concrete_wall_008", escala=1.0), (x - 0.5, 3.05, 0.22))
        for f, z in enumerate((1.5, 4.3)):   # ventana de guillotina: planta baja y primer piso
            wx = x + 0.55 if f == 0 else x
            K.caja(sc, f"marco{i}{f}", (0.95, 0.1, 1.35), marco, (wx, 3.22, z))
            luz = noche and (i + f) % 3 == 1
            vm = K.mat(f"vidrio{i}{f}", (0.06, 0.07, 0.09) if not luz else (1.0, 0.75, 0.4), 0.1)
            if luz:
                vm.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1.0, 0.7, 0.35, 1)
                vm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.0
            for g, gz in enumerate((-0.31, 0.31)):
                K.caja(sc, f"vid{i}{f}{g}", (0.8, 0.11, 0.55), vm, (wx, 3.2, z + gz))
            K.caja(sc, f"alfeizar{i}{f}", (1.1, 0.2, 0.06), marco, (wx, 3.12, z - 0.7))
    K.caja(sc, "cornisa", (20, 0.4, 0.15), marco, (0, 3.2, 6.0))
    for k in range(4): K.cilindro(sc, f"chimenea{k}", 0.25, 1.0, ladrillo, (-5 + k * 3.3, 3.5, 7.4))
    hierro = K.mat("farola_h", (0.05, 0.06, 0.05), 0.4, metal=0.6)
    K.cilindro(sc, "farola", 0.06, 3.2, hierro, (1.4, 2.2, 1.6))
    K.caja(sc, "farol", (0.3, 0.3, 0.45), K.mat("farol_l", (1.0, 0.85, 0.5) if noche else (0.7, 0.7, 0.65), 0.2), (1.4, 2.2, 3.35))
    if noche:
        sc.objects["farol"].active_material.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1.0, 0.75, 0.4, 1)
        sc.objects["farol"].active_material.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6.0
        bpy.ops.object.light_add(type="POINT", location=(1.4, 2.0, 3.3)); l_ = bpy.context.object; l_.data.energy = 500; l_.data.color = (1.0, 0.7, 0.35)
        bpy.ops.object.light_add(type="SUN", rotation=(R(55), 0, R(-30))); s_ = bpy.context.object; s_.data.energy = 0.25; s_.data.color = (0.45, 0.55, 0.9)
        K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 0.04)
    else:
        bpy.ops.object.light_add(type="SUN", rotation=(R(50), 0, R(-35))); s_ = bpy.context.object; s_.data.energy = 3.0; s_.data.color = (1.0, 0.95, 0.85)
        K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 0.9)
    cam((0.3, -2.6, 1.4), (0.2, 3.2, 2.6), 24, 5.0, niebla=(0.08, 0.1, 0.14) if noche else (0.7, 0.72, 0.75), niebla_ini=3.0, niebla_prof=20.0, niebla_fuerza=0.05)
    CERCA = -100.0
elif ES == "hotel":                    # salón de un hotel de lujo de París (1925): mármol, molduras doradas, araña, mesa de reunión
    crema = C.pbr("pared_h", "plastered_wall_04", escala=1.2, tinte=(0.95, 0.9, 0.78))
    oro = K.mat("oro_h", (0.9, 0.68, 0.28), 0.25, metal=1.0)
    marmol = K.mat("marmol_h", (0.88, 0.86, 0.82), 0.12)
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 5, 0)); bpy.context.object.data.materials.append(marmol)
    for i in range(-6, 7):
        for j in range(0, 8):
            if (i + j) % 2: K.caja(sc, f"losa{i}_{j}", (0.6, 0.6, 0.004), K.mat("marmol_n", (0.15, 0.13, 0.12), 0.12), (i * 0.6, j * 0.6, 0.002), bisel=0.0)
    K.caja(sc, "pared_h", (14, 0.15, 4.5), crema, (0, 4.0, 2.25))
    for k, x in enumerate((-3.6, -1.2, 1.2, 3.6)):
        K.caja(sc, f"marco_m{k}", (1.6, 0.03, 2.4), oro, (x, 3.91, 2.0)); K.caja(sc, f"panel_m{k}", (1.5, 0.035, 2.3), crema, (x, 3.9, 2.0))
    K.caja(sc, "ventana", (1.4, 0.05, 2.8), K.mat("noche_v", (0.01, 0.015, 0.04), 0.1), (0, 3.9, 2.0))
    for k in range(3): K.caja(sc, f"parteluz{k}", (0.04, 0.06, 2.8), oro, (-0.47 + k * 0.47, 3.87, 2.0))
    for k in range(4): K.caja(sc, f"travesano{k}", (1.4, 0.06, 0.04), oro, (0, 3.87, 0.9 + k * 0.73))
    K.caja(sc, "techo_h", (14, 6, 0.1), K.mat("techo_h", (0.85, 0.8, 0.68), 0.6), (0, 2.0, 4.45))
    K.cilindro(sc, "cortina_i", 0.16, 3.4, K.mat("terciopelo", (0.12, 0.01, 0.02), 0.8), (-0.88, 3.75, 2.0), v=12)
    K.cilindro(sc, "cortina_d", 0.16, 3.4, K.mat("terciopelo", (0.12, 0.01, 0.02), 0.8), (0.88, 3.75, 2.0), v=12)
    K.caja(sc, "zocalo_h", (14, 0.05, 0.2), oro, (0, 3.9, 0.1)); K.caja(sc, "cornisa_h", (14, 0.2, 0.2), oro, (0, 3.85, 4.3))
    mad = C.pbr("mad_h", "wood_table_001", escala=1.0, tinte=(0.35, 0.18, 0.1))
    K.caja(sc, "mesa_h", (3.0, 1.1, 0.06), K.mat("pano", (0.02, 0.1, 0.04), 0.85), (0, 1.8, 0.78))
    for sx in (-1, 1):
        for sy in (-1, 1): K.cilindro(sc, f"pata_h{sx}{sy}", 0.04, 0.76, mad, (sx * 1.35, 1.8 + sy * 0.45, 0.38))
    for k in range(4):
        x = -1.1 + k * 0.73
        K.caja(sc, f"respaldo{k}", (0.42, 0.05, 0.45), mad, (x, 2.55, 0.95)); K.caja(sc, f"tapiz{k}", (0.32, 0.06, 0.32), K.mat("tapiz", (0.18, 0.02, 0.03), 0.7), (x, 2.53, 0.95)); K.caja(sc, f"asiento{k}", (0.45, 0.45, 0.06), mad, (x, 2.35, 0.48))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.6, minor_radius=0.025, location=(0, 1.8, 3.2)); bpy.context.object.data.materials.append(oro)
    for k in range(10):
        a_ = k * math.pi / 5
        m = K.mat(f"vela_h{k}", (1, 0.85, 0.55), 0.3); m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1, 0.8, 0.5, 1)
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 8.0
        K.esfera(sc, f"bombilla{k}", 0.04, m, (0.6 * math.cos(a_), 1.8 + 0.6 * math.sin(a_), 3.27))
        K.esfera(sc, f"cristal{k}", 0.02, K.mat("cristal_h", (0.95, 0.95, 1.0), 0.05), (0.62 * math.cos(a_), 1.8 + 0.62 * math.sin(a_), 3.1))
    K.cilindro(sc, "cadena", 0.01, 1.2, oro, (0, 1.8, 3.8))
    bpy.ops.object.light_add(type="POINT", location=(0, 1.8, 3.0)); l_ = bpy.context.object; l_.data.energy = 900; l_.data.color = (1.0, 0.8, 0.55)
    bpy.ops.object.light_add(type="AREA", location=(-3, -1, 3)); a2 = bpy.context.object; a2.data.energy = 220; a2.data.size = 3; a2.rotation_euler = (R(55), 0, R(-40))
    K.cielo(sc, "brown_photostudio_02_2k.hdr", 0.25)
    cam((0.2, -2.6, 1.5), (0, 3.5, 1.9), 24, 4.0, niebla_fuerza=0.0)
    CERCA = -100.0
elif ES == "campo":                    # Campo de Marte al atardecer: césped, paseo de grava, farolas, árboles del HDRI (la torre va de sprite)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 20, 0)); bpy.context.object.data.materials.append(K.mat("cesped_c", (0.07, 0.16, 0.04), 0.85))
    K.caja(sc, "paseo", (3.0, 60, 0.02), C.pbr("grava_c", "gravel_floor_02", escala=0.5, tinte=(0.75, 0.68, 0.55)), (0, 25, 0.01), bisel=0.0)
    hierro = K.mat("farola_c", (0.02, 0.025, 0.02), 0.5, metal=0.3)
    for k in range(6):
        for sx in (-1, 1):
            y = 2 + k * 5; K.cilindro(sc, f"far{k}{sx}", 0.05, 3.0, hierro, (sx * 2.0, y, 1.5))
            m = K.mat(f"farol_c{k}", (1, 0.85, 0.5), 0.2); m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1, 0.75, 0.4, 1)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 5.0
            K.esfera(sc, f"globo_c{k}{sx}", 0.14, m, (sx * 2.0, y, 3.1))
    K.cielo(sc, "cloudy_vondelpark_4k.hdr", 0.8, 200)
    bpy.ops.object.light_add(type="SUN", rotation=(R(78), 0, R(150))); s_ = bpy.context.object; s_.data.energy = 2.5; s_.data.color = (1.0, 0.65, 0.4)
    cam((0.4, -3.0, 1.3), (0, 20, 3.5), 24, 8.0, niebla_fuerza=0.0)
    CERCA = -100.0
elif ES == "prado":                    # prado de caza de 1807: hierba, tiendas de campaña a rayas, banderines, árboles reales del HDRI
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 20, 0)); bpy.context.object.data.materials.append(K.mat("hierba_p", (0.09, 0.2, 0.04), 0.85))
    K.caja(sc, "camino_p", (2.4, 60, 0.02), C.pbr("tierra_p", "gravel_floor_02", escala=0.5, tinte=(0.55, 0.45, 0.32)), (0.6, 25, 0.01), bisel=0.0)
    def rayas(nombre, c1, c2):
        m = bpy.data.materials.new(nombre); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes["Principled BSDF"]
        tc = nt.nodes.new("ShaderNodeTexCoord"); gr = nt.nodes.new("ShaderNodeTexGradient"); gr.gradient_type = "RADIAL"
        mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = 10.0
        fr = nt.nodes.new("ShaderNodeMath"); fr.operation = "FRACT"; gt = nt.nodes.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.5
        mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = (*c1, 1); mx.inputs[7].default_value = (*c2, 1)
        nt.links.new(tc.outputs["Object"], gr.inputs["Vector"]); nt.links.new(gr.outputs["Fac"], mu.inputs[0]); nt.links.new(mu.outputs[0], fr.inputs[0])
        nt.links.new(fr.outputs[0], gt.inputs[0]); nt.links.new(gt.outputs[0], mx.inputs[0]); nt.links.new(mx.outputs[2], bs.inputs["Base Color"])
        bs.inputs["Roughness"].default_value = 0.8
        return m
    lona_r = rayas("rayas_r", (0.85, 0.82, 0.74), (0.5, 0.05, 0.06)); lona_az = rayas("rayas_az", (0.85, 0.82, 0.74), (0.06, 0.12, 0.4))
    for k, (x, y, col) in enumerate(((-3.2, 9, lona_r), (-1.4, 14, lona_az), (3.6, 11, lona_r), (5.5, 17, lona_az))):
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=1.3, depth=1.8, location=(x, y, 0.9)); bpy.context.object.data.materials.append(col)
        K.cilindro(sc, f"mastil_p{k}", 0.02, 0.8, K.mat("mastil", (0.3, 0.2, 0.1), 0.6), (x, y, 2.1))
        bpy.ops.mesh.primitive_plane_add(size=0.35, location=(x + 0.2, y, 2.35)); f = bpy.context.object; f.rotation_euler = (R(90), 0, 0); f.scale = (1.2, 0.6, 1)
        f.data.materials.append(K.mat(f"band{k}", (0.85, 0.7, 0.15) if k % 2 else (0.85, 0.85, 0.85), 0.6))
    for k in range(5):                 # setos bajos
        K.esfera(sc, f"seto{k}", 0.6, K.mat("seto", (0.05, 0.13, 0.03), 0.9), (-6 + k * 3.2, 22, 0.3), (2.0, 0.8, 0.6))
    K.cielo(sc, "cloudy_vondelpark_4k.hdr", 0.95, 60)
    bpy.ops.object.light_add(type="SUN", rotation=(R(50), 0, R(40))); s_ = bpy.context.object; s_.data.energy = 2.8; s_.data.color = (1.0, 0.92, 0.78)
    cam((0.4, -3.0, 1.3), (0, 20, 2.6), 24, 8.0, niebla_fuerza=0.0)
    CERCA = -100.0
elif ES == "desierto":                 # Guiza al atardecer: dunas, las tres pirámides al fondo, palmeras; cielo cálido
    arena = C.pbr("arena_d", "gravel_floor_02", escala=0.3, tinte=(0.95, 0.72, 0.45), bump=0.2)
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 40, 0)); g = bpy.context.object; g.data.materials.append(arena)
    sub = g.modifiers.new("sub", "SUBSURF"); sub.subdivision_type = "SIMPLE"; sub.levels = 6; sub.render_levels = 6
    tx = bpy.data.textures.new("dunas", "CLOUDS"); tx.noise_scale = 6.0
    dp = g.modifiers.new("dunas", "DISPLACE"); dp.texture = tx; dp.strength = 1.2; dp.mid_level = 0.6
    caliza = C.pbr("caliza", "plastered_wall_04", escala=1.0, tinte=(0.92, 0.78, 0.55))
    for k, (x, y, h) in enumerate(((-6, 55, 14), (9, 70, 13), (20, 85, 7))):
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=h * 1.1, depth=h, location=(x, y, h / 2 - 0.3), rotation=(0, 0, R(45 + 8 * k)))
        bpy.context.object.data.materials.append(caliza)
    tronco = K.mat("palma_t", (0.25, 0.18, 0.1), 0.8); hoja = K.mat("palma_h", (0.1, 0.25, 0.05), 0.7)
    for k, (x, y) in enumerate(((-4.5, 9), (-6, 14), (5, 12))):
        K.cilindro(sc, f"palma{k}", 0.12, 4.0, tronco, (x, y, 2.0), (0, R(5), 0))
        for f in range(8):
            a_ = f * 0.785; bpy.ops.mesh.primitive_plane_add(size=1, location=(x + math.cos(a_) * 0.8, y + math.sin(a_) * 0.8, 3.85)); o = bpy.context.object
            o.scale = (1.7, 0.3, 1); o.rotation_euler = (0, R(25), a_); o.data.materials.append(hoja)
    K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 0.6)
    bpy.ops.object.light_add(type="SUN", rotation=(R(75), 0, R(-60))); s_ = bpy.context.object; s_.data.energy = 3.5; s_.data.color = (1.0, 0.7, 0.45)
    cam((0.3, -3.0, 1.4), (0, 30, 3.2), 24, 8.0, niebla=(0.95, 0.75, 0.55), niebla_ini=20.0, niebla_prof=120.0, niebla_fuerza=0.08)
    CERCA = -100.0
elif ES == "luna":                     # superficie lunar: regolito gris, cráteres, cielo negro y la Tierra
    bpy.ops.mesh.primitive_plane_add(size=120, location=(0, 30, 0)); g = bpy.context.object
    g.data.materials.append(C.pbr("regolito", "concrete_wall_008", escala=0.3, tinte=(0.6, 0.6, 0.62)))
    sub = g.modifiers.new("sub", "SUBSURF"); sub.subdivision_type = "SIMPLE"; sub.levels = 6; sub.render_levels = 6
    tx = bpy.data.textures.new("crat", "VORONOI"); tx.noise_scale = 3.0
    dp = g.modifiers.new("crat", "DISPLACE"); dp.texture = tx; dp.strength = 0.6
    for k in range(10):
        K.esfera(sc, f"roca_l{k}", random.uniform(0.15, 0.6), C.pbr("roca_l", "rock_boulder_dry", escala=1.5, tinte=(0.5, 0.5, 0.5)), (random.uniform(-6, 6), random.uniform(3, 25), 0.1), (1.3, 1, 0.7))
    w = bpy.data.worlds.new("espacio"); sc.world = w; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0, 0, 0, 1)
    tm_ = bpy.data.materials.new("tierra"); tm_.use_nodes = True; nt = tm_.node_tree; bs = nt.nodes["Principled BSDF"]
    vo = nt.nodes.new("ShaderNodeTexNoise"); vo.inputs["Scale"].default_value = 3.0; rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color = (0.03, 0.12, 0.45, 1); rp.color_ramp.elements[1].position = 0.6; rp.color_ramp.elements[1].color = (0.15, 0.4, 0.1, 1)
    e3 = rp.color_ramp.elements.new(0.7); e3.color = (0.95, 0.95, 0.95, 1)
    nt.links.new(vo.outputs["Fac"], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], bs.inputs["Base Color"])
    K.esfera(sc, "tierra", 6.0, tm_, (-14, 80, 30))
    bpy.ops.object.light_add(type="SUN", rotation=(R(70), 0, R(60))); s_ = bpy.context.object; s_.data.energy = 4.5
    cam((0.3, -3.0, 1.4), (0, 30, 3.5), 24, 8.0, niebla_fuerza=0.0)
    CERCA = -100.0
elif ES == "orbita":                   # órbita baja: cielo negro con estrellas, el borde azul de la Tierra abajo y el Sol
    w = bpy.data.worlds.new("espacio_o"); sc.world = w; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0, 0, 0.005, 1)
    est = K.mat("estrella", (1, 1, 1), 0.5); e = est.node_tree.nodes["Principled BSDF"]; e.inputs["Emission Color"].default_value = (1, 1, 1, 1); e.inputs["Emission Strength"].default_value = 6.0
    for k in range(260):
        K.esfera(sc, f"est{k}", random.uniform(0.03, 0.09), est, (random.uniform(-60, 60), 80, random.uniform(-10, 70)))
    tm_ = bpy.data.materials.new("tierra_o"); tm_.use_nodes = True; nt = tm_.node_tree; bs = nt.nodes["Principled BSDF"]
    vo = nt.nodes.new("ShaderNodeTexNoise"); vo.inputs["Scale"].default_value = 4.0; vo.inputs["Detail"].default_value = 8.0; rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color = (0.02, 0.1, 0.4, 1); rp.color_ramp.elements[1].position = 0.58; rp.color_ramp.elements[1].color = (0.12, 0.35, 0.1, 1)
    e3 = rp.color_ramp.elements.new(0.66); e3.color = (0.95, 0.95, 0.97, 1)
    nt.links.new(vo.outputs["Fac"], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], bs.inputs["Base Color"])
    K.esfera(sc, "tierra_o", 40.0, tm_, (0, 70, -38)); o_ = bpy.context.object; o_.modifiers.new("sub", "SUBSURF").levels = 3; bpy.ops.object.shade_smooth()
    atm = K.mat("atm", (0.3, 0.6, 1.0), 0.5); a = atm.node_tree.nodes["Principled BSDF"]; a.inputs["Alpha"].default_value = 0.25; a.inputs["Emission Color"].default_value = (0.3, 0.6, 1.0, 1); a.inputs["Emission Strength"].default_value = 1.5
    K.esfera(sc, "atm_o", 41.0, atm, (0, 70, -38)); o_ = bpy.context.object; o_.modifiers.new("sub", "SUBSURF").levels = 3; bpy.ops.object.shade_smooth()
    sol = K.mat("sol_o", (1, 0.95, 0.8), 0.5); so = sol.node_tree.nodes["Principled BSDF"]; so.inputs["Emission Color"].default_value = (1, 0.95, 0.8, 1); so.inputs["Emission Strength"].default_value = 30.0
    K.esfera(sc, "sol_o", 2.5, sol, (28, 90, 40))
    bpy.ops.object.light_add(type="SUN", rotation=(R(60), 0, R(120))); s_ = bpy.context.object; s_.data.energy = 4.0
    cam((0.0, -3.0, 1.4), (0, 30, 5.0), 24, 8.0, niebla_fuerza=0.0)
    CERCA = -100.0
elif ES == "hospital":                 # sala de autopsias de 1955: azulejo verde, suelo de baldosa, mesa con sábana (sin cuerpo visible) y lámpara
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 8, 0)); bpy.context.object.data.materials.append(C.pbr("suelo_h", "concrete_wall_008", escala=0.5, tinte=(0.85, 0.85, 0.8)))
    azul = C.pbr("azulejo_h", "plastered_wall_04", escala=1.5, tinte=(0.55, 0.75, 0.62))
    K.caja(sc, "pared_f", (16, 0.3, 7), azul, (0, 9, 3.5), bisel=0.0)
    for sx in (-1, 1): K.caja(sc, f"pared_l{sx}", (0.3, 18, 7), azul, (sx * 7, 2, 3.5), bisel=0.0)
    K.caja(sc, "techo_h", (16, 20, 0.2), K.mat("techo_h", (0.9, 0.9, 0.86), 0.7), (0, 2, 7.0), bisel=0.0)
    K.caja(sc, "zocalo_h", (16, 0.32, 1.2), K.mat("zocalo_h", (0.2, 0.35, 0.28), 0.4), (0, 8.95, 0.6), bisel=0.0)
    for k in range(17): K.caja(sc, f"junta_h{k}", (0.02, 0.32, 7), K.mat("junta", (0.85, 0.88, 0.85), 0.5), (-8 + k, 8.94, 3.5), bisel=0.0)
    acero = K.mat("acero_h", (0.75, 0.75, 0.77), 0.25, metal=1.0); sab = K.mat("sabana_h", (0.95, 0.95, 0.93), 0.8)
    K.caja(sc, "mesa_h", (2.4, 1.0, 0.1), acero, (-1.0, 5.5, 1.0), bisel=0.02); K.cilindro(sc, "pie_h", 0.12, 1.0, acero, (-1.0, 5.5, 0.5))
    K.esfera(sc, "sabana_h", 1.0, sab, (-1.0, 5.5, 1.1), (1.25, 0.55, 0.22))
    K.cilindro(sc, "cable_l", 0.02, 2.0, K.mat("cable", (0.1, 0.1, 0.1), 0.5), (-1.0, 5.5, 5.0))
    bpy.ops.mesh.primitive_cone_add(radius1=0.6, radius2=0.15, depth=0.45, location=(-1.0, 5.5, 3.9)); bpy.context.object.data.materials.append(K.mat("pantalla_l", (0.15, 0.3, 0.25), 0.4))
    bpy.ops.object.light_add(type="SPOT", location=(-1.0, 5.5, 3.7)); l_ = bpy.context.object; l_.data.energy = 900; l_.data.spot_size = R(70); l_.data.color = (1, 0.95, 0.85)
    K.caja(sc, "armario_h", (1.6, 0.6, 2.4), K.mat("armario_h", (0.9, 0.9, 0.88), 0.4), (4.5, 8.4, 1.2), bisel=0.03)
    for f in range(3):
        for c in range(4): K.cilindro(sc, f"tarro_h{f}{c}", 0.12, 0.25, K.mat("tarro_h", (0.85, 0.75, 0.5), 0.2), (3.95 + c * 0.36, 8.05, 0.55 + f * 0.7))
    K.caja(sc, "ventana_h", (2.0, 0.1, 1.6), K.mat("vent_h", (0.85, 0.9, 0.95), 0.2), (-4, 8.85, 4.2), bisel=0.0)
    bpy.ops.object.light_add(type="AREA", location=(0, 2, 6.5), rotation=(0, 0, 0)); a_ = bpy.context.object; a_.data.energy = 600; a_.data.size = 6
    K.cielo(sc, "brown_photostudio_02_2k.hdr", 0.5)
    cam((0.3, -3.2, 1.6), (0.3, 8, 2.2), 24, 8.0, niebla_fuerza=0.0)
    CERCA = -100.0
elif ES == "tenochtitlan":             # Tenochtitlan: plaza de piedra junto al lago, el Templo Mayor escalonado con dos santuarios, volcanes al fondo
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 4, 0)); bpy.context.object.data.materials.append(C.pbr("plaza_t", "cobblestone_floor_08", escala=0.5, tinte=(0.85, 0.78, 0.68)))
    bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 150, -0.2)); bpy.context.object.data.materials.append(K.mat("lago_t", (0.08, 0.3, 0.32), 0.08))
    piedra = C.pbr("piedra_t", "castle_brick_07", escala=1.2, tinte=(0.92, 0.85, 0.72)); estuco = K.mat("estuco_t", (0.92, 0.88, 0.8), 0.7)
    tx, ty = 0.5, 30.0
    for k in range(5): K.caja(sc, f"grada{k}", (14 - k * 2.4, 12 - k * 2.0, 2.0), piedra, (tx, ty, 1.0 + k * 2.0), bisel=0.05)
    for k in range(5): K.caja(sc, f"escalera_t{k}", (3.2, 1.0, 2.0), K.mat("escalera_t", (0.75, 0.68, 0.58), 0.8), (tx, ty - (6 - k * 1.0) - 0.45, 1.0 + k * 2.0), bisel=0.02)
    for sx, col in ((-1, (0.7, 0.12, 0.1)), (1, (0.15, 0.3, 0.7))):
        K.caja(sc, f"santuario{sx}", (1.8, 1.8, 1.8), estuco, (tx + sx * 1.3, ty, 11.0), bisel=0.03)
        K.caja(sc, f"techo_s{sx}", (2.0, 2.0, 0.9), K.mat(f"techo_s{sx}", col, 0.6), (tx + sx * 1.3, ty, 12.3), bisel=0.05)
    for k in range(4):
        x = (-1) ** k * (13 + k * 3)
        K.caja(sc, f"casa_t{k}", (4, 3, 2.2), estuco, (x, 30 + k * 4, 1.1), bisel=0.05)
    for k, (x, h) in enumerate(((-40, 14), (35, 18))):
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=h * 1.6, radius2=1.5, depth=h, location=(x, 200, h / 2 - 0.2)); bpy.context.object.data.materials.append(K.mat("volcan", (0.35, 0.38, 0.45), 0.8))
        bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=h * 0.45, radius2=1.4, depth=h * 0.28, location=(x, 200, h - h * 0.14 - 0.2)); bpy.context.object.data.materials.append(K.mat("nieve", (0.95, 0.95, 0.97), 0.5))
    for k in range(3):
        K.caja(sc, f"canoa{k}", (2.5, 0.6, 0.3), K.mat("canoa", (0.45, 0.3, 0.15), 0.7), (-10 + k * 8, 45 + k * 6, 0.0), bisel=0.1)
    K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 1.1)
    bpy.ops.object.light_add(type="SUN", rotation=(R(45), 0, R(-30))); s_ = bpy.context.object; s_.data.energy = 3.5; s_.data.color = (1.0, 0.92, 0.8)
    cam((0.3, -3.2, 1.6), (0.3, 20, 5.0), 24, 8.0, niebla=(0.8, 0.85, 0.9), niebla_ini=25.0, niebla_prof=200.0, niebla_fuerza=0.06)
    CERCA = -100.0
elif ES == "oxford":                   # Oxford: patio con césped y edificio gótico de piedra con torre; toma a: anochecer con ventanas apagadas · b: ventanas encendidas
    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 4, 0)); bpy.context.object.data.materials.append(C.pbr("cesped_o", "gravel_floor_02", escala=0.6, tinte=(0.35, 0.55, 0.25)))
    K.caja(sc, "senda_o", (2.2, 30, 0.02), C.pbr("senda_o", "gravel_floor_02", escala=0.8, tinte=(0.75, 0.72, 0.68)), (0.3, 6, 0.01), bisel=0.0)
    pied = C.pbr("piedra_o", "concrete_wall_008", escala=1.2, tinte=(0.95, 0.82, 0.58))
    luz = TOMA == "b"
    vent = K.mat("vent_o_" + TOMA, (0.08, 0.08, 0.1), 0.2)
    if luz:
        v = vent.node_tree.nodes["Principled BSDF"]; v.inputs["Base Color"].default_value = (1.0, 0.75, 0.35, 1); v.inputs["Emission Color"].default_value = (1.0, 0.7, 0.3, 1); v.inputs["Emission Strength"].default_value = 6.0
    K.caja(sc, "ala_o", (22, 4, 7), pied, (0, 22, 3.5), bisel=0.05)
    for k in range(11):
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=0.5, depth=1.6, location=(-10 + k * 2, 20.2, 7.8), rotation=(0, 0, R(45))); bpy.context.object.data.materials.append(pied)
        for f in range(2):
            K.caja(sc, f"v_o{k}{f}", (0.9, 0.1, 1.8), vent, (-10 + k * 2, 19.95, 1.8 + f * 3.0), bisel=0.0)
            bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.52, depth=0.1, location=(-10 + k * 2, 19.95, 2.95 + f * 3.0), rotation=(R(90), 0, 0)); bpy.context.object.data.materials.append(vent)
    K.caja(sc, "torre_o", (4.5, 4.5, 16), pied, (0.3, 19.5, 8.0), bisel=0.05)
    K.caja(sc, "puerta_o", (2.0, 0.1, 3.6), K.mat("puerta_o", (0.25, 0.12, 0.05), 0.6), (0.3, 17.2, 1.8), bisel=0.0)
    for f in range(3): K.caja(sc, f"vt_o{f}", (1.2, 0.1, 2.2), vent, (0.3, 17.2, 6.0 + f * 3.4), bisel=0.0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.45, depth=3.0, location=(0.3 + sx * 2.0, 19.5 + sy * 2.0, 17.5)); bpy.context.object.data.materials.append(pied)
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=2.2, depth=6.0, location=(0.3, 19.5, 19.0)); bpy.context.object.data.materials.append(K.mat("aguja_o", (0.35, 0.38, 0.4), 0.6))
    cielo_atardecer(elev=2.0 if luz else 6.0, rot=210.0, fuerza=0.25 if luz else 0.4)
    if not luz:
        bpy.ops.object.light_add(type="SUN", rotation=(R(80), 0, R(30))); s_ = bpy.context.object; s_.data.energy = 1.5; s_.data.color = (1.0, 0.7, 0.5)
    else:
        bpy.ops.object.light_add(type="SUN", rotation=(R(80), 0, R(30))); s_ = bpy.context.object; s_.data.energy = 0.8; s_.data.color = (0.7, 0.75, 1.0)
        for k in range(4):
            bpy.ops.object.light_add(type="POINT", location=(-8 + k * 5.5, 18.5, 3.0)); l_ = bpy.context.object; l_.data.energy = 300; l_.data.color = (1.0, 0.75, 0.4)
    cam((0.3, -3.2, 1.6), (0.3, 20, 5.6), 24, 8.0, niebla_fuerza=0.0)
    CERCA = -100.0
elif ES == "estrasburgo":              # plaza de Estrasburgo en 1518: casas de entramado, adoquines, la aguja de la catedral (toma b: con escenario y banderines)
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 10, 0)); bpy.context.object.data.materials.append(C.pbr("adoq_e", "cobblestone_floor_08", escala=0.35, tinte=(0.62, 0.58, 0.52)))
    yeso = C.pbr("yeso_e", "plastered_wall_04", escala=1.0, tinte=(0.95, 0.9, 0.8)); viga = K.mat("viga_e", (0.15, 0.08, 0.04), 0.6)
    teja = K.mat("teja_e", (0.5, 0.18, 0.1), 0.7)
    for k, (x, y, ancho, alto, rz) in enumerate(((-6.6, 9.5, 3.4, 5.0, 14), (-3.3, 11.6, 3.3, 5.6, 6), (0.2, 12.4, 3.6, 5.2, 0), (3.7, 11.6, 3.3, 5.8, -6), (6.9, 9.5, 3.4, 4.8, -14))):
        cas = bpy.data.objects.new(f"casa{k}", None); sc.collection.objects.link(cas); antes = set(sc.objects)
        K.caja(sc, f"muro{k}", (ancho, 2.0, alto), yeso, (0, 0, alto / 2), bisel=0.0)
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=ancho * 0.78, depth=2.4, location=(0, 0, alto + 1.2), rotation=(0, 0, R(45))); t_ = bpy.context.object; t_.scale = (1, 0.9, 1); t_.data.materials.append(teja)
        for z in (0.1, alto * 0.35, alto * 0.68, alto - 0.1): K.caja(sc, f"vh{k}{z:.1f}", (ancho + 0.04, 0.06, 0.14), viga, (0, -1.0, z), bisel=0.0)
        for xx in (-ancho / 2, -ancho / 6, ancho / 6, ancho / 2): K.caja(sc, f"vv{k}{xx:.1f}", (0.13, 0.06, alto), viga, (xx, -1.0, alto / 2), bisel=0.0)
        for xx in (-ancho / 3, ancho / 3):
            K.caja(sc, f"cruz{k}{xx:.1f}", (0.1, 0.05, alto * 0.36), viga, (xx * 0.9, -1.0, alto * 0.52), (0, R(28 if xx > 0 else -28), 0), bisel=0.0)
            for z in (alto * 0.5, alto * 0.83): K.caja(sc, f"ven{k}{xx:.1f}{z:.1f}", (0.45, 0.07, 0.6), K.mat("ven_e", (0.08, 0.1, 0.12), 0.1), (xx * 0.5, -1.02, z), bisel=0.0)
        K.caja(sc, f"puerta_e{k}", (0.8, 0.07, 1.6), K.mat("puerta_e", (0.25, 0.12, 0.05), 0.5), (0, -1.02, 0.8), bisel=0.0)
        for o in set(sc.objects) - antes:
            if o.parent is None: o.parent = cas
        cas.location = (x, y, 0); cas.rotation_euler = (0, 0, R(rz))
    piedra = K.mat("arenisca", (0.6, 0.3, 0.25), 0.7)
    K.caja(sc, "torre_cat", (2.2, 2.2, 22), piedra, (1.5, 40, 11), bisel=0.0)
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=1.3, depth=12, location=(1.5, 40, 28)); bpy.context.object.data.materials.append(piedra)
    if TOMA == "b":                    # escenario de madera con banderines
        mad = C.pbr("mad_es", "wood_table_001", escala=0.8, tinte=(0.7, 0.5, 0.32))
        K.caja(sc, "tablado", (5.0, 2.6, 0.8), mad, (0.3, 6.5, 0.4), bisel=0.02)
        for x in (-2.0, 2.6):
            K.cilindro(sc, f"poste{x}", 0.08, 3.5, mad, (x, 5.4, 1.75))
        for k in range(12):
            bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.16, depth=0.01, location=(-1.8 + k * 0.38, 5.4, 3.25 - 0.25 * math.sin(math.pi * k / 11)), rotation=(R(90), R(180), 0))
            bpy.context.object.data.materials.append(K.mat(f"band_e{k % 3}", ((0.75, 0.1, 0.1), (0.95, 0.8, 0.2), (0.1, 0.3, 0.7))[k % 3], 0.6))
    K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 0.85)
    bpy.ops.object.light_add(type="SUN", rotation=(R(55), 0, R(-30))); s_ = bpy.context.object; s_.data.energy = 3.0; s_.data.color = (1.0, 0.92, 0.8)
    cam((0.3, -3.0, 1.4), (0.3, 12, 3.4), 24, 8.0, niebla=(0.8, 0.8, 0.82), niebla_ini=15.0, niebla_prof=60.0, niebla_fuerza=0.04)
    CERCA = -100.0
elif ES == "hipodromo":                # Belmont Park, 1923: pista de tierra, barandillas blancas, césped interior, tribuna con público
    bpy.ops.mesh.primitive_plane_add(size=120, location=(0, 30, 0)); bpy.context.object.data.materials.append(K.mat("cesped_h", (0.1, 0.24, 0.05), 0.85))
    K.caja(sc, "pista", (80, 6.0, 0.02), C.pbr("tierra_h", "gravel_floor_02", escala=0.5, tinte=(0.6, 0.42, 0.28)), (0, 3.5, 0.01), bisel=0.0)
    bl = K.mat("baranda", (0.95, 0.95, 0.95), 0.4)
    for y in (0.4, 6.6):
        K.caja(sc, f"riel{y}", (80, 0.06, 0.06), bl, (0, y, 1.0), bisel=0.0)
        for k in range(40): K.caja(sc, f"post{y}{k}", (0.06, 0.06, 1.0), bl, (-40 + k * 2, y, 0.5), bisel=0.0)
    mad = K.mat("tribuna", (0.85, 0.82, 0.75), 0.6); techo = K.mat("techo_t", (0.2, 0.35, 0.25), 0.5)
    for k in range(7):
        K.caja(sc, f"grada{k}", (40, 1.0, 0.5), mad, (0, 13 + k * 0.9, 0.25 + k * 0.5), bisel=0.0)
    K.caja(sc, "techo_trib", (42, 8.0, 0.15), techo, (0, 16, 6.5), bisel=0.0)
    for k in range(9): K.cilindro(sc, f"pilar{k}", 0.12, 6.5, mad, (-20 + k * 5, 12.5, 3.25))
    for k in range(260):               # público: bolitas de colores en las gradas
        g = random.randint(0, 6); x = random.uniform(-19, 19)
        col = random.choice(((0.2, 0.15, 0.1), (0.1, 0.1, 0.12), (0.5, 0.4, 0.3), (0.85, 0.82, 0.75), (0.3, 0.3, 0.35)))
        K.esfera(sc, f"pub{k}", 0.17, K.mat(f"pub{k % 5}", col, 0.7), (x, 13 + g * 0.9, 0.75 + g * 0.5))
        K.esfera(sc, f"cab{k}", 0.09, K.mat("cab_p", (0.85, 0.65, 0.5), 0.6), (x, 13 + g * 0.9, 1.0 + g * 0.5))
    K.cilindro(sc, "poste_meta", 0.07, 3.0, K.mat("meta", (0.9, 0.15, 0.1), 0.4), (2.5, 0.4, 1.5))
    K.cielo(sc, "cloudy_vondelpark_4k.hdr", 0.9, 200)
    bpy.ops.object.light_add(type="SUN", rotation=(R(50), 0, R(-30))); s_ = bpy.context.object; s_.data.energy = 3.0; s_.data.color = (1.0, 0.93, 0.8)
    cam((0.3, -3.2, 1.4), (0.3, 12, 2.6), 24, 8.0, niebla_fuerza=0.0)
    CERCA = -100.0
elif ES == "bush":                     # monte australiano: tierra roja, eucaliptos de tronco blanco, rocas y la boca de una madriguera
    bpy.ops.mesh.primitive_plane_add(size=120, location=(0, 30, 0)); bpy.context.object.data.materials.append(C.pbr("tierra_r", "gravel_floor_02", escala=0.4, tinte=(0.75, 0.38, 0.2)))
    blanco = K.mat("euca_t", (0.85, 0.82, 0.75), 0.6); hoja = K.mat("euca_h", (0.25, 0.35, 0.2), 0.8)
    for k, (x, y) in enumerate(((-4.5, 10), (-2.0, 16), (3.8, 12), (6.0, 20), (-7, 22), (1.5, 26))):
        h = random.uniform(5, 8); K.cilindro(sc, f"euca{k}", 0.15, h, blanco, (x, y, h / 2), (R(random.uniform(-6, 6)), R(random.uniform(-6, 6)), 0))
        for c in range(14): K.esfera(sc, f"copa{k}{c}", random.uniform(0.35, 0.6), hoja, (x + random.uniform(-1.4, 1.4), y + random.uniform(-0.8, 0.8), h + random.uniform(-1.4, 0.8)), (1.4, 1.2, 0.6))
        for r_ in range(3): K.cilindro(sc, f"rama{k}{r_}", 0.05, 1.4, blanco, (x + (r_ - 1) * 0.5, y, h - 0.6), (0, R((r_ - 1) * 40), 0))
    for k in range(10):
        K.esfera(sc, f"roca_b{k}", random.uniform(0.3, 0.9), C.pbr("roca_b", "rock_boulder_dry", escala=1.5, tinte=(0.7, 0.5, 0.38)), (random.uniform(-7, 7), random.uniform(4, 24), 0), (1.4, 1, 0.7))
    for k in range(40):
        K.esfera(sc, f"mata{k}", random.uniform(0.15, 0.35), K.mat("mata_b", (0.45, 0.42, 0.2), 0.9), (random.uniform(-6, 6), random.uniform(2, 20), 0.05), (1.4, 1.4, 0.8))
    K.esfera(sc, "monticulo", 1.0, C.pbr("tierra_m", "gravel_floor_02", escala=0.5, tinte=(0.7, 0.35, 0.18)), (-1.6, 6.5, 0), (1.6, 1.2, 0.5))
    K.esfera(sc, "agujero", 0.42, K.mat("agujero", (0.02, 0.01, 0.01), 0.9), (-1.6, 5.6, 0.25), (1.2, 0.3, 0.8))
    K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 0.9)
    bpy.ops.object.light_add(type="SUN", rotation=(R(45), 0, R(-35))); s_ = bpy.context.object; s_.data.energy = 4.0; s_.data.color = (1.0, 0.88, 0.7)
    cam((0.3, -3.0, 1.4), (0, 20, 2.6), 24, 8.0, niebla=(0.9, 0.8, 0.7), niebla_ini=12.0, niebla_prof=80.0, niebla_fuerza=0.04)
    CERCA = -100.0
elif ES == "granja":                   # granja de Colorado, 1945: hierba, valla de madera, granero rojo, almiar, tocón con hacha
    bpy.ops.mesh.primitive_plane_add(size=120, location=(0, 30, 0)); bpy.context.object.data.materials.append(K.mat("hierba_g", (0.16, 0.26, 0.07), 0.9))
    K.caja(sc, "camino_g", (2.2, 40, 0.02), C.pbr("tierra_g", "gravel_floor_02", escala=0.5, tinte=(0.6, 0.48, 0.32)), (1.2, 20, 0.01), bisel=0.0)
    mad = C.pbr("valla_g", "wood_table_001", escala=1.0, tinte=(0.75, 0.62, 0.48))
    for k in range(16):
        K.caja(sc, f"poste_g{k}", (0.1, 0.1, 1.1), mad, (-8 + k * 1.1 if k < 8 else 2.6 + (k - 8) * 1.1, 4.0, 0.55), bisel=0.01)
    for z in (0.5, 0.9):
        K.caja(sc, f"tabla_gi{z}", (7.8, 0.05, 0.12), mad, (-4.15, 4.0, z), bisel=0.01); K.caja(sc, f"tabla_gd{z}", (7.8, 0.05, 0.12), mad, (6.45, 4.0, z), bisel=0.01)
    rojo = K.mat("granero", (0.5, 0.08, 0.05), 0.7); blanco = K.mat("marco_g", (0.92, 0.9, 0.85), 0.5)
    K.caja(sc, "granero", (6, 5, 4), rojo, (-5, 16, 2), bisel=0.05)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=4.4, depth=2.4, location=(-5, 16, 5.2), rotation=(0, 0, R(45))); t_ = bpy.context.object; t_.scale = (0.98, 0.82, 1); t_.data.materials.append(K.mat("tejado_g", (0.15, 0.13, 0.12), 0.6))
    K.caja(sc, "puerta_g", (2.2, 0.1, 2.8), blanco, (-5, 13.45, 1.4), bisel=0.02); K.caja(sc, "puerta_g2", (2.0, 0.12, 2.6), rojo, (-5, 13.42, 1.35), bisel=0.02)
    for d in (-1, 1): K.caja(sc, f"aspa_g{d}", (2.6, 0.13, 0.12), blanco, (-5, 13.38, 1.35), (0, R(d * 47), 0), bisel=0.01)
    K.caja(sc, "ventana_g", (1.0, 0.1, 0.8), blanco, (-5, 13.45, 3.6), bisel=0.02)
    paja = K.mat("paja_g", (0.8, 0.65, 0.3), 0.9)
    for k, (x, y) in enumerate(((3.5, 12), (5.5, 18))):
        K.esfera(sc, f"almiar{k}", 1.2, paja, (x, y, 0.6), (1.0, 1.0, 1.2))
    K.cilindro(sc, "silo", 1.3, 7, K.mat("silo", (0.7, 0.72, 0.74), 0.4, metal=0.6), (0.5, 24, 3.5)); K.esfera(sc, "silo_t", 1.3, K.mat("silo", (0.7, 0.72, 0.74), 0.4, metal=0.6), (0.5, 24, 7))
    for k in range(8):
        x = random.choice((-1, 1)) * random.uniform(8, 14); y = random.uniform(10, 30)
        K.cilindro(sc, f"tronco_g{k}", 0.2, 3, K.mat("tronco_g", (0.3, 0.2, 0.12), 0.8), (x, y, 1.5))
        for c in range(6): K.esfera(sc, f"copa_g{k}{c}", random.uniform(0.8, 1.3), K.mat("copa_g", (0.15, 0.3, 0.08), 0.8), (x + random.uniform(-1, 1), y + random.uniform(-0.6, 0.6), 3.6 + random.uniform(-0.5, 0.8)))
    K.cielo(sc, "cloudy_vondelpark_4k.hdr", 0.9, 200)
    bpy.ops.object.light_add(type="SUN", rotation=(R(50), 0, R(-30))); s_ = bpy.context.object; s_.data.energy = 3.2; s_.data.color = (1.0, 0.92, 0.78)
    cam((0.3, -3.2, 1.4), (0.3, 14, 2.4), 24, 8.0, niebla=(0.85, 0.85, 0.8), niebla_ini=15.0, niebla_prof=90.0, niebla_fuerza=0.03)
    CERCA = -100.0
elif ES == "oceano":                   # alta mar (toma a: noche helada con estrellas · b: día gris de guerra, 1916)
    noche = TOMA == "a"
    bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 100, 0)); o = bpy.context.object
    bpy.ops.object.modifier_add(type="SUBSURF"); o.modifiers[0].levels = 0
    agua = K.mat("agua_o", (0.005, 0.02, 0.05) if noche else (0.05, 0.1, 0.13), 0.08)
    b_ = agua.node_tree.nodes["Principled BSDF"]; nt = agua.node_tree
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 60.0; nz.inputs["Detail"].default_value = 6.0
    bm = nt.nodes.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = 0.35
    nt.links.new(nz.outputs["Fac"], bm.inputs["Height"]); nt.links.new(bm.outputs["Normal"], b_.inputs["Normal"])
    o.data.materials.append(agua)
    if noche:
        w = bpy.data.worlds.new("noche"); sc.world = w; wn = w.node_tree
        vz = wn.nodes.new("ShaderNodeTexVoronoi"); vz.inputs["Scale"].default_value = 420.0
        rmp = wn.nodes.new("ShaderNodeValToRGB"); rmp.color_ramp.elements[0].position = 0.0; rmp.color_ramp.elements[1].position = 0.035
        rmp.color_ramp.elements[0].color = (1, 1, 1, 1); rmp.color_ramp.elements[1].color = (0, 0, 0, 1)
        mx = wn.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"
        tc = wn.nodes.new("ShaderNodeTexCoord"); sep = wn.nodes.new("ShaderNodeSeparateXYZ"); wn.links.new(tc.outputs["Generated"], sep.inputs[0])
        grad = wn.nodes.new("ShaderNodeValToRGB"); grad.color_ramp.elements[0].color = (0.04, 0.07, 0.16, 1); grad.color_ramp.elements[1].color = (0.0, 0.005, 0.02, 1)
        grad.color_ramp.elements[0].position = 0.5; grad.color_ramp.elements[1].position = 0.62
        wn.links.new(sep.outputs["Z"], grad.inputs[0]); wn.links.new(vz.outputs["Distance"], rmp.inputs[0])
        ad = wn.nodes.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; ad.inputs[0].default_value = 0.9
        wn.links.new(grad.outputs["Color"], ad.inputs[6]); wn.links.new(rmp.outputs["Color"], ad.inputs[7])
        wn.links.new(ad.outputs[2], wn.nodes["Background"].inputs["Color"]); wn.nodes["Background"].inputs["Strength"].default_value = 1.0
        bpy.ops.object.light_add(type="SUN", rotation=(R(70), 0, R(20))); s_ = bpy.context.object; s_.data.energy = 0.5; s_.data.color = (0.6, 0.7, 1.0)
        K.esfera(sc, "luna_o", 3.0, K.mat("luna_o", (1, 1, 0.9), 0.5), (-30, 160, 30))
        lm = bpy.data.materials["luna_o"].node_tree.nodes["Principled BSDF"]; lm.inputs["Emission Color"].default_value = (1, 0.97, 0.85, 1); lm.inputs["Emission Strength"].default_value = 4.0
        cam((0.0, -3.0, 1.6), (0, 30, 2.6), 24, 8.0, niebla=(0.02, 0.04, 0.08), niebla_ini=30.0, niebla_prof=200.0, niebla_fuerza=0.15)
    else:
        K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 0.7)
        bpy.ops.object.light_add(type="SUN", rotation=(R(50), 0, R(30))); s_ = bpy.context.object; s_.data.energy = 2.0; s_.data.color = (0.95, 0.95, 1.0)
        cam((0.0, -3.0, 1.6), (0, 30, 2.6), 24, 8.0, niebla=(0.6, 0.65, 0.7), niebla_ini=20.0, niebla_prof=160.0, niebla_fuerza=0.25)
    CERCA = -100.0
elif ES == "zanzibar":                 # Zanzíbar, 1896: muelle de piedra, bahía, palacio blanco con torre del reloj y palmeras
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 1, 0)); bpy.context.object.data.materials.append(C.pbr("muelle_z", "cobblestone_floor_08", escala=0.6, tinte=(0.85, 0.78, 0.65)))
    bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 120, -0.3)); bpy.context.object.data.materials.append(K.mat("bahia", (0.05, 0.22, 0.28), 0.1))
    K.caja(sc, "borde_muelle", (30, 0.4, 0.35), C.pbr("borde_z", "concrete_wall_008", escala=1.0, tinte=(0.8, 0.75, 0.65)), (0, 16, -0.1), bisel=0.02)
    bl = C.pbr("palacio", "plastered_wall_04", escala=1.0, tinte=(0.98, 0.95, 0.88)); verde = K.mat("persiana", (0.15, 0.35, 0.25), 0.6)
    px, py = -5.5, 24.0
    K.caja(sc, "palacio", (12, 6, 7), bl, (px, py, 3.5), bisel=0.05)
    for f in range(3):
        for c in range(7):
            K.caja(sc, f"vent{f}{c}", (0.8, 0.1, 1.2), verde, (px - 4.8 + c * 1.6, py - 3.02, 1.4 + f * 2.1), bisel=0.02)
    for c in range(8): K.cilindro(sc, f"col_p{c}", 0.18, 7, bl, (px - 5.6 + c * 1.6, py - 3.6, 3.5))
    K.caja(sc, "balcon", (12.6, 1.2, 0.2), bl, (px, py - 3.4, 3.6), bisel=0.02)
    K.caja(sc, "torre", (2.6, 2.6, 6), bl, (px + 3, py, 10), bisel=0.05)
    K.cilindro(sc, "esfera_reloj", 0.9, 0.12, K.mat("esfera_z", (0.95, 0.93, 0.85), 0.4), (px + 3, py - 1.36, 11), (R(90), 0, 0))
    K.caja(sc, "cupula", (2.8, 2.8, 0.4), K.mat("techo_z", (0.55, 0.15, 0.1), 0.5), (px + 3, py, 13.2), bisel=0.08)
    K.cilindro(sc, "mastil_z", 0.06, 4, K.mat("mastil_z", (0.3, 0.3, 0.3), 0.4), (px + 3, py, 15.2))
    K.caja(sc, "bandera_z", (1.6, 0.03, 1.0), K.mat("bandera_r", (0.75, 0.05, 0.05), 0.7), (px + 3.85, py, 16.6), bisel=0.0)
    for k in range(5):
        K.caja(sc, f"casa{k}", (random.uniform(3, 5), 4, random.uniform(3, 5)), C.pbr("casas_z", "plastered_wall_04", escala=1.0, tinte=(0.9, 0.82, 0.68)), (2 + k * 5, 40 + random.uniform(-2, 2), 2), bisel=0.05)
    tronco = K.mat("palma_t", (0.45, 0.35, 0.22), 0.8); hoja = K.mat("palma_h", (0.15, 0.38, 0.1), 0.7)
    for k, (x, y) in enumerate(((-3.2, 20), (5, 24), (-14.5, 26), (9, 34))):
        h = random.uniform(5, 7)
        for i in range(8): K.cilindro(sc, f"palma{k}_{i}", 0.17 - i * 0.01, h / 8 + 0.05, tronco, (x + 0.06 * i * i / 8, y, h / 16 + i * h / 8))
        for f in range(8):
            a_ = f * 0.785; K.caja(sc, f"hoja{k}{f}", (2.4, 0.5, 0.06), hoja, (x + 0.5 + math.cos(a_) * 1.1, y + math.sin(a_) * 1.1, h - 0.45), (math.sin(a_) * R(30), -math.cos(a_) * R(30), a_), bisel=0.02)
    K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 1.1)
    bpy.ops.object.light_add(type="SUN", rotation=(R(40), 0, R(-40))); s_ = bpy.context.object; s_.data.energy = 4.0; s_.data.color = (1.0, 0.9, 0.75)
    cam((0.3, -3.2, 1.6), (0.3, 20, 4.6), 24, 8.0, niebla=(0.85, 0.85, 0.82), niebla_ini=20.0, niebla_prof=120.0, niebla_fuerza=0.05)
    CERCA = -100.0
elif ES == "costa":                    # costa primitiva, hace 400 millones de años: roca desnuda, charcas, mar, volcán; NI UN ÁRBOL
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 20, 0)); g = bpy.context.object
    g.data.materials.append(C.pbr("roca_c", "aerial_rocks_02", escala=0.25, tinte=(0.55, 0.5, 0.45)))
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 70, -0.05)); bpy.context.object.data.materials.append(K.mat("mar_c", (0.03, 0.1, 0.12), 0.05))
    for k in range(14):
        x = random.uniform(-6, 6); y = random.uniform(2, 25)
        K.esfera(sc, f"roca{k}", random.uniform(0.3, 1.2), C.pbr("bol_c", "rock_boulder_dry", escala=1.5, tinte=(0.45, 0.42, 0.4)), (x, y, 0), (1.3, 1, 0.6))
    for k in range(30):
        K.esfera(sc, f"musgo{k}", random.uniform(0.08, 0.25), K.mat("musgo_c", (0.06, 0.1, 0.03), 0.9), (random.uniform(-4, 4), random.uniform(1.5, 14), 0), (1.5, 1, 0.25))
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=14, radius2=2, depth=9, location=(-18, 90, 4.0)); bpy.context.object.data.materials.append(K.mat("volcan", (0.18, 0.15, 0.14), 0.9))
    K.cielo(sc, "kloofendal_overcast_puresky_2k.hdr", 0.75)
    bpy.ops.object.light_add(type="SUN", rotation=(R(55), 0, R(30))); s_ = bpy.context.object; s_.data.energy = 2.0; s_.data.color = (1.0, 0.9, 0.78)
    cam((0.3, -3.0, 1.4), (0, 20, 2.0), 24, 8.0, niebla=(0.7, 0.72, 0.75), niebla_ini=15.0, niebla_prof=90.0, niebla_fuerza=0.04)
    CERCA = -100.0
elif ES == "mar":                      # fondo marino: arena, rocas, rayos de luz, azul profundo (toma a: luz · b: oscuro)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 20, 0)); bpy.context.object.data.materials.append(C.pbr("arena_m", "gravel_floor_02", escala=0.4, tinte=(0.75, 0.7, 0.55)))
    for k in range(16):
        K.esfera(sc, f"roca_m{k}", random.uniform(0.3, 1.4), C.pbr("roca_mm", "rock_boulder_dry", escala=1.5, tinte=(0.35, 0.4, 0.38)), (random.uniform(-7, 7), random.uniform(3, 25), 0), (1.4, 1, 0.7))
    for k in range(12):
        x = random.uniform(-4, 4); y = random.uniform(2, 12)
        for h in range(5): K.cilindro(sc, f"alga{k}_{h}", 0.03, 0.4, K.mat("alga", (0.1, 0.3, 0.12), 0.6), (x + 0.05 * math.sin(h), y, 0.2 + h * 0.38), (R(8 * math.sin(h + k)), 0, 0))
    claro = TOMA != "b"
    for k in range(0):                 # (rayos de luz: se dibujan en 2D, suaves)
        rm = K.mat(f"rayo_m{k}", (0.6, 0.85, 1.0), 0.5); b_ = rm.node_tree.nodes["Principled BSDF"]
        b_.inputs["Emission Color"].default_value = (0.5, 0.8, 1.0, 1); b_.inputs["Emission Strength"].default_value = 0.6 if claro else 0.15; b_.inputs["Alpha"].default_value = 0.12
        K.caja(sc, f"rayo{k}", (0.5, 0.02, 16), rm, (-5 + k * 1.7, 10 + k * 1.5, 7), (0, R(12), 0), bisel=0.0)
    w = bpy.data.worlds.new("agua"); sc.world = w; w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.01, 0.06, 0.12, 1) if claro else (0.0, 0.015, 0.04, 1)
    w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
    bpy.ops.object.light_add(type="SUN", rotation=(R(15), 0, 0)); s_ = bpy.context.object; s_.data.energy = 2.5 if claro else 0.6; s_.data.color = (0.6, 0.85, 1.0)
    cam((0.0, -3.0, 1.5), (0, 20, 2.5), 24, 8.0, niebla=(0.02, 0.12, 0.2) if claro else (0.0, 0.03, 0.07), niebla_ini=2.0, niebla_prof=22.0, niebla_fuerza=0.5)
    CERCA = -100.0
if ES == "trigal":
    CERCA = K.arg('--cerca', 3.0)
K.render_capas(sc, OUT, cerca=K.arg('--cerca', CERCA), lejos=K.arg('--lejos', 30.0))
