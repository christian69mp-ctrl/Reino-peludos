"""ANTES y DESPUÉS del estilo 2D mejorado, en la MISMA escena (Short n17, salón con la crema de radio).
ANTES: fotograma real del reel publicado (t = 7 s).
DESPUÉS: la misma escena con la ficha de «estilo 2D mejorado»:
 - punch-in a plano medio (la cara de Jager manda) y pose más marcada en silueta;
 - desenfoque de movimiento en el brazo que señala (estelas de la pose anterior);
 - luz con intención: foco cálido sobre Jager y luz verde del radio que le tiñe un lado (luz y sombra simples);
 - parallax de 3 capas: el fondo algo desenfocado, la escena y un primer término desenfocado (borla de cortina y frasco);
 - subtítulo palabra a palabra con la palabra clave grande en amarillo, en zona segura (sin tapar la cara,
   lejos de los botones de la derecha y del pie) y pegatina del dato.
Salida: salida/reels_t3/T3_antes_despues.jpg (+ versión con las zonas seguras marcadas)."""
import math, os, subprocess, sys
import cairo
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R)
from jager import Pose, pose, draw_jager, mix_pose, rig  # noqa: E402
rig.JERSEY_NAME = ""
from jager import v12 as V  # noqa: E402
from jager.anim import shadow  # noqa: E402
OUT = f"{R}/salida/reels_t3"; os.makedirs(OUT, exist_ok=True)
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
WW, WH = 1920, 1080


def capa(dibuja, blur=0):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, WW, WH); ctx = cairo.Context(s); ctx.set_antialias(cairo.ANTIALIAS_BEST); dibuja(ctx)
    p = f"{OUT}/_capa.png"; s.write_to_png(p); im = Image.open(p).convert("RGBA"); os.remove(p)
    return im.filter(ImageFilter.GaussianBlur(blur)) if blur else im


def despues():
    lt = 2.0
    JP = pose("senalar", Pose(x=850, ground=1090, scale=2.25), expr="flipando")
    J0 = pose("sorpresa", Pose(x=850, ground=1090, scale=2.25), expr="flipando")
    fondo = capa(lambda c: V.salon_victoriano(c, lt), blur=3)                 # capa 3: fondo
    def luz(c):                                                               # luz con intención
        g = cairo.RadialGradient(860, 420, 40, 860, 520, 700); g.add_color_stop_rgba(0, 1, 0.85, 0.6, 0.18); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.set_source(g); c.paint()
        g = cairo.RadialGradient(1090, 560, 30, 1090, 560, 330); g.add_color_stop_rgba(0, 0.55, 1, 0.45, 0.3); g.add_color_stop_rgba(1, 0.4, 1, 0.3, 0); c.set_source(g); c.paint()
        g = cairo.RadialGradient(960, 540, 500, 960, 540, 1300); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45); c.set_source(g); c.paint()
    def escena(c):                                                            # capa 2: Jager + objeto
        shadow(c, 850, 1094, 170)
        for k, a in ((0.2, 0.16), (0.45, 0.26), (0.7, 0.4)):              # estelas del brazo (desenfoque de movimiento)
            c.push_group(); draw_jager(c, mix_pose(J0, JP, k)); c.pop_group_to_source(); c.paint_with_alpha(a)
        draw_jager(c, JP)
        V.radium_jar(c, 1095, 600, 1.15, "CREMA", lt)
        g = cairo.RadialGradient(700, 640, 10, 700, 640, 160)                 # rebote de luz verde en el lado de Jager que da al frasco
    def frente(c):                                                            # capa 1: primer término desenfocado
        c.set_source_rgb(0.42, 0.1, 0.14); c.move_to(770, 0); c.curve_to(800, 300, 760, 700, 790, 1080); c.line_to(600, 1080); c.line_to(600, 0); c.close_path(); c.fill()
        c.set_source_rgb(0.9, 0.7, 0.25); c.arc(785, 760, 30, 0, 7); c.fill()
        c.set_source_rgb(0.75, 0.88, 0.95); c.rectangle(1130, 900, 90, 200); c.fill()
    mundo = fondo
    for im in (capa(escena), capa(luz), capa(frente, blur=14)): mundo = Image.alpha_composite(mundo, im)
    # cámara: punch-in (ventana 9:16 de 495x880 centrada en la cara y el frasco) → 1080x1920
    cx, cy, w = 965, 560, 470; h = w * 16 / 9
    v = mundo.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((1080, 1920), Image.LANCZOS).convert("RGB")
    d = ImageDraw.Draw(v)
    # pegatina del dato (arriba, dentro de la zona segura)
    f = ImageFont.truetype(FB, 120); t = "RADIACTIVA"; tw = f.getlength(t)
    st = Image.new("RGBA", (int(tw) + 80, 190), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle([0, 0, st.width - 1, 189], 26, fill=(228, 32, 38)); ds.text((40, 26), t, font=f, fill=(255, 255, 255), stroke_width=7, stroke_fill=(20, 16, 22))
    st = st.rotate(4, expand=True, resample=Image.BICUBIC); v.paste(st, ((1080 - st.width) // 2 - 30, 250), st)
    # subtítulo palabra a palabra: «Te la habrías UNTADO» con la clave grande en amarillo, bajo la cara y lejos de la derecha
    f1, f2 = ImageFont.truetype(FB, 78), ImageFont.truetype(FB, 150)
    l1 = "TE LA HABRÍAS"; d.text(((960 - f1.getlength(l1)) / 2, 1240), l1, font=f1, fill=(255, 255, 255), stroke_width=9, stroke_fill=(20, 16, 22))
    l2 = "UNTADO"; d.text(((960 - f2.getlength(l2)) / 2, 1330), l2, font=f2, fill=(255, 214, 0), stroke_width=12, stroke_fill=(20, 16, 22))
    return v


def zonas(im):
    im = im.copy(); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, 0, 1080, 220], fill=(255, 0, 0, 70)); d.rectangle([0, 1540, 1080, 1920], fill=(255, 0, 0, 70)); d.rectangle([960, 220, 1080, 1540], fill=(255, 0, 0, 70))
    d.rectangle([0, 240, 1079, 1680], outline=(0, 120, 255, 255), width=6)
    f = ImageFont.truetype(FB, 34); d.text((20, 1700), "rojo: interfaz de Reels/Shorts · azul: recorte 3:4 del perfil", font=f, fill=(255, 255, 255))
    return im


if __name__ == "__main__":
    a = f"{OUT}/_antes.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "7.0", "-i", f"{R}/salida/shorts/n17_radio.mp4", "-frames:v", "1", a], check=True)
    antes = Image.open(a).convert("RGB"); os.remove(a)
    desp = despues(); desp.save(f"{OUT}/T3_despues_n17.jpg", quality=92)
    fT, fs = ImageFont.truetype(FB, 64), ImageFont.truetype(FB, 30)
    for nombre, b, c in (("T3_antes_despues.jpg", antes, desp), ("T3_antes_despues_zonas.jpg", zonas(antes), zonas(desp))):
        hoja = Image.new("RGB", (2 * 1080 + 60, 1920 + 150), (18, 18, 20)); d = ImageDraw.Draw(hoja)
        d.text((20, 40), "ANTES · reel publicado (n17, 7 s)", font=fT, fill=(255, 255, 255)); d.text((1120, 40), "DESPUÉS · 2D mejorado", font=fT, fill=(255, 214, 0))
        hoja.paste(b, (20, 130)); hoja.paste(c, (1120, 130)); hoja.save(f"{OUT}/{nombre}", quality=88)
    print("ok")
