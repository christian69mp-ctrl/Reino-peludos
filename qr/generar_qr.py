"""QR que ES un corazón: el código girado 45° forma la punta y el cuerpo,
y dos lóbulos de módulos del mismo estilo cierran la forma por arriba.

Uso: python3 qr/generar_qr.py <url> <salida.png> [hueco]
"""
import sys, random
import qrcode
from qrcode.constants import ERROR_CORRECT_H
from PIL import Image, ImageDraw, ImageFont

URL, OUT = sys.argv[1], sys.argv[2]
GAP = int(sys.argv[3]) if len(sys.argv) > 3 else 2
random.seed(1014)

qr = qrcode.QRCode(error_correction=ERROR_CORRECT_H, border=0)
qr.add_data(URL); qr.make(fit=True)
M = qr.get_matrix(); n = len(M)

S = 40                       # píxeles por módulo
R = n / 2                    # radio de los lóbulos
EXT = int(R + GAP + 2)       # espacio extra a la izquierda y arriba
MARG = 6                     # margen alrededor
N = EXT + n + MARG
DARK = (142, 0, 24)
LOBE = DARK

img = Image.new("RGB", ((N + MARG) * S, (N + MARG) * S), "white")
d = ImageDraw.Draw(img)

def px(r, c):
    return (MARG + EXT + c) * S, (MARG + EXT + r) * S

def dot(r, c, col=DARK):
    x, y = px(r, c)
    d.rounded_rectangle([x, y, x + S, y + S], radius=S * 0.3, fill=col)

def finder(r, c):
    return (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)

# módulos del QR
for r in range(n):
    for c in range(n):
        if M[r][c] and not finder(r, c):
            dot(r, c)

# ojos redondeados
for (r, c) in [(0, 0), (0, n - 7), (n - 7, 0)]:
    x, y = px(r, c)
    d.rounded_rectangle([x, y, x + 7 * S, y + 7 * S], radius=S * 1.6, fill=DARK)
    d.rounded_rectangle([x + S, y + S, x + 6 * S, y + 6 * S], radius=S * 1.1, fill="white")
    d.rounded_rectangle([x + 2 * S, y + 2 * S, x + 5 * S, y + 5 * S], radius=S * 0.7, fill=DARK)

# lóbulos: semicírculos sobre el borde izquierdo y el superior
def lobe_left(r, c):   # c < -GAP
    return (r + 0.5 - R) ** 2 + (c + 0.5 + GAP) ** 2 <= R * R
def lobe_top(r, c):    # r < -GAP
    return (c + 0.5 - R) ** 2 + (r + 0.5 + GAP) ** 2 <= R * R

for r in range(-EXT, n):
    for c in range(-EXT, n):
        if (c < -GAP and 0 <= r < n and lobe_left(r, c)) or (r < -GAP and 0 <= c < n and lobe_top(r, c)):
            if random.random() < 0.5:
                dot(r, c, LOBE)

# girar 45° para que la esquina sin ojo sea la punta del corazón
img = img.rotate(-45, resample=Image.BICUBIC, expand=True, fillcolor="white")
img = img.crop(img.convert("L").point(lambda v: 255 if v < 200 else 0).getbbox())
w, h = img.size
pad = int(w * 0.08)
canvas = Image.new("RGB", (w + 2 * pad, h + 2 * pad + int(w * 0.12)), "white")
canvas.paste(img, (pad, pad))
cd = ImageDraw.Draw(canvas)
font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf", int(w * 0.07))
txt = "Para Ainara"
tw = cd.textlength(txt, font=font)
cd.text(((canvas.width - tw) / 2, h + pad * 1.3), txt, font=font, fill=DARK)
canvas.save(OUT)
print("versión", qr.version, "módulos", n, "px", canvas.size)
