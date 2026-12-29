"""Portadas del estilo nuevo (D-087): imagen realista del reel (plano de Blender graduado y encuadrado en el objeto)
+ gags 2D + Jager pequeño en la esquina (o sin él) + titular grande. El feed se ordena por color: marco y titular
en el color del ciclo A→B→C (naranja, azul, turquesa), en orden de publicación. Zona segura del feed de Instagram:
recorte 3:4 central (y 240-1680), así que titular y objeto van dentro.
Uso: python3 tools/portadas_cine.py [id ...] [--sin-jager]"""
import os, sys
import cairo
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R); sys.path.insert(0, f"{R}/tools")
os.environ.setdefault("NO_CHDIR", "1")
from jager import Pose, pose, draw_jager, rig  # noqa: E402
from portadas_t3 import COL, FB, INK, WHITE, YEL  # noqa: E402
import shorts_nativos as SN  # noqa: E402
import t4_comun as TC  # noqa: E402
rig.JERSEY_NAME = ""
W, H = 1080, 1920
JAGER = "--sin-jager" not in sys.argv
OUT = f"{R}/salida/reels_t3/portadas_cine"; os.makedirs(OUT, exist_ok=True)
F3D = f"{R}/fondos3d"


def p_pinguino(ctx):                   # silueta del «general» con su boina 3D: no desvela, engancha
    import sn_t4_01_pinguino as PING
    TC.sprite(ctx, "pinguino_pie", 470, 1330, 0.95, False, 1.0)
    PING.boina(ctx, "pinguino_pie", 470, 1330, 0.95, False, 1.0)
    PING.medallas(ctx, "pinguino_pie", 470, 1330, 0.95, False, 1.0)


def p_correo(ctx):                     # el paquete con agujeros para respirar, a punto de abrirse
    SN.sombra_contacto(ctx, 440, 1330, 300, 0.6)
    TC.sprite(ctx, "paquete_cerrado", 440, 1330, 1.15, rot=-0.04)


def p_plastilina(ctx):                 # masa gris y bolas de colores: «no se inventó para jugar»
    TC.sprite(ctx, "masa_a", 300, 1420, 1.6)
    for k, c in enumerate(("rojo", "azul", "amarillo")):
        TC.sprite(ctx, f"bola_{c}", 520 + k * 120, 1440 + (k % 2) * 30, 0.9)


def p_cuervos(ctx):                    # bandada a contraluz sobre el parque: no desvela, engancha
    for k, (x, y, sc) in enumerate(((300, 830, 0.6), (560, 700, 0.45), (160, 640, 0.38), (760, 600, 0.32), (430, 560, 0.3))):
        TC.sprite(ctx, "cuervo_vuela1" if k % 2 else "cuervo_vuela2", x, y, sc, k % 2 == 1, 1.0)
    TC.sprite(ctx, "cuervo_pie", 420, 1330, 0.8, False, 1.0)


def p_ratas(ctx):                      # silueta boca arriba con el guante haciéndole cosquillas
    TC.sprite(ctx, "rata_salta", 380, 1230, 1.5, True, 1.0)
    TC.sprite(ctx, "dedo_a", 640, 1200, 1.3, rot=-1.1)


def p_rayos(ctx):                      # nubarrón cargado justo encima de él (el rayo no se ve: engancha)
    TC.sprite(ctx, "nube_a", 520, 860, 1.7)
    TC.sprite(ctx, "nube_b", 760, 800, 1.2)
    TC.sprite(ctx, "zapato_a", 420, 1300, 1.3, rot=-0.2)


def p_ketchup(ctx):                    # el frasco misterioso de botica a contraluz, con sus píldoras
    TC.sprite(ctx, "frasco_ambar", 400, 1240, 2.2, False, 1.0)
    for k in range(5):
        TC.sprite(ctx, "pastilla_a", 560 + k * 45, 1245 - (k % 2) * 8, 1.6)


