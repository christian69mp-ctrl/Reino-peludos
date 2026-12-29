"""Fauna realista procedural para los fondos de cine (Blender, Cycles). Solo modelado y materiales por código.
pinguino_rey(sc, loc, rot_z, altura, inclina, mirar) → objeto raíz (vacío) con todas las piezas emparentadas.
El cuerpo es una malla deformada a mano (forma de lágrima del pingüino rey), con plumaje por sombreado:
espalda gris pizarra con brillo satinado, pecho blanco con degradado amarillo, manchas naranjas de las orejas
y pico largo negro con la franja naranja. El pelo corto (partículas) da textura de pluma de cerca."""
import bpy, bmesh, math
from mathutils import Vector


def _mat_plumaje(nombre="plumaje_pinguino"):
    if nombre in bpy.data.materials: return bpy.data.materials[nombre]
    m = bpy.data.materials.new(nombre); nt = m.node_tree; N = nt.nodes; L = nt.links; b = N["Principled BSDF"]
    geo = N.new("ShaderNodeNewGeometry"); tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
    nrm = N.new("ShaderNodeSeparateXYZ"); vt = N.new("ShaderNodeVectorTransform"); vt.vector_type = "NORMAL"; vt.convert_from = "WORLD"; vt.convert_to = "OBJECT"
    L.new(geo.outputs["Normal"], vt.inputs[0]); L.new(vt.outputs[0], nrm.inputs[0])
    ruido = N.new("ShaderNodeTexNoise"); ruido.inputs["Scale"].default_value = 9; L.new(tc.outputs["Object"], ruido.inputs["Vector"])
    ad = N.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; ad.inputs[1].default_value = 0.12
    L.new(ruido.outputs["Fac"], ad.inputs[0]); L.new(nrm.outputs["Y"], ad.inputs[2])
    rp = N.new("ShaderNodeMapRange"); rp.inputs["From Min"].default_value = -0.3; rp.inputs["From Max"].default_value = -0.55
    L.new(ad.outputs[0], rp.inputs["Value"])
    cab = N.new("ShaderNodeMapRange"); cab.inputs["From Min"].default_value = 0.80; cab.inputs["From Max"].default_value = 0.76
    L.new(sep.outputs["Z"], cab.inputs["Value"])                       # la cabeza es negra entera
    mk = N.new("ShaderNodeMath"); mk.operation = "MULTIPLY"; L.new(rp.outputs[0], mk.inputs[0]); L.new(cab.outputs[0], mk.inputs[1])
    rp = mk
    zr = N.new("ShaderNodeMapRange"); zr.inputs["From Min"].default_value = 0.58; zr.inputs["From Max"].default_value = 0.76
    L.new(sep.outputs["Z"], zr.inputs["Value"])
    blanco = N.new("ShaderNodeMix"); blanco.data_type = "RGBA"; L.new(zr.outputs[0], blanco.inputs[0])
    blanco.inputs[6].default_value = (0.86, 0.85, 0.82, 1); blanco.inputs[7].default_value = (1.0, 0.62, 0.12, 1)
    esp = N.new("ShaderNodeMix"); esp.data_type = "RGBA"; L.new(rp.outputs[0], esp.inputs[0])
    esp.inputs[6].default_value = (0.03, 0.035, 0.045, 1); L.new(blanco.outputs[2], esp.inputs[7])
    L.new(esp.outputs[2], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.55
    try: b.inputs["Sheen Weight"].default_value = 0.6; b.inputs["Sheen Roughness"].default_value = 0.35
    except Exception: pass
    vor = N.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 140; L.new(tc.outputs["Object"], vor.inputs["Vector"])   # escamas de pluma
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; bp.inputs["Distance"].default_value = 0.002
    L.new(vor.outputs["Distance"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def _mat(nombre, color, rough=0.4, sheen=0.0):
    if nombre in bpy.data.materials: return bpy.data.materials[nombre]
    m = bpy.data.materials.new(nombre); b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1); b.inputs["Roughness"].default_value = rough
    try: b.inputs["Sheen Weight"].default_value = sheen
    except Exception: pass
    return m


PERFIL = [(0, 0.0), (0.03, 0.09), (0.12, 0.155), (0.33, 0.175), (0.52, 0.155), (0.66, 0.11), (0.74, 0.083),
          (0.80, 0.088), (0.87, 0.094), (0.93, 0.082), (0.975, 0.05), (1.0, 0.0)]


def _radio(z):
    for (z0, r0), (z1, r1) in zip(PERFIL, PERFIL[1:]):
        if z <= z1:
            u = (z - z0) / (z1 - z0); u = u * u * (3 - 2 * u); return r0 + (r1 - r0) * u
    return 0.0


def _malla_cuerpo(nombre, alto):
    """Silueta del pingüino rey (perfil por alturas, normalizado a 1): base ancha, cuello fino, cabeza redonda
    algo adelantada; frente en −Y."""
    m = bpy.data.meshes.new(nombre); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=48, radius=1.0)
    for v in bm.verts:
        z = (v.co.z + 1) / 2; r = _radio(z); h = math.hypot(v.co.x, v.co.y)
        a = math.atan2(v.co.y, v.co.x)
        v.co.x = math.cos(a) * r * (h / max(h, 1e-6)) * (1 if h > 1e-6 else 0)
        v.co.y = math.sin(a) * r * 0.9 * (1 if h > 1e-6 else 0)
        if z > 0.72: v.co.y -= 0.03 * min(1, (z - 0.72) / 0.1)        # cabeza adelantada
        if math.sin(a) < 0 and 0.12 < z < 0.6: v.co.y += 0.025 * math.sin((z - 0.12) / 0.48 * math.pi) * math.sin(a)   # pecho
        v.co.z = z
    bm.to_mesh(m); bm.free()
    for p in m.polygons: p.use_smooth = True
    return m


def pinguino_rey(sc, loc=(0, 0, 0), rot_z=0.0, altura=0.95, inclina=0.0, mirar=0.0, plumas=False, nombre="pinguino"):
    raiz = bpy.data.objects.new(nombre, None); sc.collection.objects.link(raiz)
    raiz.location = loc; raiz.rotation_euler = (inclina, 0, rot_z); raiz.scale = (altura,) * 3
    pl = _mat_plumaje(); negro = _mat("pico_negro", (0.02, 0.02, 0.025), 0.25)
    naranja = _mat("naranja_pinguino", (1.0, 0.55, 0.04), 0.45, 0.4); pata = _mat("pata_pinguino", (0.05, 0.05, 0.06), 0.6)

    def hijo(o, padre=raiz):
        sc.collection.objects.link(o); o.parent = padre; return o
    cuerpo = hijo(bpy.data.objects.new(nombre + "_cuerpo", _malla_cuerpo(nombre + "_m", altura))); cuerpo.data.materials.append(pl)
    cuerpo.modifiers.new("s", "SUBSURF").levels = 1
    cab = bpy.data.objects.new(nombre + "_cab", None); hijo(cab); cab.location = (0, -0.03, 0.87); cab.rotation_euler = (0, 0, mirar)
    # pico: cono largo y curvo, negro con franja naranja abajo
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.028, radius2=0.003, depth=0.25, location=(0, 0, 0)); pico = bpy.context.object
    sc.collection.objects.unlink(pico); hijo(pico, cab); pico.location = (0, -0.2, -0.018); pico.rotation_euler = (math.radians(98), 0, 0); pico.scale = (0.8, 1.0, 1)
    pico.data.materials.append(negro); pico.modifiers.new("b", "SIMPLE_DEFORM").deform_method = "BEND"; pico.modifiers["b"].angle = math.radians(-22)
    for p in pico.data.polygons: p.use_smooth = True
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.03, location=(0, 0, 0)); fr = bpy.context.object; sc.collection.objects.unlink(fr); hijo(fr, cab)
    fr.location = (0, -0.17, -0.03); fr.scale = (0.6, 2.6, 0.32); fr.data.materials.append(naranja)
    for sx in (-1, 1):                                            # manchas naranjas de las orejas (cuña bajo la piel)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(0, 0, 0)); o = bpy.context.object; sc.collection.objects.unlink(o); hijo(o, cab)
        o.location = (sx * 0.074, 0.01, -0.035); o.scale = (0.42, 0.75, 1.7); o.rotation_euler = (0.3, 0, sx * 0.3); o.data.materials.append(naranja)
        for p in o.data.polygons: p.use_smooth = True
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.012, location=(0, 0, 0)); ojo = bpy.context.object; sc.collection.objects.unlink(ojo); hijo(ojo, cab)
        ojo.location = (sx * 0.062, -0.06, 0.012); ojo.data.materials.append(_mat("ojo_pinguino", (0.01, 0.01, 0.01), 0.05))
        # aletas
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(0, 0, 0)); al = bpy.context.object; sc.collection.objects.unlink(al); hijo(al)
        al.location = (sx * 0.165, 0.01, 0.40); al.scale = (0.1, 0.35, 1.1); al.rotation_euler = (0.05, sx * 0.12, 0); al.data.materials.append(_mat("aleta_pinguino", (0.03, 0.035, 0.045), 0.5, 0.6))
        for p in al.data.polygons: p.use_smooth = True
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(0, 0, 0)); pt = bpy.context.object; sc.collection.objects.unlink(pt); hijo(pt)
        pt.location = (sx * 0.06, -0.06, 0.008); pt.scale = (0.8, 1.4, 0.2); pt.data.materials.append(pata)
    if plumas:                                                    # plumón corto: textura de pluma real a media distancia
        ps = cuerpo.modifiers.new("plumon", "PARTICLE_SYSTEM").particle_system.settings
        ps.type = "HAIR"; ps.count = 9000; ps.hair_length = 0.012; ps.child_type = "NONE"
        ps.display_step = 2; ps.render_step = 2; ps.root_radius = 0.6; ps.tip_radius = 0.1
        ps.material = 1
    return raiz
