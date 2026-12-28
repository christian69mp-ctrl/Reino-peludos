"""Portadas de la tanda 3 de Reels (2D mejorado), 1080x1920.
Esqueleto común: fondo del color que toca en el ciclo A→B→C (amarillo, azul cielo, menta), con degradado
suave y rayos; píldora «PARTE 2 · LO QUE NO TE CONTARON»; banner rojo con 3-5 palabras (≥ 90 px);
Jager grande con la emoción y el objeto del tema. TODO lo importante cabe en la franja central de
1080x1440 (y de 240 a 1680), que es lo que enseña la cuadrícula 3:4 del perfil de Instagram.
Sale además una hoja con los tres recortes (9:16 entero, 3:4 de la cuadrícula y la miniatura de Shorts).
Uso: python3 tools/portadas_t3.py
"""
import math, os, sys
import cairo
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R)
from jager import Pose, pose, draw_jager, rig  # noqa: E402
rig.JERSEY_NAME = ""   # personaje original: sin «NATOS Y WAOR» en la espalda

OUT = f"{R}/salida/reels_t3/portadas"; os.makedirs(OUT, exist_ok=True)
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
W, H, Y0, Y1 = 1080, 1920, 240, 1680
COL = {"A": (0xF5, 0xA6, 0x23), "B": (0x4F, 0xC3, 0xF7), "C": (0x2E, 0xC4, 0xB6)}
RED, YEL, WHITE, INK = (228, 32, 38), (255, 214, 0), (255, 255, 255), (20, 16, 22)
c01 = lambda c: tuple(v / 255 for v in c)


# ---------- objetos del tema (cairo, mismo trazo negro grueso que Jager)
def trazo(ctx, w=9):
    ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(w); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)