def p_guisantes(ctx):                  # ráfaga de «algo» contra la ventana y el despertador apartado
    for k in range(4):
        TC.sprite(ctx, "guisante_a", 600 + k * 40, 720 + k * 110, 2.2, False, 1.0)
    TC.sprite(ctx, "despertador_b", 330, 1800, 2.2, rot=-0.3)


def p_burbujas(ctx):                   # la lámina misteriosa colgada en la pared como papel pintado
    TC.sprite(ctx, "lamina_a", 400, 1560, 1.8, False, 1.0)


def p_eiffel(ctx):                     # algo gigantesco tapado con la lona, y los fajos del timo
    TC.sprite(ctx, "lona_a", 520, 1120, 1.3)
    TC.sprite(ctx, "fajo_a", 360, 1860, 1.7, rot=-0.1)
    TC.sprite(ctx, "contrato_a", 190, 1580, 0.8, rot=-0.2)


def p_tiburon(ctx):                    # una sombra enorme en la penumbra y el primer árbol
    for _ in range(3):
        TC.sprite(ctx, "tiburon_sombra", 520, 1300, 0.85, flip=True)
    TC.sprite(ctx, "arbol_a", 300, 1880, 0.9)


def p_conejos(ctx):                    # la polvareda del «ejército» se le echa encima; el bicornio sale volando
    import sn_t5_03_conejos as CJ
    CJ.polvo(ctx, 0.7, -150, 700, 1650, 0.95, 1.3); CJ.polvo(ctx, 2.0, -100, 600, 1420, 0.85, 1.1)
    TC.sprite(ctx, "jaula_a", 270, 1760, 0.9)
    TC.sprite(ctx, "bicornio_a", 690, 1120, 0.75, rot=-0.45)


def p_cleopatra(ctx):                  # la silueta de la reina con su corona delante de las pirámides
    TC.sprite(ctx, "reina_a", 320, 1860, 1.55, sil=1.0)


def p_baile(ctx):                      # la plaza llena de siluetas que no pueden parar
    import sn_t5_05_baile as BA
    BA.gente(ctx, 0.3, 22, 1.0, x_hueco=800)


def p_jinete(ctx):                     # el caballo cruzando la meta y la copa
    TC.sprite(ctx, "caballo_a", 420, 1620, 1.4)
    TC.sprite(ctx, "copa_a", 250, 1860, 0.9)


def p_wombat(ctx):                     # la roca con los cubitos misteriosos
    TC.sprite(ctx, "cubos_a", 370, 1830, 2.0)


def p_pulpo(ctx):                      # tres corazones azules latiendo en la penumbra
    for x, y in ((300, 1330), (560, 1270), (430, 1560)):
        TC.sprite(ctx, "corazon_a", x, y, 1.7)


def p_pollo(ctx):                      # el tocón con el hacha y la silueta del pollo sin cabeza
    TC.sprite(ctx, "tocon_a", 300, 1880, 1.3)
    TC.sprite(ctx, "pollo_d", 470, 1760, 1.35, sil=1)


def p_violet(ctx):                     # el transatlántico hundiéndose y ella a salvo en el bote
    TC.sprite(ctx, "transatlantico_b", 430, 1330, 1.0)
    TC.sprite(ctx, "camarera_b", 330, 1560, 0.8)
    TC.sprite(ctx, "lancha_a", 330, 1620, 1.0)


def p_medusa(ctx):                     # silueta de la medusa con halo rosa y el reloj de arena
    import cairo as _c
    g = _c.RadialGradient(400, 1250, 0, 400, 1250, 520); g.add_color_stop_rgba(0, 1.0, 0.55, 0.8, 0.6); g.add_color_stop_rgba(1, 1.0, 0.55, 0.8, 0)
    ctx.save(); ctx.set_source(g); ctx.arc(400, 1250, 520, 0, 6.3); ctx.fill(); ctx.restore()
    TC.sprite(ctx, "medusa_a", 400, 1560, 1.7, sil=1)
    TC.sprite(ctx, "reloj_arena_a", 640, 1880, 0.85)


