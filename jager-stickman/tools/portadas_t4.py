"""Portadas de los 10 temas NUEVOS de la tanda 3 (t4_*), 1080x1920, mismo esqueleto que tools/portadas_t3.py
pero sin la píldora «PARTE 2» (el banner sube) y con el objeto de cada tema. Todo lo importante dentro de la franja
central de 1080x1440 (y 240-1680). Orden de publicación = ciclo de color A→B→C.
Uso: python3 tools/portadas_t4.py"""
import math, os, sys
import cairo
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import portadas_t3 as B  # noqa: E402
from portadas_t3 import trazo, relleno, rrect, etiqueta, fondo, botella, W, H, COL, RED, YEL, WHITE, INK, FB, c01  # noqa: E402
from jager import Pose, pose, draw_jager  # noqa: E402

JAGER = "--sin-jager" not in sys.argv
OUT = B.OUT.replace("portadas", "portadas_t4"); os.makedirs(OUT, exist_ok=True)
Y = c01(YEL); NEG = (0.08, 0.08, 0.1)


def ojo(ctx, x, y, r=16, mira=(0, 0)):
    ctx.arc(x, y, r, 0, 7); relleno(ctx, (1, 1, 1)); ctx.arc(x + mira[0] * r * 0.4, y + mira[1] * r * 0.4, r * 0.5, 0, 7); ctx.set_source_rgb(*NEG); ctx.fill()


def o_pinguino(ctx):
    ctx.save(); ctx.translate(840, 1150)
    for sx in (-1, 1): ctx.move_to(sx * 40, 300); ctx.line_to(sx * 110, 330); ctx.line_to(sx * 20, 335); ctx.close_path(); relleno(ctx, (1, 0.55, 0.1))
    ctx.save(); ctx.scale(1, 1.45); ctx.arc(0, 30, 190, 0, 7); ctx.restore(); relleno(ctx, NEG)
    ctx.save(); ctx.scale(1, 1.4); ctx.arc(0, 60, 135, 0, 7); ctx.restore(); relleno(ctx, (0.97, 0.97, 0.95))
    ctx.arc(-70, -200, 50, 0, 7); ctx.set_source_rgba(1, 0.75, 0.1, 0.9); ctx.fill(); ctx.arc(70, -200, 50, 0, 7); ctx.fill()   # manchas amarillas del pingüino rey
    for sx in (-1, 1):                                                       # aletas en saludo militar (la derecha a la frente)
        ctx.move_to(sx * 175, -40); ctx.curve_to(sx * 260, 40, sx * 250, 160, sx * 200, 220) if sx < 0 else ctx.curve_to(240, -120, 160, -260, 90, -300)
        ctx.line_to(sx * 160, 0); ctx.close_path(); relleno(ctx, NEG)
    ojo(ctx, -50, -180, 18); ojo(ctx, 50, -180, 18)
    ctx.move_to(-35, -130); ctx.line_to(35, -130); ctx.line_to(0, -60); ctx.close_path(); relleno(ctx, (1, 0.55, 0.1))
    ctx.move_to(-150, -250); ctx.curve_to(-160, -380, 160, -380, 150, -250); ctx.close_path(); relleno(ctx, (0.75, 0.1, 0.12))   # boina
    ctx.arc(-80, -290, 22, 0, 7); relleno(ctx, Y)
    for i, c in enumerate([(0.9, 0.2, 0.2), (0.2, 0.4, 0.9), Y, (0.2, 0.75, 0.3)]):   # medallas
        ctx.rectangle(-95 + i * 48, 0, 34, 40); relleno(ctx, c); ctx.arc(-78 + i * 48, 70, 20, 0, 7); relleno(ctx, Y)
    ctx.restore()
    etiqueta(ctx, 840, 760, "GENERAL", 96, Y, -0.06)


