"""Miniatura «profesional»: fondo ilustrado (IA) + Jager enorme recortado con contorno blanco + texto gigante.

Uso: python3 tools/miniatura_ia.py fondo.png salida.png "LÍNEA 1" "LÍNEA 2" [pose] [expr] [lado]
"""
import math
import os
import sys

import cairo
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager import Pose, draw_jager, pose, world_joints  # noqa: E402
from jager.fx import text_center  # noqa: E402

W, H = 1920, 1080
INK = (0.06, 0.06, 0.07)
YEL = (1.0, 0.88, 0.10)


def load_bg(path):
    """Carga cualquier imagen (png/jpg/webp) escalada y recortada a 1920x1080."""
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
                          "-f", "rawvideo", "-pix_fmt", "bgra", "-"], capture_output=True, check=True).stdout
    arr = np.frombuffer(raw, np.uint8).reshape(H, W, 4).copy()
    return cairo.ImageSurface.create_for_data(memoryview(arr), cairo.FORMAT_ARGB32, W, H, W * 4), arr


def jager_layer(name, expr, x, head_y, scale):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    p = pose(name, Pose(x=x, ground=0, scale=scale), expr=expr)
    p = p.copy(ground=head_y - world_joints(p)["head"][1])
    draw_jager(c, p)
    return s, p


def outline(surf, r=14, col=(1, 1, 1)):
    """Contorno grueso alrededor del recorte (dilatación de la máscara alfa)."""
    a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, 3] > 10
    m = a.copy()
    for dy in range(-r, r + 1, 3):
        for dx in range(-r, r + 1, 3):
            if dx * dx + dy * dy <= r * r:
                sh = np.zeros_like(a)
                ys0, ys1 = max(0, dy), H + min(0, dy); xs0, xs1 = max(0, dx), W + min(0, dx)
                sh[ys0:ys1, xs0:xs1] = a[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
                m |= sh
    out = np.zeros((H, W, 4), np.uint8)
    out[m] = (int(col[2] * 255), int(col[1] * 255), int(col[0] * 255), 255)
    return cairo.ImageSurface.create_for_data(memoryview(out), cairo.FORMAT_ARGB32, W, H, W * 4), out


def big_text(ctx, s, x, y, size, col, rot=-4):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(rot))
    text_center(ctx, s, 10, 12, size, (0, 0, 0), "Inter Display", outline=size * 0.30, alpha=0.5)
    text_center(ctx, s, 0, 0, size, col, "Inter Display", outline=size * 0.24, outline_color=INK)
    ctx.restore()


def compose(bg_path, out, l1, l2, name="sorpresa", expr="flipando", side="left", circle=None):
    bg, _bgarr = load_bg(bg_path)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
    ctx.set_source_surface(bg, 0, 0); ctx.paint()
    # oscurecer un poco el lado del personaje y dar viñeta para que resalte
    xj = 470 if side == "left" else 1450
    g = cairo.RadialGradient(xj, 560, 100, xj, 560, 900)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45)
    ctx.set_source(g); ctx.paint()
    jl, p = jager_layer(name, expr, xj, 520, 5.6)
    ol, _olarr = outline(jl, 16)
    ctx.set_source_surface(ol, 0, 0); ctx.paint()
    ctx.set_source_surface(jl, 0, 0); ctx.paint()
    if circle:
        cx, cy, r = circle
        for col, w in ((INK, 30), ((0.93, 0.10, 0.12), 18)):
            ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.stroke()
    tx = 1300 if side == "left" else 620
    big_text(ctx, l1, tx, 150, 120, (1, 1, 1))
    big_text(ctx, l2, tx + 40, 950, 150, YEL)
    small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1280, 720); c2 = cairo.Context(small)
    c2.scale(1280 / W, 720 / H); c2.set_source_surface(s, 0, 0); c2.get_source().set_filter(cairo.FILTER_BEST); c2.paint()
    small.write_to_png(out)
    print(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    circ = tuple(float(v) for v in a[7].split(",")) if len(a) > 7 else None
    compose(a[0], a[1], a[2], a[3], *(a[4:7]), circle=circ)