def p_zanzibar(ctx):                   # el gran reloj marcando 9:40 y la flota humeando detrás
    import math as _m
    import cairo as _c
    for k, (x, y, sc) in enumerate(((620, 1180, 0.4), (200, 1200, 0.5), (900, 1215, 0.55))):
        TC.sprite(ctx, "acorazado_a", x, y, sc)
    ctx.save()
    for k in range(7):
        ctx.set_source_rgba(0.22, 0.2, 0.2, 0.5); ctx.arc(330 + 40 * _m.sin(k * 2.1) + k * 15, 1000 - k * 70, 70 + k * 18, 0, 6.3); ctx.fill()
    ctx.restore()
    x, y, s = 400, 1400, 1.7
    TC.sprite(ctx, "reloj_pared_a", x, y, s)
    R_ = 170 * s
    ctx.save(); ctx.set_line_cap(1); ctx.set_source_rgb(0.08, 0.08, 0.08)
    for ang, L, w in ((9 + 40 / 60) / 12 * 2 * _m.pi, 0.5, 14), (40 / 60 * 2 * _m.pi, 0.78, 9):
        ctx.set_line_width(w * s); ctx.move_to(x, y); ctx.line_to(x + _m.sin(ang) * R_ * L, y - _m.cos(ang) * R_ * L); ctx.stroke()
    ctx.set_source_rgb(0.75, 0.1, 0.1); ctx.arc(x, y, 9 * s, 0, 6.3); ctx.fill(); ctx.restore()


def p_hipo(ctx):                       # el granjero en silueta dando un respingo y el calendario 1922 → 1990
    TC.sprite(ctx, "granjero_c", 330, 1860, 1.0, sil=1)
    TC.sprite(ctx, "calendario_a", 650, 1180, 1.2, rot=-0.08)
    TC.st("1922", 650, 1140, 105, TC.WHITE, -5, (0.85, 0.1, 0.1))(ctx, 1.0)
    TC.st("1990", 650, 1310, 105, TC.WHITE, 4, (0.1, 0.1, 0.12))(ctx, 1.0)


def p_mantis(ctx):                     # galera mantis en silueta con halo verde, golpe con destello y estallido
    import cairo as _c
    x, y, sc = 560, 1700, 0.85
    g = _c.RadialGradient(x, y - 120, 0, x, y - 120, 460); g.add_color_stop_rgba(0, 0.3, 1.0, 0.6, 0.5); g.add_color_stop_rgba(1, 0.3, 1.0, 0.6, 0)
    ctx.save(); ctx.set_source(g); ctx.arc(x, y - 120, 460, 0, 7); ctx.fill(); ctx.restore()
    px, py = x - 480 * sc, y - 110 * sc
    g = _c.RadialGradient(px, py, 0, px, py, 240); g.add_color_stop_rgba(0, 1, 1, 0.9, 1); g.add_color_stop_rgba(0.35, 1, 0.7, 0.2, 0.8); g.add_color_stop_rgba(1, 1, 0.4, 0.1, 0)
    ctx.save(); ctx.set_source(g); ctx.arc(px, py, 240, 0, 7); ctx.fill(); ctx.restore()
    TC.sprite(ctx, "mantis_b", x, y, sc, sil=1)
    TC.burbuja_pop(ctx, px, py, 1.3, 0.2, 0.0)


def p_tardigrado(ctx):                 # la cápsula en órbita con el tardígrado en silueta pegado por fuera, con halo
    import cairo as _c
    x, y, sc = 400, 1230, 1.15
    TC.sprite(ctx, "capsula_a", x, y, sc)
    tx, ty = x + 95 * sc, y + 10 * sc
    g = _c.RadialGradient(tx, ty, 0, tx, ty, 120); g.add_color_stop_rgba(0, 0.6, 1.0, 0.8, 0.8); g.add_color_stop_rgba(1, 0.6, 1.0, 0.8, 0)
    ctx.save(); ctx.set_source(g); ctx.arc(tx, ty, 120, 0, 7); ctx.fill(); ctx.restore()
    TC.sprite(ctx, "tardigrado_a", tx, ty + 30, 0.2, sil=1)