def o_emu(ctx):
    ctx.save(); ctx.translate(830, 1250)
    for sx in (-1, 1): ctx.move_to(sx * 50, 120); ctx.line_to(sx * 70, 380); ctx.line_to(sx * 110, 400); trazo(ctx, 14); ctx.stroke()
    ctx.save(); ctx.scale(1.3, 1); ctx.arc(0, 0, 170, 0, 7); ctx.restore(); relleno(ctx, (0.45, 0.33, 0.22))
    for k in range(14):                                                    # plumas despeinadas
        a = k * 0.45; ctx.move_to(200 * math.cos(a), 140 * math.sin(a)); ctx.rel_line_to(40 * math.cos(a + 0.4), 40 * math.sin(a + 0.4)); trazo(ctx, 7); ctx.stroke()
    ctx.move_to(120, -60); ctx.curve_to(200, -200, 150, -350, 190, -440); trazo(ctx, 44); ctx.stroke_preserve(); ctx.set_source_rgb(0.4, 0.42, 0.55); ctx.set_line_width(30); ctx.stroke()
    ctx.arc(200, -470, 60, 0, 7); relleno(ctx, (0.4, 0.42, 0.55)); ojo(ctx, 215, -490, 20, (1, 0))
    ctx.move_to(250, -470); ctx.line_to(320, -455); ctx.line_to(250, -445); ctx.close_path(); relleno(ctx, (0.25, 0.22, 0.2))
    ctx.move_to(140, -520); ctx.curve_to(150, -620, 270, -620, 270, -520); ctx.close_path(); relleno(ctx, (0.35, 0.45, 0.25))   # gorra militar robada
    rrect(ctx, 120, -530, 170, 22, 8); relleno(ctx, (0.25, 0.33, 0.18))
    ctx.restore()
    etiqueta(ctx, 700, 800, "EMÚS 1", 84, Y, -0.08); etiqueta(ctx, 720, 900, "EJÉRCITO 0", 64, (1, 1, 1), -0.08)


def o_masa(ctx):
    ctx.save(); ctx.translate(840, 1180)
    ctx.rectangle(-260, -420, 520, 330); relleno(ctx, (0.35, 0.33, 0.3))              # pared con hollín…
    ctx.rectangle(-150, -420, 120, 330); ctx.set_source_rgb(0.93, 0.86, 0.7); ctx.fill()   # …y una franja limpia
    for k in range(4): ctx.arc(-90, -380 + k * 80, 18, 0, 7); ctx.set_source_rgb(0.75, 0.3, 0.35); ctx.fill()
    ctx.rectangle(-260, -420, 520, 330); trazo(ctx); ctx.stroke()
    ctx.move_to(-170, 0); ctx.line_to(170, 0); ctx.line_to(140, 250); ctx.line_to(-140, 250); ctx.close_path(); relleno(ctx, (0.95, 0.85, 0.2))   # bote
    rrect(ctx, -185, -40, 370, 60, 14); relleno(ctx, (0.9, 0.15, 0.18))
    for x, c in ((-80, (0.2, 0.5, 0.95)), (20, (0.95, 0.3, 0.6)), (100, (0.3, 0.8, 0.35))):
        ctx.arc(x, -70, 55, math.pi, 0); relleno(ctx, c)
    ctx.restore()
    etiqueta(ctx, 840, 1330, "LIMPIA-PAREDES", 60, (1, 1, 1), -0.05)


def o_correo(ctx):
    ctx.save(); ctx.translate(840, 1250)
    ctx.move_to(-200, 260); ctx.curve_to(-260, 80, -220, -120, -120, -160); ctx.line_to(120, -160); ctx.curve_to(220, -120, 260, 80, 200, 260); ctx.close_path(); relleno(ctx, (0.62, 0.48, 0.3))   # saca de correos
    etiqueta(ctx, 0, 120, "CORREO", 64, (1, 1, 1))
    ctx.arc(0, -230, 110, 0, 7); relleno(ctx, (1, 1, 1))                         # niño asomando
    ojo(ctx, -38, -250, 14); ojo(ctx, 38, -250, 14); ctx.arc(0, -205, 30, 0.2, math.pi - 0.2); trazo(ctx, 8); ctx.stroke()
    ctx.move_to(-90, -300); ctx.curve_to(-60, -380, 60, -380, 90, -300); trazo(ctx, 10); ctx.stroke()
    ctx.save(); ctx.translate(40, -330); ctx.rotate(0.18); rrect(ctx, -70, -50, 140, 100, 6); relleno(ctx, (0.92, 0.2, 0.22))   # sello en la frente
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(4); ctx.set_dash([8, 6]); rrect(ctx, -58, -38, 116, 76, 4); ctx.stroke(); ctx.set_dash([])
    etiqueta(ctx, 0, 0, "53¢", 44, (1, 1, 1)); ctx.restore()
    for sx in (-1, 1): ctx.arc(sx * 170, -120, 34, 0, 7); relleno(ctx, (1, 1, 1))      # manitas saludando
    ctx.restore()


