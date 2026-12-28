"""Comprobaciones de las portadas de la tanda 3:
1) hoja de los 3 recortes por portada (9:16 entero · 3:4 de la cuadrícula de IG · miniatura de Shorts);
2) maquetas del perfil de Instagram (3 columnas, recorte 3:4) con las 10 nuevas encima de las 13 actuales:
   (a) COLUMNAS: ciclo A→B→C en orden de publicación; (b) FILAS: bloques de 3 del mismo color.
Las 13 actuales son aproximadas: portada de refuerzo si existe, si no un fotograma del propio Short."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R); sys.path.insert(0, f"{R}/tools")
import portadas_t3 as PT  # noqa: E402
OUT = f"{R}/salida/reels_t3"; FB = PT.FB
f = lambda s: ImageFont.truetype(FB, s)

def crop34(img): return img.crop((0, 240, 1080, 1680))

# 1) recortes
por = [(pid, Image.open(f"{PT.OUT}/{pid}_portada.jpg")) for pid, *_ in PT.PORT]
cw = 20 + 3 * 300 + 2 * 20 + 20
hoja = Image.new("RGB", (cw, 80 + len(por) * 560), (18, 18, 20)); d = ImageDraw.Draw(hoja)
for j, t in enumerate(["9:16 entero", "3:4 cuadrícula IG", "Shorts (miniatura)"]): d.text((20 + j * 320, 24), t, font=f(30), fill=(230, 230, 230))
for i, (pid, im) in enumerate(por):
    y = 80 + i * 560
    hoja.paste(im.resize((300, 533)), (20, y))
    hoja.paste(crop34(im).resize((300, 400)), (340, y))
    hoja.paste(im.resize((168, 299)), (660, y)); d.text((660, y + 310), pid, font=f(22), fill=(200, 200, 200))
hoja.save(f"{OUT}/T3_portadas_3_recortes.jpg", quality=90)

# 2) feed
ACT = ["n09_dinos", "n08_piratas", "n17_radio", "n14_titanic", "n12_tesoro", "n11_espumillon", "n07_vikingos",
       "n06_uranio", "n03_nicolas", "n01_gato", "n02_krampus", "n04_perchta", "n05_mari"]   # orden supuesto: más reciente primero

def actual(sid):
    p = f"{R}/salida/portadas_refuerzo/{sid}_portada_IG.jpg"
    if os.path.exists(p): return Image.open(p).convert("RGB")
    tmp = f"{OUT}/_{sid}.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.0", "-i", f"{R}/salida/shorts/{sid}.mp4", "-frames:v", "1", tmp], check=True)
    im = Image.open(tmp).convert("RGB"); os.remove(tmp); return im

viejas = [actual(s) for s in ACT]
orden_pub = [p for p in PT.PORT]                  # orden de publicación 1..10 (ya en la lista)

def feed(colores, nombre, titulo):
    nuevas = []
    for (pid, cl, banner, ps, ex, obj, jx), c in zip(orden_pub, colores):
        im, _ = PT.portada(pid + "_mq", c, banner, ps, ex, obj, jx); os.remove(f"{PT.OUT}/{pid}_mq_portada.jpg"); nuevas.append(im)
    posts = list(reversed(nuevas)) + viejas          # el más reciente arriba a la izquierda
    tw, th, g = 240, 320, 4
    rows = (len(posts) + 2) // 3
    img = Image.new("RGB", (3 * tw + 2 * g + 40, 110 + rows * (th + g) + 20), (255, 255, 255)); d = ImageDraw.Draw(img)
    d.text((20, 20), titulo, font=f(30), fill=(20, 20, 20)); d.text((20, 62), "arriba: las 10 nuevas · debajo: las 13 publicadas (aprox.)", font=f(20), fill=(110, 110, 110))
    for i, im in enumerate(posts):
        x, y = 20 + (i % 3) * (tw + g), 110 + (i // 3) * (th + g)
        img.paste(crop34(im).resize((tw, th)), (x, y))
        if i == 10: d.line([(20, y - 2), (20 + 3 * tw + 2 * g, y - 2)], fill=(228, 32, 38), width=3)
    img.save(f"{OUT}/{nombre}", quality=90); return img

a = feed(["A", "B", "C"] * 3 + ["A"], "T3_feed_COLUMNAS.jpg", "COLUMNAS · ciclo A→B→C (cualquier día)")
b = feed(["C"] + ["A"] * 3 + ["B"] * 3 + ["C"] * 3, "T3_feed_FILAS.jpg", "FILAS · bloques de 3 del mismo color")
both = Image.new("RGB", (a.width + b.width + 30, max(a.height, b.height)), (230, 230, 230)); both.paste(a, (0, 0)); both.paste(b, (a.width + 30, 0))
both.save(f"{OUT}/T3_feed_comparacion.jpg", quality=90)
print("ok")