def p_einstein(ctx):                   # la silueta del peinado famoso con halo y el cerebro brillando junto a un tarro
    import cairo as _c
    x, y = 360, 1880
    g = _c.RadialGradient(x, y - 360, 0, x, y - 360, 420); g.add_color_stop_rgba(0, 1.0, 0.85, 0.5, 0.65); g.add_color_stop_rgba(1, 1.0, 0.85, 0.5, 0)
    ctx.save(); ctx.set_source(g); ctx.arc(x, y - 360, 420, 0, 7); ctx.fill(); ctx.restore()
    TC.sprite(ctx, "genio_a", x, y + 80, 1.35, sil=1)
    g = _c.RadialGradient(600, 1180, 0, 600, 1180, 300); g.add_color_stop_rgba(0, 1.0, 0.6, 0.7, 0.7); g.add_color_stop_rgba(1, 1.0, 0.6, 0.7, 0)
    ctx.save(); ctx.set_source(g); ctx.arc(600, 1180, 300, 0, 7); ctx.fill(); ctx.restore()
    TC.sprite(ctx, "cerebro_a", 600, 1260, 1.7)


def p_oxford(ctx):                     # el edificio a oscuras bajo las estrellas y el templo azteca en pequeño, con «1096» frente a «1325»
    import cairo as _c
    g = _c.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgba(0, 0.03, 0.04, 0.12, 0.6); g.add_color_stop_rgba(0.6, 0.01, 0.01, 0.04, 0.8); g.add_color_stop_rgba(1, 0.01, 0.01, 0.03, 0.75)
    ctx.save(); ctx.set_source(g); ctx.paint(); ctx.set_source_rgba(1, 1, 0.95, 0.9)
    for k in range(40): ctx.arc((k * 197) % 1080, (k * 83) % 600 + 40, 2 + k % 3, 0, 7); ctx.fill()
    ctx.restore()
    TC.sprite(ctx, "piramide_a", 280, 1760, 0.9)
    TC.st("1325", 280, 1400, 100, (0.4, 0.9, 0.6), -4)(ctx, 1.0)
    TC.st("1096", 560, 1180, 130, TC.WHITE, 4, (0.85, 0.1, 0.1))(ctx, 1.0)


def p_emus(ctx):                       # el «enemigo» a contraluz: la portada no desvela, engancha
    TC.sprite(ctx, "emu_pie", 430, 1300, 0.78, False, 1.0)


