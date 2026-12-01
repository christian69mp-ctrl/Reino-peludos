"""Banner del canal (2560x1440). Zona segura móvil/PC: 1546x423 centrada (x 507-2053, y 508-931).
Escritorio muestra 2560x423 (franja y 508-931). TV muestra todo."""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose  # noqa: E402
from jager import v5 as V5, v6 as V6, v7 as V7  # noqa: E402
from jager.fx import glow, rounded, text_center  # noqa: E402
from miniatura import YEL, big_text  # noqa: E402
from v4_comun import peasant  # noqa: E402

W, H = 2560, 1440
SX0, SX1, SY0, SY1 = 507, 2053, 508, 931
HOR = 840  # horizonte

s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
c = cairo.Context(s)

# cielo cálido (como el logo) con rayos de sol
g = cairo.LinearGradient(0, 0, 0, HOR)
g.add_color_stop_rgb(0, 0.98, 0.55, 0.15); g.add_color_stop_rgb(1, 1.0, 0.88, 0.55)
c.rectangle(0, 0, W, HOR); c.set_source(g); c.fill()
SUNX, SUNY = 1280, 300
for k in range(24):
    c.save(); c.translate(SUNX, SUNY); c.rotate(k * math.pi / 12)
    c.move_to(0, 0); c.arc(0, 0, 2400, -0.06, 0.06); c.close_path()
    c.set_source_rgba(1, 1, 1, 0.12); c.fill(); c.restore()
glow(c, SUNX, SUNY, 420, (1, 0.95, 0.7), 0.6)
c.arc(SUNX, SUNY, 120, 0, 2 * math.pi); c.set_source_rgb(1, 0.93, 0.55); c.fill()

def cloud(x, y, k):
    for dx, dy, r in ((0, 0, 50), (55, -20, 60), (115, 0, 48), (60, 18, 50)):
        c.arc(x + dx * k, y + dy * k, r * k, 0, 2 * math.pi)
    c.set_source_rgba(1, 1, 1, 0.9); c.fill()
for x, y, k in ((180, 160, 1.3), (620, 330, 0.9), (1850, 190, 1.2), (2300, 380, 0.9), (2150, 640, 0.7), (260, 620, 0.7)):
    cloud(x, y, k)
for x, y in ((900, 200), (960, 240), (1640, 150), (1700, 190)):     # gaviotas
    c.move_to(x - 22, y); c.curve_to(x - 10, y - 14, x - 4, y - 10, x, y); c.curve_to(x + 4, y - 10, x + 10, y - 14, x + 22, y)
    c.set_source_rgb(0.2, 0.15, 0.1); c.set_line_width(5); c.stroke()

# mar
g = cairo.LinearGradient(0, HOR, 0, H)
g.add_color_stop_rgb(0, 0.15, 0.62, 0.80); g.add_color_stop_rgb(1, 0.04, 0.25, 0.45)
c.rectangle(0, HOR, W, H - HOR); c.set_source(g); c.fill()
for row in range(10):
    y = HOR + 30 + row * 55
    c.move_to(0, y)
    for x in range(0, W + 80, 80):
        c.curve_to(x + 20, y - 10, x + 60, y - 10, x + 80, y)
    c.set_source_rgba(1, 1, 1, 0.10); c.set_line_width(4); c.stroke()

# barcos en los laterales de la franja de escritorio
V6.drakkar(c, 260, 880, 0.5, 0.0)
V7.ship_side(c, 2360, 885, 0.5, 0.0, facing=-1)

# islote de Jager (dentro de la zona segura)
c.save(); c.translate(1280, 950); c.scale(1, 0.12)
c.arc(0, 0, 860, 0, 2 * math.pi); c.restore()
c.set_source_rgb(0.97, 0.86, 0.60); c.fill_preserve(); c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(5); c.stroke()

# Jager saludando (cuerpo entero dentro de la zona segura)
draw_jager(c, pose("saludo", Pose(x=770, ground=905, scale=1.18), expr="feliz"))

# título
big_text(c, "JAGER", 1440, 640, 190, YEL, -3, outline=22)
text_center(c, "HISTORIA · CURIOSIDADES · ¿SOBREVIVIRÍAS…?", 1440, 775, 50, (1, 1, 1), "Inter Display", outline=12)
rounded(c, 1150, 815, 580, 74, 37); c.set_source_rgb(0.85, 0.12, 0.12); c.fill()
text_center(c, "VÍDEO NUEVO CADA SEMANA", 1440, 853, 34, (1, 1, 1), "Inter Display")

# TV: personajes de la serie en una playa abajo
c.rectangle(0, 1330, W, 110); c.set_source_rgb(0.97, 0.86, 0.60); c.fill()
c.move_to(0, 1330); c.line_to(W, 1330); c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(5); c.stroke()
V6.viking(c, 330, 1340, 0.0, 1.05, 1, "feliz", horns=False, helmet=True, shield=True)
V5.gladiator(c, 680, 1340, 1.05, 0.0, 1)
V6.viking(c, 1880, 1340, 0.0, 1.05, -1, "feliz", horns=True, beard=(0.55, 0.3, 0.12))
V7.pirate(c, 2230, 1340, 0.0, 1.05, -1, "feliz", patch=True)
V7.treasure_chest(c, 1280, 1335, 0.8, open_=1.0)

os.makedirs("canal", exist_ok=True)
s.write_to_png("canal/banner_jager_2560x1440.png")

# vistas previas de las tres posiciones
SP = sys.argv[1] if len(sys.argv) > 1 else "canal"
pv = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1280, 1400)
p = cairo.Context(pv); p.set_source_rgb(0.12, 0.12, 0.12); p.paint()
def put(src, sx, sy, sw, sh, dx, dy, k, label):
    p.save(); p.rectangle(dx, dy, sw * k, sh * k); p.clip()
    p.translate(dx - sx * k, dy - sy * k); p.scale(k, k); p.set_source_surface(src, 0, 0); p.paint(); p.restore()
    text_center(p, label, dx + sw * k / 2, dy - 22, 26, (1, 1, 1))
put(s, 0, 0, W, H, 0, 50, 0.5, "TV (completo)")
put(s, 0, SY0, W, SY1 - SY0, 0, 860, 0.5, "ESCRITORIO")
put(s, SX0, SY0, SX1 - SX0, SY1 - SY0, 253, 1130, 0.5, "MÓVIL / TABLET")
pv.write_to_png(os.path.join(SP, "banner_preview.png"))