def relleno(ctx, rgb):
    ctx.set_source_rgb(*rgb); ctx.fill_preserve(); trazo(ctx); ctx.stroke()

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def etiqueta(ctx, x, y, txt, size=54, rgb=(1, 1, 1), rot=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.select_font_face("Inter Display", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size); e = ctx.text_extents(txt); ctx.move_to(-e.width / 2 - e.x_bearing, e.height / 2)
    ctx.text_path(txt); ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(10); ctx.stroke_preserve(); ctx.set_source_rgb(*rgb); ctx.fill(); ctx.restore()

def o_trex(ctx):      # brazo de T. rex con garras levantando una pesa «200 KG»
    ctx.move_to(640, 1180); ctx.curve_to(700, 1080, 760, 1040, 820, 1000); ctx.line_to(860, 1040); ctx.curve_to(800, 1090, 740, 1150, 700, 1230); ctx.close_path(); relleno(ctx, (0.45, 0.62, 0.3))
    for dx in (0, 30): ctx.move_to(830 + dx, 990); ctx.line_to(850 + dx, 940); trazo(ctx, 8); ctx.stroke()
    ctx.rectangle(700, 900, 300, 24); relleno(ctx, (0.55, 0.55, 0.6))
    for x in (690, 980): rrect(ctx, x - 30, 820, 60, 180, 14); relleno(ctx, (0.15, 0.15, 0.18))
    etiqueta(ctx, 850, 790, "200 KG", 72, YEL01)

def o_tabla(ctx):     # tabla sobre el mar con una X roja
    ctx.rectangle(560, 1250, 520, 430); ctx.set_source_rgb(0.12, 0.35, 0.6); ctx.fill()
    for i in range(6): ctx.move_to(560, 1300 + i * 60); [ctx.rel_curve_to(30, -18, 60, 18, 90, 0) for _ in range(6)]; ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.translate(560, 1150); ctx.rotate(-0.08); rrect(ctx, 0, 0, 430, 60, 10); relleno(ctx, (0.62, 0.42, 0.22)); ctx.restore()
    ctx.move_to(700, 950); ctx.line_to(940, 1190); ctx.move_to(940, 950); ctx.line_to(700, 1190); ctx.set_source_rgb(0.92, 0.12, 0.16); ctx.set_line_width(40); ctx.stroke()

def botella(ctx, x, y, s, vidrio, label, brillo=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if brillo:
        g = cairo.RadialGradient(0, 60, 10, 0, 60, 260); g.add_color_stop_rgba(0, *brillo, 0.85); g.add_color_stop_rgba(1, *brillo, 0); ctx.set_source(g); ctx.arc(0, 60, 260, 0, 7); ctx.fill()
    ctx.move_to(-30, -150); ctx.line_to(30, -150); ctx.line_to(30, -80); ctx.curve_to(110, -50, 110, -20, 110, 40); ctx.line_to(110, 220); ctx.curve_to(110, 240, 100, 250, 80, 250)
    ctx.line_to(-80, 250); ctx.curve_to(-100, 250, -110, 240, -110, 220); ctx.line_to(-110, 40); ctx.curve_to(-110, -20, -110, -50, -30, -80); ctx.close_path(); relleno(ctx, vidrio)
    rrect(ctx, -36, -190, 72, 50, 8); relleno(ctx, (0.55, 0.38, 0.22))
    rrect(ctx, -90, 40, 180, 130, 10); relleno(ctx, (0.97, 0.93, 0.82))
    ctx.restore(); etiqueta(ctx, x, y + 105 * s, label, 46 * s, INK01)

def o_radio(ctx):
    botella(ctx, 820, 1050, 1.35, (0.55, 0.85, 0.45), "RADIO", brillo=(0.6, 1.0, 0.4))
    etiqueta(ctx, 830, 760, "×1.400", 92, YEL01, -0.08)

def o_llave(ctx):     # llave grande dorada + prismáticos tachados
    ctx.save(); ctx.translate(820, 1020); ctx.rotate(-0.6)
    ctx.arc(0, -150, 90, 0, 7); relleno(ctx, (0.95, 0.75, 0.2)); ctx.arc(0, -150, 40, 0, 7); ctx.set_source_rgb(*c01(COL["A"])); ctx.fill_preserve(); trazo(ctx); ctx.stroke()
    rrect(ctx, -22, -70, 44, 300, 10); relleno(ctx, (0.95, 0.75, 0.2))
    for yy in (170, 215): rrect(ctx, 20, yy, 60, 30, 6); relleno(ctx, (0.95, 0.75, 0.2))
    ctx.restore()
    for x in (700, 800): ctx.arc(x, 1330, 50, 0, 7); relleno(ctx, (0.15, 0.15, 0.2))
    ctx.move_to(640, 1260); ctx.line_to(870, 1400); ctx.set_source_rgb(0.92, 0.12, 0.16); ctx.set_line_width(26); ctx.stroke()

def o_cofre(ctx):     # cofre medio enterrado con una pala y monedas
    ctx.move_to(560, 1300); ctx.curve_to(700, 1240, 900, 1240, 1080, 1290); ctx.line_to(1080, 1680); ctx.line_to(560, 1680); ctx.close_path(); relleno(ctx, (0.85, 0.7, 0.42))
    rrect(ctx, 650, 1080, 330, 210, 16); relleno(ctx, (0.55, 0.32, 0.16))
    ctx.move_to(650, 1090); ctx.curve_to(660, 960, 970, 960, 980, 1090); ctx.close_path(); relleno(ctx, (0.62, 0.38, 0.18))
    rrect(ctx, 790, 1110, 50, 60, 8); relleno(ctx, (0.95, 0.75, 0.2))
    for i, (x, y) in enumerate([(700, 1040), (760, 1010), (880, 1015), (930, 1040), (820, 1000)]): ctx.arc(x, y, 26, 0, 7); relleno(ctx, (1, 0.82, 0.2))
    ctx.move_to(1010, 900); ctx.line_to(960, 1220); trazo(ctx, 14); ctx.stroke(); rrect(ctx, 920, 1200, 80, 110, 14); relleno(ctx, (0.6, 0.6, 0.65))

def o_arbol(ctx):     # árbol de plumas verdes con velas
    for i, (w, y) in enumerate([(300, 1380), (240, 1240), (180, 1110), (120, 990)]):
        ctx.move_to(820 - w, y); [ctx.rel_curve_to(20, 30, 40, 30, 2 * w / 8, 0) for _ in range(8)]; ctx.line_to(820, y - 170); ctx.close_path(); relleno(ctx, (0.2, 0.55, 0.3))
    rrect(ctx, 795, 1380, 50, 120, 6); relleno(ctx, (0.45, 0.3, 0.18)); rrect(ctx, 740, 1490, 160, 80, 10); relleno(ctx, (0.85, 0.2, 0.2))
    for x, y in [(600, 1350), (1010, 1340), (670, 1210), (960, 1200), (730, 1080), (900, 1075)]:
        rrect(ctx, x - 8, y - 50, 16, 50, 4); relleno(ctx, (1, 1, 0.95)); ctx.arc(x, y - 66, 12, 0, 7); ctx.set_source_rgb(1, 0.7, 0.1); ctx.fill()
    ctx.save(); ctx.translate(820, 780); ctx.rotate(0.4); ctx.move_to(0, 0); ctx.curve_to(60, -40, 120, -20, 150, 40); ctx.curve_to(90, 20, 40, 30, 0, 0); relleno(ctx, (0.97, 0.97, 0.95)); ctx.restore()

def o_peine(ctx):     # peine vikingo de hueso + espejito
    ctx.save(); ctx.translate(830, 1080); ctx.rotate(-0.25)
    rrect(ctx, -230, -60, 460, 80, 30); relleno(ctx, (0.93, 0.87, 0.72))
    for i in range(18): x = -210 + i * 24; ctx.rectangle(x, 20, 12, 130); relleno(ctx, (0.93, 0.87, 0.72))
    for x in (-150, 0, 150): ctx.arc(x, -20, 14, 0, 7); relleno(ctx, (0.75, 0.6, 0.4))
    ctx.restore()
    for x, y, r in [(650, 860, 34), (1010, 900, 26), (990, 1300, 30)]:   # destellos de «recién peinado»
        ctx.move_to(x, y - r); [ctx.line_to(x + r * 0.28 * math.cos(a), y + r * 0.28 * math.sin(a)) or ctx.line_to(x + r * math.cos(a + math.pi / 4), y + r * math.sin(a + math.pi / 4)) for a in [i * math.pi / 2 - math.pi / 4 for i in range(4)]]
        ctx.close_path(); relleno(ctx, YEL01)

def o_rayosx(ctx):    # máquina de rayos X de zapatería con el pie-esqueleto en verde
    rrect(ctx, 640, 900, 360, 760, 24); relleno(ctx, (0.55, 0.32, 0.18))
    rrect(ctx, 700, 960, 240, 200, 20); relleno(ctx, (0.08, 0.2, 0.1))
    ctx.set_source_rgb(0.5, 1.0, 0.5); ctx.set_line_width(10)
    ctx.move_to(770, 990); ctx.line_to(770, 1100); ctx.line_to(880, 1120); ctx.stroke()
    for dx in (0, 22, 44): ctx.move_to(850 + dx, 1110); ctx.line_to(870 + dx, 1130); ctx.stroke()
    rrect(ctx, 690, 1480, 260, 120, 16); relleno(ctx, (0.15, 0.15, 0.18)); etiqueta(ctx, 820, 1240, "RAYOS X", 54, YEL01)

def o_barril(ctx):    # barril de salazón con la tapa entreabierta y tres manitas saludando (sanos)
    ctx.move_to(660, 1080); ctx.curve_to(620, 1250, 620, 1450, 670, 1620); ctx.line_to(980, 1620); ctx.curve_to(1030, 1450, 1030, 1250, 990, 1080); ctx.close_path(); relleno(ctx, (0.62, 0.4, 0.2))
    for y in (1160, 1530): ctx.move_to(640, y); ctx.line_to(1010, y); trazo(ctx, 16); ctx.stroke()
    ctx.save(); ctx.translate(830, 1060); ctx.rotate(-0.35); ctx.scale(1, 0.3); ctx.arc(0, 0, 175, 0, 7); ctx.restore(); relleno(ctx, (0.7, 0.48, 0.25))
    for x, y in [(720, 960), (820, 930), (920, 960)]:
        ctx.move_to(x, 1060); ctx.line_to(x + 10, y + 50); trazo(ctx, 10); ctx.stroke(); ctx.arc(x + 12, y + 30, 24, 0, 7); relleno(ctx, (1, 0.88, 0.75))
    etiqueta(ctx, 825, 1360, "SAL", 70, (0.97, 0.93, 0.82))

def o_gryla(ctx):     # saco con ojos de gato que brillan + caldero
    ctx.move_to(700, 1650); ctx.curve_to(620, 1500, 650, 1200, 780, 1150); ctx.line_to(860, 1150); ctx.curve_to(990, 1200, 1020, 1500, 940, 1650); ctx.close_path(); relleno(ctx, (0.55, 0.42, 0.3))
    ctx.move_to(760, 1150); ctx.line_to(880, 1150); trazo(ctx, 16); ctx.stroke()
    for x in (770, 870):
        g = cairo.RadialGradient(x, 1000, 5, x, 1000, 70); g.add_color_stop_rgba(0, 1, 0.95, 0.3, 1); g.add_color_stop_rgba(1, 1, 0.9, 0.2, 0); ctx.set_source(g); ctx.arc(x, 1000, 70, 0, 7); ctx.fill()
        ctx.save(); ctx.translate(x, 1000); ctx.scale(1, 0.55); ctx.arc(0, 0, 38, 0, 7); ctx.restore(); relleno(ctx, (1, 0.9, 0.2)); ctx.rectangle(x - 6, 982, 12, 36); ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.fill()
    etiqueta(ctx, 820, 860, "13 HIJOS", 64, YEL01, 0.06)

YEL01, INK01 = c01(YEL), c01(INK)
PORT = [  # (id, color, banner (2 líneas), pose, expresión, objeto, jager_x)
    ("t3_10_gryla", "A", ["SU DUEÑA", "COME NIÑOS"], "miedo", "asustado", o_gryla, 290),
    ("t3_03_radio", "B", ["SE BEBIÓ", "1.400 BOTELLAS"], "flipando", "flipando", o_radio, 290),
    ("t3_01_trex", "C", ["BRAZOS DE", "200 KILOS"], "sorpresa", "sorprendido", o_trex, 320),
    ("t3_04_llave", "A", ["FALTABA", "UNA LLAVE"], "senalar", "asustado", o_llave, 320),
    ("t3_09_barril", "B", ["EL BARRIL DE", "SAN NICOLÁS"], "sorpresa", "asco", o_barril, 320),
    ("t3_07_vikingos", "C", ["SE PEINABAN", "MÁS QUE TÚ"], "chulo", "chulo", o_peine, 320),
    ("t3_08_rayosx", "A", ["RAYOS X", "PARA ZAPATOS"], "flipando", "flipando", o_rayosx, 320),
    ("t3_05_tesoro", "B", ["EL ÚNICO TESORO", "ENTERRADO"], "victoria", "estrella", o_cofre, 320),
    ("t3_06_arbol", "C", ["ÁRBOL DE PLUMAS", "DE GANSO"], "facepalm", "asco", o_arbol, 320),
    ("t3_02_tabla", "A", ["LA TABLA", "ES MENTIRA"], "stop", "picaro", o_tabla, 320),
]


def fondo(ctx, rgb):
    r, g, b = c01(rgb)
    gr = cairo.LinearGradient(0, 0, 0, H); gr.add_color_stop_rgb(0, min(1, r * 1.12), min(1, g * 1.12), min(1, b * 1.12)); gr.add_color_stop_rgb(1, r * 0.8, g * 0.8, b * 0.8)
    ctx.set_source(gr); ctx.paint()
    ctx.save(); ctx.translate(W / 2, 1100)   # rayos suaves que salen de detrás de Jager y el objeto
    for i in range(18):
        a = i * math.pi / 9; ctx.move_to(0, 0); ctx.arc(0, 0, 1600, a, a + math.pi / 18); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.09); ctx.fill()
    ctx.restore()
    g2 = cairo.RadialGradient(W / 2, 960, 300, W / 2, 960, 1300); g2.add_color_stop_rgba(0, 0, 0, 0, 0); g2.add_color_stop_rgba(1, 0, 0, 0, 0.28); ctx.set_source(g2); ctx.paint()
    ctx.rectangle(0, 1660, W, H - 1660); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()   # suelo


def portada(pid, cl, banner, ps, ex, obj, jx):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
    fondo(ctx, COL[cl])
    ctx.save(); ctx.translate(800, 1250); ctx.scale(1.18, 1.18); ctx.translate(-820, -1200); obj(ctx); ctx.restore()   # objeto más grande
    # Jager GRANDE (plano medio: la cara manda; piernas fuera de la zona segura, da igual)
    draw_jager(ctx, pose(ps, Pose(x=jx, ground=2150, scale=4.3), expr=ex))
    p = f"{OUT}/_{pid}.png"; s.write_to_png(p); img = Image.open(p).convert("RGB"); os.remove(p)
    d = ImageDraw.Draw(img)
    # píldora de serie
    fp = ImageFont.truetype(FB, 44); t = "PARTE 2 · LO QUE NO TE CONTARON"; w = fp.getlength(t)
    d.rounded_rectangle([(W - w) / 2 - 28, 268, (W + w) / 2 + 28, 340], 36, fill=INK); d.text(((W - w) / 2, 280), t, font=fp, fill=WHITE)
    # banner rojo con 2 líneas (la palabra fuerte en amarillo)
    size = 150
    while max(ImageFont.truetype(FB, size).getlength(x) for x in banner) > 960: size -= 4
    f = ImageFont.truetype(FB, size); lh = size * 1.02
    d.rounded_rectangle([30, 366, W - 30, 366 + 2 * lh + 54], 26, fill=RED)
    for i, line in enumerate(banner):
        w = f.getlength(line); d.text(((W - w) / 2, 380 + i * lh), line, font=f, fill=WHITE if i == 0 else YEL, stroke_width=8, stroke_fill=INK)
    img.save(f"{OUT}/{pid}_portada.jpg", quality=92)
    return img, size


if __name__ == "__main__":
    hoja = Image.new("RGB", (3 * 380 + 40, len(PORT) * 0 + 10), (16, 16, 16))
    res = []
    for pid, cl, banner, ps, ex, obj, jx in PORT:
        img, size = portada(pid, cl, banner, ps, ex, obj, jx); res.append((pid, img)); print(pid, cl, "letra", size, "px")