# orden de publicación y color del ciclo: (id, color, titular, plano, (fx, fy, zoom), gags, pose, expresión, x de Jager)
PORT = [
    ("t4_01_pinguino", "A", ["TIENE MÁS RANGO", "QUE TÚ"], "t4_01_pinguino/01_recinto_vacio", (540, 1050, 1.1), p_pinguino, "saludo", "nervioso", 830),
    ("t4_03_plastilina", "A", ["NO SE INVENTÓ", "PARA JUGAR"], "t4_bodegones/plastilina_a", (540, 1000, 1.05), p_plastilina, "jarras", "picaro", 860),
    ("t4_04_correo", "B", ["A LA ABUELA", "LE LLEGÓ ESTO"], "t4_escenarios/correos_b", (540, 1060, 1.05), p_correo, "sorpresa", "flipando", 830),
    ("t4_10_cuervos", "B", ["SI LO MOLESTAS", "TE RECUERDA AÑOS"], "t4_escenarios/parque_a", (540, 1000, 1.06), p_cuervos, "encogerse", "asustado", 820),
    ("t4_05_ratas", "C", ["SE RÍE CON", "COSQUILLAS"], "t4_escenarios/lab_a", (500, 1080, 1.2), p_ratas, "shh", "picaro", 840),
    ("t4_07_rayos", "A", ["LE PASÓ 7 VECES", "A TI, NUNCA"], "t4_escenarios/bosque_a", (540, 1000, 1.06), p_rayos, "senalar_arriba", "asustado", 760),
    ("t4_06_ketchup", "B", ["TE LO RECETABA", "EL MÉDICO"], "t4_escenarios/botica_a", (520, 1080, 1.15), p_ketchup, "explicar_uno", "picaro", 850),
    ("t4_08_guisantes", "C", ["ASÍ TE", "DESPERTABAN"], "t4_escenarios/londres_noche", (560, 1250, 1.25), p_guisantes, "chulo", "picaro", (790, 1800, 1.9)),
    ("t4_09_burbujas", "A", ["SE INVENTÓ PARA", "LA PARED"], "t4_escenarios/salon30_limpio", (520, 1250, 1.25), p_burbujas, "presentar", "picaro", (800, 1830, 1.9)),
    ("t5_01_eiffel", "B", ["LO VENDIÓ", "DOS VECES"], "t4_escenarios/campo_a", (540, 1200, 1.12), p_eiffel, "contar", "picaro", (800, 1880, 1.9)),
    ("t5_02_tiburon", "C", ["YA EXISTÍA ANTES", "QUE LOS ÁRBOLES"], "t4_escenarios/mar_a", (540, 1150, 1.12), p_tiburon, "pensando", "sorprendido", (790, 1900, 1.9)),
    ("t5_03_conejos", "A", ["NAPOLEÓN HUYÓ", "DE ESTO"], "t4_escenarios/prado_a", (560, 1250, 1.2), p_conejos, "stop", "asustado", (800, 1880, 1.9)),
    ("t5_04_cleopatra", "B", ["VIVIÓ MÁS CERCA", "DE TI QUE DE ESTO"], "t4_escenarios/desierto_a", (540, 1150, 1.12), p_cleopatra, "senalarse", "picaro", (800, 1880, 1.9)),
    ("t5_05_baile", "C", ["NO PODÍAN", "PARAR"], "t4_escenarios/estrasburgo_a", (540, 1180, 1.1), p_baile, "mareado", "mareado", (800, 1880, 1.9)),
    ("t5_06_jinete", "A", ["GANÓ LA CARRERA", "Y NO SE ENTERÓ"], "t4_escenarios/hipodromo_a", (540, 1250, 1.15), p_jinete, "victoria", "feliz", (820, 1880, 1.8)),
    ("t5_07_wombat", "B", ["LO HACE", "EN CUBOS"], "t4_escenarios/bush_a", (540, 1250, 1.15), p_wombat, "agachado", "sorprendido", (800, 1900, 1.9)),
    ("t5_08_pulpo", "C", ["TRES CORAZONES", "Y SANGRE AZUL"], "t4_escenarios/mar_a", (540, 1150, 1.12), p_pulpo, "flipando", "flipando", (810, 1900, 1.9)),
    ("t6_01_pollo", "A", ["VIVIÓ 18 MESES", "SIN CABEZA"], "t4_escenarios/granja_a", (540, 1300, 1.2), p_pollo, "senalar", "asustado", (820, 1900, 1.9)),
    ("t6_02_violet", "B", ["SOBREVIVIÓ", "A LOS TRES"], "t4_escenarios/oceano_a", (540, 1250, 1.1), p_violet, "biceps", "picaro", (820, 1900, 1.9)),
    ("t6_03_medusa", "C", ["NO PUEDE MORIR", "DE VIEJA"], "t4_escenarios/mar_b", (540, 1250, 1.15), p_medusa, "rascarse", "confundido", (820, 1900, 1.9)),
    ("t6_04_zanzibar", "A", ["DURÓ 38", "MINUTOS"], "t4_escenarios/zanzibar_a", (540, 1250, 1.12), p_zanzibar, "mirar_lejos", "sorprendido", (830, 1900, 1.9)),
    ("t6_05_hipo", "B", ["68 AÑOS", "SIN PARAR"], "t4_escenarios/granja_a", (540, 1250, 1.15), p_hipo, "brazos_cruzados", "picaro", (840, 1910, 1.9)),
    ("t6_06_mantis", "C", ["EL PUÑETAZO", "MÁS RÁPIDO"], "t4_escenarios/mar_b", (540, 1300, 1.15), p_mantis, "dab", "flipando", (850, 1920, 1.9)),
    ("t6_07_tardigrado", "A", ["SOBREVIVIÓ", "AL ESPACIO"], "t4_escenarios/orbita_a", (520, 1250, 1.12), p_tardigrado, "celebrar", "flipando", (830, 1920, 1.9)),
    ("t6_08_einstein", "B", ["SE LLEVÓ", "SU CEREBRO"], "t4_escenarios/hospital_a", (520, 1300, 1.12), p_einstein, "llamar", "sorprendido", (850, 1920, 1.9)),
    ("t6_09_oxford", "C", ["MÁS ANTIGUA", "QUE LOS AZTECAS"], "t4_escenarios/oxford_a", (540, 1150, 1.12), p_oxford, "reverencia", "picaro", (740, 1880, 1.9)),
    ("t4_02_emus", "C", ["AUSTRALIA PERDIÓ", "CONTRA ESTO"], "t4_escenarios/trigal_a", (540, 1090, 1.1), p_emus, "miedo", "gritando", 830),
]