def o_rata(ctx):
    ctx.save(); ctx.translate(830, 1220)
    ctx.move_to(220, 120); ctx.curve_to(360, 150, 380, 300, 260, 330); trazo(ctx, 14); ctx.stroke_preserve(); ctx.set_source_rgb(0.95, 0.7, 0.72); ctx.set_line_width(8); ctx.stroke()
    ctx.save(); ctx.scale(1.25, 1); ctx.arc(0, 80, 200, 0, 7); ctx.restore(); relleno(ctx, (0.62, 0.62, 0.66))
    ctx.arc(-40, -140, 150, 0, 7); relleno(ctx, (0.65, 0.65, 0.7))
    for sx in (-1, 1): ctx.arc(-40 + sx * 120, -270, 70, 0, 7); relleno(ctx, (0.95, 0.7, 0.72))
    for sx in (-1, 1):                                                        # ojos cerrados de risa
        ctx.move_to(-40 + sx * 55 - 22, -170); ctx.curve_to(-40 + sx * 55 - 10, -195, -40 + sx * 55 + 10, -195, -40 + sx * 55 + 22, -170); trazo(ctx, 9); ctx.stroke()
    ctx.arc(-40, -95, 60, 0.1, math.pi - 0.1); ctx.close_path(); relleno(ctx, (0.55, 0.1, 0.12))
    ctx.arc(-40, -120, 20, 0, 7); relleno(ctx, (0.95, 0.55, 0.6))
    ctx.restore()
    for i, (x, y, r) in enumerate(((620, 820, -0.3), (860, 760, 0.05), (1010, 880, 0.3))): etiqueta(ctx, x, y, "JI", 90, Y, r)


def o_ketchup(ctx):
    ctx.save(); ctx.translate(850, 1180); ctx.scale(1.15, 1.15)
    ctx.move_to(-40, -300); ctx.line_to(40, -300); ctx.line_to(50, -220); ctx.curve_to(150, -180, 150, -100, 150, 0); ctx.line_to(150, 260); ctx.curve_to(150, 290, 130, 300, 100, 300)
    ctx.line_to(-100, 300); ctx.curve_to(-130, 300, -150, 290, -150, 260); ctx.line_to(-150, 0); ctx.curve_to(-150, -100, -150, -180, -50, -220); ctx.close_path(); relleno(ctx, (0.85, 0.08, 0.1))
    rrect(ctx, -48, -350, 96, 60, 10); relleno(ctx, (0.95, 0.95, 0.95))
    rrect(ctx, -125, -40, 250, 200, 10); relleno(ctx, (0.97, 0.93, 0.82))
    ctx.rectangle(-30, 10, 60, 100); ctx.rectangle(-60, 40, 120, 40); ctx.set_source_rgb(0.1, 0.6, 0.3); ctx.fill()   # cruz de farmacia
    ctx.restore()
    for k, (x, y) in enumerate(((600, 1480), (680, 1520), (1050, 1500))):
        ctx.save(); ctx.translate(x, y); ctx.rotate(k); rrect(ctx, -40, -20, 80, 40, 20); relleno(ctx, (0.95, 0.4, 0.35)); ctx.restore()
    etiqueta(ctx, 850, 760, "MEDICINA", 90, Y, -0.06)


