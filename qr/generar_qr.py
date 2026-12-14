import sys, random, math
import qrcode
from qrcode.constants import ERROR_CORRECT_H
from PIL import Image, ImageDraw, ImageFont

URL = sys.argv[1]
OUT = sys.argv[2]
random.seed(1014)

qr = qrcode.QRCode(error_correction=ERROR_CORRECT_H, border=0)
qr.add_data(URL); qr.make(fit=True)
M = qr.get_matrix(); n = len(M)

G = int(n * 2.6)          # grid de módulos
S = 30                    # píxeles por módulo
PAD = 2 * S
W = G * S + PAD * 2
H = W + 6 * S             # espacio para el texto

def heart(gx, gy):
    # coordenadas normalizadas centradas, y hacia arriba
    x = (gx + 0.5 - G / 2) / (G / 2) * 1.2
    y = -((gy + 0.5 - G / 2) / (G / 2)) * 1.2 + 0.12
    return (x * x + y * y - 1) ** 3 - x * x * y ** 3 <= 0

# colocar el QR en la zona ancha del corazón
q = 4  # zona tranquila
ox = (G - n) // 2
oy = int(G * 0.40 - n / 2)
for gy in range(oy - q, oy + n + q):
    for gx in range(ox - q, ox + n + q):
        assert heart(gx, gy), "el QR no cabe en el corazón"

img = Image.new("RGB", (W, H), "#fff7f8")
d = ImageDraw.Draw(img)

def cell(gx, gy):
    return PAD + gx * S, PAD + gy * S

# fondo blanco del QR (redondeado)
x0, y0 = cell(ox - q + 0.5, oy - q + 0.5)
x1, y1 = cell(ox + n + q - 0.5, oy + n + q - 0.5)
d.rounded_rectangle([x0, y0, x1, y1], radius=S * 2, fill="white")

palette = ["#ffb3c1", "#ffc4d0", "#ffa5b6", "#ffd1db", "#ffbccb"]
for gy in range(G):
    for gx in range(G):
        if not heart(gx, gy):
            continue
        if ox - q <= gx < ox + n + q and oy - q <= gy < oy + n + q:
            continue
        if random.random() < 0.55:
            x, y = cell(gx, gy)
            r = S * random.uniform(0.32, 0.46)
            cx, cy = x + S / 2, y + S / 2
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=random.choice(palette))

DARK = "#8e0018"
def is_finder(r, c):
    return (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)

for r in range(n):
    for c in range(n):
        if M[r][c] and not is_finder(r, c):
            x, y = cell(ox + c, oy + r)
            m = 0
            d.rounded_rectangle([x + m, y + m, x + S - m, y + S - m], radius=S * 0.22, fill=DARK)

# ojos del QR redondeados
for (r, c) in [(0, 0), (0, n - 7), (n - 7, 0)]:
    x, y = cell(ox + c, oy + r)
    d.rounded_rectangle([x, y, x + 7 * S, y + 7 * S], radius=S * 1.3, fill=DARK)
    d.rounded_rectangle([x + S, y + S, x + 6 * S, y + 6 * S], radius=S * 0.9, fill="white")
    d.rounded_rectangle([x + 2 * S, y + 2 * S, x + 5 * S, y + 5 * S], radius=S * 0.6, fill=DARK)

font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf", int(S * 2.6))
txt = "Para Ainara"
tw = d.textlength(txt, font=font)
d.text(((W - tw) / 2, G * S + PAD - S * 0.5), txt, font=font, fill=DARK)

img.save(OUT)
print("version", qr.version, "modulos", n, "px", img.size)
