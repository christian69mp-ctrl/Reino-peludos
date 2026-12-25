"""Botón «SUSCRÍBETE» animado a mitad del vídeo largo (Muse 25-12, desde v09). Sin voz: solo imagen; el audio se copia tal cual.
Uso: python3 tools/boton_suscribe.py entrada.mp4 salida.mp4 [segundo]   (por defecto, la mitad del vídeo)
4 s: entra con rebote, llega el cursor, clic → «SUSCRITO ✓» y la campana suena, y sale.
"""
import math
import os
import subprocess
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager.fx import text_center  # noqa: E402

W, H, FPS, DUR = 1920, 1080, 30, 4.0
CX, CY = 1490, 905            # abajo a la derecha (la barra de vida y el reloj están a la izquierda)
RED = (0.90, 0.10, 0.12)
GREY = (0.32, 0.32, 0.34)


def ease_back(u):
    u = max(0.0, min(1.0, u)); s = 1.9
    return 1 + (s + 1) * (u - 1) ** 3 + s * (u - 1) ** 2


def pill(c, x, y, w, h):
    r = h / 2
    c.new_path(); c.arc(x - w / 2 + r, y, r, math.pi / 2, 3 * math.pi / 2); c.arc(x + w / 2 - r, y, r, -math.pi / 2, math.pi / 2); c.close_path()


def campana(c, x, y, s, ang):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-22, 14); c.curve_to(-22, -30, 22, -30, 22, 14); c.line_to(28, 22); c.line_to(-28, 22); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill()
    c.arc(0, 28, 7, 0, 2 * math.pi); c.fill(); c.restore()


def cursor(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0); c.line_to(0, 46); c.line_to(12, 35); c.line_to(21, 55); c.line_to(29, 51); c.line_to(20, 32); c.line_to(36, 32); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(0, 0, 0); c.set_line_width(3); c.stroke(); c.restore()


def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    k = ease_back(t / 0.45) * (1 - max(0.0, (t - 3.55) / 0.45) ** 2 if t > 3.55 else ease_back(t / 0.45))
    if t > 3.55:
        k = max(0.0, 1 - ((t - 3.55) / 0.45) ** 2)
    clic = t >= 1.75
    pulse = 1 - 0.07 * math.exp(-((t - 1.75) / 0.08) ** 2)
    c.save(); c.translate(CX, CY); c.scale(k * pulse, k * pulse)
    pill(c, 6, 8, 560, 120); c.set_source_rgba(0, 0, 0, 0.45); c.fill()
    pill(c, 0, 0, 560, 120); c.set_source_rgb(*(GREY if clic else RED)); c.fill_preserve()
    c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke()
    text_center(c, "SUSCRITO ✓" if clic else "SUSCRÍBETE", -40, 0, 62, (1, 1, 1), outline=0)
    ang = 0.45 * math.sin((t - 1.9) * 28) * math.exp(-(t - 1.9) * 2.2) if t > 1.9 else 0.0
    campana(c, 205, -4, 1.0, ang)
    c.restore()
    if 0.8 < t < 3.4:                      # el cursor llega, hace clic y se va
        u = min(1.0, (t - 0.8) / 0.9); u = 1 - (1 - u) ** 3
        x = CX + 330 - 260 * u + max(0.0, t - 2.4) * 260; y = CY + 170 - 150 * u + max(0.0, t - 2.4) * 120
        cursor(c, x, y, 1.3 * (0.85 if 1.68 < t < 1.85 else 1.0))
    return s


def main():
    src, dst = sys.argv[1], sys.argv[2]
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    t0 = float(sys.argv[3]) if len(sys.argv) > 3 else round(d / 2, 2)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-filter_complex", f"[1:v]setpts=PTS-STARTPTS+{t0}/TB[b];[0:v][b]overlay=0:0:eof_action=pass:format=auto[v]",
                          "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-r", "30", "-c:a", "copy", "-movflags", "+faststart", dst], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(bytes(frame(i / FPS).get_data()))
    p.stdin.close(); p.wait()
    print(dst, "botón en", t0)


if __name__ == "__main__":
    if sys.argv[1] == "--prueba":
        for t in (0.3, 1.5, 2.2):
            frame(t).write_to_png(f"{sys.argv[2]}_{t}.png")
    else:
        main()