def rayo(ctx, x, y, s, rot=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(20, -120); ctx.line_to(-40, 10); ctx.line_to(5, 10); ctx.line_to(-25, 120); ctx.line_to(50, -20); ctx.line_to(5, -20); ctx.line_to(40, -120); ctx.close_path(); relleno(ctx, Y); ctx.restore()


def o_rayos(ctx):
    g = cairo.RadialGradient(840, 1100, 20, 840, 1100, 460); g.add_color_stop_rgba(0, 1, 1, 0.7, 0.8); g.add_color_stop_rgba(1, 1, 1, 0.7, 0); ctx.set_source(g); ctx.arc(840, 1100, 460, 0, 7); ctx.fill()
    for i, (x, y, s, r) in enumerate(((640, 860, 1.4, -0.3), (860, 800, 1.8, 0.1), (1040, 900, 1.3, 0.35), (700, 1130, 1.1, -0.1), (980, 1150, 1.2, 0.2), (620, 1380, 1.0, -0.35), (1050, 1390, 1.0, 0.3))):
        rayo(ctx, x, y, s, r)
    etiqueta(ctx, 850, 1300, "×7", 200, (1, 1, 1), -0.05)


def o_guisantes(ctx):
    ctx.save(); ctx.translate(850, 1100)
    rrect(ctx, -220, -280, 440, 520, 12); relleno(ctx, (0.55, 0.38, 0.22))
    ctx.rectangle(-190, -250, 380, 460); relleno(ctx, (0.55, 0.75, 0.92))
    ctx.move_to(0, -250); ctx.line_to(0, 210); ctx.move_to(-190, -20); ctx.line_to(190, -20); trazo(ctx, 16); ctx.stroke()
    ctx.move_to(70, -120); ctx.line_to(30, -80); ctx.line_to(60, -60); ctx.line_to(20, -10); trazo(ctx, 5); ctx.stroke()   # grieta
    ctx.restore()
    for k in range(5):                                                       # guisantes en vuelo con estela
        x, y = 650 + k * 60, 1500 - k * 120
        ctx.move_to(x - 70, y + 40); ctx.line_to(x, y); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(10); ctx.stroke()
        ctx.arc(x, y, 26, 0, 7); relleno(ctx, (0.35, 0.75, 0.2))
    ctx.save(); ctx.translate(600, 1560); ctx.rotate(-0.9); rrect(ctx, -20, -200, 40, 260, 14); relleno(ctx, (0.75, 0.6, 0.35)); ctx.restore()   # cerbatana


def o_burbujas(ctx):
    ctx.save(); ctx.translate(850, 1120)
    rrect(ctx, -270, -380, 540, 620, 14); relleno(ctx, (0.85, 0.95, 1.0))
    for r in range(9):
        for c in range(7):
            x = -230 + c * 76 + (38 if r % 2 else 0); y = -340 + r * 68
            if x > 240: continue
            ctx.arc(x, y, 28, 0, 7); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill_preserve(); ctx.set_source_rgba(0.4, 0.6, 0.75, 0.9); ctx.set_line_width(4); ctx.stroke()
            ctx.arc(x - 9, y - 9, 7, 0, 7); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    rrect(ctx, -270, -380, 540, 620, 14); trazo(ctx, 16); ctx.stroke()
    ctx.restore()
    etiqueta(ctx, 850, 1440, "¡PLOP!", 100, Y, 0.08)


def o_cuervo(ctx):
    ctx.save(); ctx.translate(850, 1180)
    ctx.move_to(-120, 120); ctx.line_to(-300, 330); ctx.line_to(-150, 290); ctx.close_path(); relleno(ctx, NEG)
    ctx.save(); ctx.scale(1.3, 1); ctx.arc(0, 60, 180, 0, 7); ctx.restore(); relleno(ctx, NEG)
    ctx.move_to(-60, 60); ctx.curve_to(-160, 100, -200, 220, -150, 260); ctx.line_to(60, 160); ctx.close_path(); relleno(ctx, (0.15, 0.15, 0.22))
    ctx.arc(110, -150, 130, 0, 7); relleno(ctx, NEG)
    ctx.move_to(210, -170); ctx.line_to(370, -120); ctx.line_to(215, -90); ctx.close_path(); relleno(ctx, (0.25, 0.25, 0.28))
    ojo(ctx, 150, -180, 26, (1, 0))
    ctx.move_to(100, -240); ctx.line_to(200, -205); trazo(ctx, 14); ctx.stroke()           # ceja enfadada
    for sx in (-1, 1): ctx.move_to(sx * 50, 230); ctx.line_to(sx * 60, 330); trazo(ctx, 12); ctx.stroke()
    ctx.restore()
    ctx.save(); ctx.translate(640, 820); ctx.rotate(-0.1)                    # cartel «SE BUSCA» con la máscara de cavernícola
    rrect(ctx, -130, -150, 260, 300, 10); relleno(ctx, (0.96, 0.9, 0.75))
    etiqueta(ctx, 0, -110, "SE BUSCA", 40, (0.9, 0.15, 0.15))
    ctx.arc(0, 20, 80, 0, 7); relleno(ctx, (0.85, 0.65, 0.45))
    ctx.move_to(-85, -10); ctx.curve_to(-60, -90, 60, -90, 85, -10); ctx.close_path(); relleno(ctx, (0.35, 0.22, 0.12))
    ojo(ctx, -28, 15, 12); ojo(ctx, 28, 15, 12); ctx.rectangle(-55, -10, 110, 12); ctx.set_source_rgb(0.3, 0.2, 0.1); ctx.fill()
    ctx.restore()


PORT = [  # orden de publicación (ciclo A→B→C): (id, color, banner, pose, expresión, objeto, jager_x)
    ("t4_01_pinguino", "A", ["UN PINGÜINO", "ES GENERAL"], "jarras", "flipando", o_pinguino, 290),
    ("t4_04_correo", "B", ["ENVIABAN NIÑOS", "POR CORREO"], "sorpresa", "sorprendido", o_correo, 290),
    ("t4_02_emus", "C", ["PERDIERON CONTRA", "UNOS PÁJAROS"], "facepalm", "triste", o_emu, 300),
    ("t4_03_plastilina", "A", ["ERA PARA", "LIMPIAR PAREDES"], "pensando", "asco", o_masa, 300),
    ("t4_10_cuervos", "B", ["LOS CUERVOS", "NO OLVIDAN"], "miedo", "asustado", o_cuervo, 300),
    ("t4_05_ratas", "C", ["LAS RATAS", "SE RÍEN"], "celebrar", "riendo", o_rata, 290),
    ("t4_07_rayos", "A", ["LE CAYERON", "7 RAYOS"], "miedo", "gritando", o_rayos, 290),
    ("t4_06_ketchup", "B", ["EL KÉTCHUP", "ERA MEDICINA"], "flipando", "flipando", o_ketchup, 290),
    ("t4_08_guisantes", "C", ["TE DESPERTABAN", "A GUISANTAZOS"], "sorpresa", "asustado", o_guisantes, 290),
    ("t4_09_burbujas", "A", ["ERA PAPEL", "PINTADO"], "chulo", "picaro", o_burbujas, 290),
]


def portada(pid, cl, banner, ps, ex, obj, jx):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
    fondo(ctx, COL[cl])
    ctx.save(); ctx.translate(580, 1200); ctx.scale(1.3, 1.3); ctx.translate(-840, -1120); obj(ctx); ctx.restore()   # el OBJETO es el protagonista (regla de Christian: Jager solo si ayuda)
    if JAGER: draw_jager(ctx, pose(ps, Pose(x=150, ground=1690, scale=1.55), expr=ex))   # pequeño en la esquina, con la reacción
    p = f"{OUT}/_{pid}.png"; s.write_to_png(p); img = Image.open(p).convert("RGB"); os.remove(p)
    d = ImageDraw.Draw(img); size = 150
    while max(ImageFont.truetype(FB, size).getlength(x) for x in banner) > 960: size -= 4
    f = ImageFont.truetype(FB, size); lh = size * 1.02; y0 = 280
    d.rounded_rectangle([30, y0, W - 30, y0 + 2 * lh + 54], 26, fill=RED)
    for i, line in enumerate(banner):
        w = f.getlength(line); d.text(((W - w) / 2, y0 + 14 + i * lh), line, font=f, fill=WHITE if i == 0 else YEL, stroke_width=8, stroke_fill=INK)
    img.save(f"{OUT}/{pid}_portada.jpg", quality=92)
    return img, size


if __name__ == "__main__":
    ims = []
    for args in PORT:
        img, size = portada(*args); ims.append(img); print(args[0], args[1], size, "px")
    hoja = Image.new("RGB", (5 * 216, 2 * 384 + 2 * 288 + 20), (16, 16, 16))
    for i, im in enumerate(ims):
        hoja.paste(im.resize((216, 384)), ((i % 5) * 216, (i // 5) * 384))
        hoja.paste(im.crop((0, 240, 1080, 1680)).resize((216, 288)), ((i % 5) * 216, 2 * 384 + 20 + (i // 5) * 288))
    hoja.save(f"{OUT}/T4_portadas_10.jpg", quality=88); print("hoja", f"{OUT}/T4_portadas_10.jpg")