def portada(pid, cl, tit, plano, cam, gags, ps, ex, jx):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
    fx, fy, z = cam
    ctx.save(); ctx.translate(W / 2, H / 2 + 120); ctx.scale(z, z); ctx.translate(-fx, -fy)
    if os.path.exists(f"{F3D}/{plano}/lejos.png"):
        ctx.set_source_surface(SN._img_capa(f"{F3D}/{plano}/lejos.png", True)[0], 0, 0); ctx.paint()
    ctx.set_source_surface(SN._img_capa(f"{F3D}/{plano}/fondo.png", True)[0], 0, 0); ctx.paint()
    gags(ctx)
    jx, jg, js = jx if isinstance(jx, tuple) else (jx, 1290, 1.25)   # (x, suelo, escala) si el plano lo pide
    if JAGER:
        SN.sombra_contacto(ctx, jx, jg, 70 * js / 1.25)
        draw_jager(ctx, pose(ps, Pose(x=jx, ground=jg, scale=js), expr=ex, look_x=-1 if jx > 540 else 1))
    fr = f"{F3D}/{plano}/frente.png"
    if os.path.exists(fr) and os.path.exists(f"{F3D}/{plano}/lejos.png"):
        ctx.set_source_surface(SN._img_capa(fr, True)[0], 0, 0); ctx.paint()
    ctx.restore()
    SN._vineta(ctx)
    p = f"{OUT}/_{pid}.png"; s.write_to_png(p); img = Image.open(p).convert("RGB"); os.remove(p)
    d = ImageDraw.Draw(img); c = COL[cl]
    d.rectangle([0, 0, W - 1, H - 1], outline=c, width=34)                       # marco de color: orden del feed
    size = 150
    while max(ImageFont.truetype(FB, size).getlength(x) for x in tit) > 940: size -= 4
    f = ImageFont.truetype(FB, size); lh = size * 1.02; y0 = 290
    d.rounded_rectangle([40, y0, W - 40, y0 + 2 * lh + 50], 30, fill=c)
    for i, line in enumerate(tit):
        w = f.getlength(line); d.text(((W - w) / 2, y0 + 12 + i * lh), line, font=f, fill=WHITE if i == 0 else YEL, stroke_width=9, stroke_fill=INK)
    suf = "" if JAGER else "_sin_jager"
    img.save(f"{OUT}/{pid}_portada{suf}.jpg", quality=92)
    return img


if __name__ == "__main__":
    poses = [a[6] for a in PORT]
    assert len(poses) == len(set(poses)), f"Jager repite pose en portadas: {poses}"   # Christian: nunca la misma pose
    ids = [a for a in sys.argv[1:] if not a.startswith("--")]
    for args in PORT:
        if not ids or args[0] in ids:
            portada(*args); print("ok", args[0])
