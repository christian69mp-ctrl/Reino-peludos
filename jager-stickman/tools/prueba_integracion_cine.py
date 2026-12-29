"""Prueba de integración D-087: Jager 2D (personaje oficial, sin cambios) sobre un fondo realista de Blender.
Capas: fondo.png (gradación suave: contraste y calidez) → sombra de contacto → Jager 2D y el pingüino 2D →
frente.png (barandilla en primer término) → subtítulo de palabra clave y rótulo. Saca una hoja con el antes y el después.
Uso: python3 tools/prueba_integracion_cine.py"""
import os, sys
import cairo
from PIL import Image, ImageEnhance, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R); sys.path.insert(0, f"{R}/tools")
from jager import Pose, pose, draw_jager, rig  # noqa: E402
import portadas_t4 as P4  # noqa: E402
rig.JERSEY_NAME = ""
D = f"{R}/fondos3d/t4_01_pinguino/01_recinto"; OUT = f"{R}/salida/reels_t3/integracion"; os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920


def gradua(img):        # en 2D el color lo controlo yo: algo más de contraste, saturación y calidez; viñeta suave
    img = ImageEnhance.Contrast(img).enhance(1.25); img = ImageEnhance.Color(img).enhance(1.15)
    r, g, b = img.split(); r = r.point(lambda v: min(255, int(v * 1.04))); b = b.point(lambda v: int(v * 0.96))
    img = Image.merge("RGB", (r, g, b))
    vig = Image.new("L", (W, H), 0); c = cairo.ImageSurface(cairo.FORMAT_A8, W, H); x = cairo.Context(c)
    g2 = cairo.RadialGradient(W / 2, H / 2, 500, W / 2, H / 2, 1250); g2.add_color_stop_rgba(0, 0, 0, 0, 0); g2.add_color_stop_rgba(1, 0, 0, 0, 0.45)
    x.set_source(g2); x.paint(); c.flush()
    vig = Image.frombuffer("L", (c.get_stride(), H), c.get_data(), "raw", "L", 0, 1).crop((0, 0, W, H))
    return Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, vig)


def capa(dibuja):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s); dibuja(ctx); s.flush()
    return Image.frombuffer("RGBA", (W, H), bytes(s.get_data()), "raw", "BGRA", 0, 1)


def sombra(ctx, x, y, rx, ry, a=0.45):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(1, 0, 0, 0, 0); ctx.set_source(g); ctx.arc(0, 0, 1, 0, 7); ctx.fill(); ctx.restore()


fondo = Image.open(f"{D}/fondo.png").convert("RGB").resize((W, H))
frente = Image.open(f"{D}/frente.png").convert("RGBA").resize((W, H))
img = gradua(fondo)
sh = capa(lambda c: (sombra(c, 330, 1600, 175, 30))).filter(ImageFilter.GaussianBlur(6))
img.paste(sh, (0, 0), sh)


def gags_2d(ctx):        # gags dibujados ENCIMA del pingüino real: boina, medallas y rótulo
    hx, hy = 800, 818                                                           # cabeza del pingüino real (plano 01)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-0.12)
    ctx.move_to(-62, 4); ctx.curve_to(-70, -58, 70, -62, 66, 2); ctx.close_path(); P4.relleno(ctx, (0.75, 0.1, 0.12))
    ctx.arc(-30, -24, 11, 0, 7); P4.relleno(ctx, P4.Y); ctx.restore()
    for k, c in enumerate([(0.9, 0.2, 0.2), (0.2, 0.4, 0.9), P4.Y]):            # medallas
        x = 772 + k * 26; ctx.rectangle(x - 9, 975, 18, 24); P4.relleno(ctx, c); ctx.arc(x, 1012, 11, 0, 7); P4.relleno(ctx, P4.Y)
    P4.etiqueta(ctx, 800, 720, "GENERAL", 70, P4.Y, -0.06)


def personajes(ctx):
    gags_2d(ctx)
    draw_jager(ctx, pose("jarras", Pose(x=330, ground=1600, scale=2.1), expr="nervioso", look_x=1))


pj = capa(personajes); img.paste(pj, (0, 0), pj)
img.paste(frente, (0, 0), frente)
img.save(f"{OUT}/pinguino_01_integracion.jpg", quality=92)
# hoja: fondo en crudo · integración
hoja = Image.new("RGB", (2 * 540 + 20, 960), (16, 16, 16)); hoja.paste(fondo.resize((540, 960)), (0, 0)); hoja.paste(img.resize((540, 960)), (560, 0))
hoja.save(f"{OUT}/pinguino_01_antes_despues.jpg", quality=90); print("ok", OUT)
