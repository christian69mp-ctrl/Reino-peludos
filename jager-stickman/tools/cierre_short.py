"""Cierre de serie para Shorts (Muse 24-12): 2 s finales «LA HISTORIA COMPLETA ESTÁ EN EL VÍDEO LARGO» + flecha al botón
de «vídeo relacionado» (abajo a la izquierda, sobre el título). Solo texto en pantalla, sin voz.
Uso: python3 tools/cierre_short.py salida/shorts/n12_tesoro.mp4 [...]  ->  salida/shorts/<nombre>_CIERRE.mp4
"""
import math
import os
import subprocess
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager.fx import text_center  # noqa: E402

W, H = 1080, 1920
YEL = (1.0, 0.86, 0.15)
RED = (0.92, 0.12, 0.15)


def tarjeta(path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgba(0, 0, 0, 0.55); c.paint()
    for i, (t, col, sz) in enumerate((("LA HISTORIA", (1, 1, 1), 110), ("COMPLETA ESTÁ", (1, 1, 1), 110),
                                      ("EN EL VÍDEO", YEL, 130), ("LARGO", YEL, 170))):
        text_center(c, t, W / 2, 560 + i * 165 + (25 if i == 3 else 0), sz, col, "Inter Display", outline=16)
    # flecha curva hacia el botón de vídeo relacionado (abajo a la izquierda)
    x0, y0, x1, y1 = 640, 1300, 230, 1610
    for col, lw in (((1, 1, 1), 46), (RED, 28)):
        c.move_to(x0, y0); c.curve_to(x0, y1 - 60, x1 + 220, y1, x1, y1)
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    a = math.atan2(0, -1)
    for col, lw in (((1, 1, 1), 46), (RED, 28)):
        for d in (-1, 1):
            c.move_to(x1, y1); c.line_to(x1 + 80, y1 + d * 60)
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    text_center(c, "AQUÍ ABAJO", 560, 1720, 64, (1, 1, 1), "Inter Display", outline=10)
    s.write_to_png(path)


def main():
    png = "salida/shorts/_cierre_tarjeta.png"
    tarjeta(png)
    for f in sys.argv[1:]:
        out = f[:-4] + "_CIERRE.mp4"
        d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
        fc = (f"[0:v]trim=start={d - 0.05},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2,trim=duration=2,"
              f"boxblur=12:1,eq=brightness=-0.08,setpts=PTS-STARTPTS[fin];[fin][1:v]overlay=0:0:format=auto[card];"
              f"[0:v][card]concat=n=2:v=1:a=0,format=yuv420p[v];"
              f"[0:a]afade=t=out:st={d - 0.6}:d=0.6,apad=pad_dur=2[a]")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-loop", "1", "-t", "2", "-i", png, "-filter_complex", fc,
                        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-r", "30", "-c:a", "aac", "-b:a", "192k",
                        "-ar", "48000", "-t", f"{d + 2:.3f}", "-movflags", "+faststart", out], check=True)
        print(out)
    os.remove(png)


if __name__ == "__main__":
    main()
