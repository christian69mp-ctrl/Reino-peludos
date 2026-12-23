"""Renderiza un vídeo largo existente con el MOTOR 3D (jager/motor3d.py + motor 2): misma voz, 0 créditos.

Uso desde una configuración (p. ej. tools/v7_motor3d.py):
    largo3d.run(modulo, prefijo, orden, rehooks, etiquetas, final, args)
args: <bloque|todo|final> [--frames a b]
  - bloque/todo: renderiza salida/<prefijo>_<bloque>.mp4
  - final: une los bloques en <final> (loudnorm -14 LUFS y limitador, pico ≤ -1,5 dBFS)
"""
import os
import subprocess
import sys

os.environ["MOTOR3D"] = "1"
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import audio as A  # noqa: E402
from jager import montaje as M  # noqa: E402

M.MOTOR3D = True
A.DUCK_MUSIC = 0.25          # música por debajo de la voz


def render(bloques, prefijo, nombre, rehooks, etiquetas, frames=None):
    voice, _, scenes = bloques[nombre]
    M.REHOOKS = rehooks.get(nombre, [])
    M.ETIQUETA = etiquetas.get(nombre)
    out = f"salida/{prefijo}_{nombre}.mp4" if frames is None else f"salida/_{prefijo}_{nombre}_prueba.mp4"
    fr = range(int(frames[0] * M.FPS), int(frames[1] * M.FPS)) if frames else None
    print(M.montar(scenes, voice, out, frames=fr), flush=True)


def final(prefijo, orden, out):
    lista = f"salida/_lista_{prefijo}.txt"
    with open(lista, "w") as f:
        for n in orden:
            f.write(f"file '{os.path.abspath(f'salida/{prefijo}_{n}.mp4')}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.79:level=false",
                    "-movflags", "+faststart", out], check=True)
    os.remove(lista)
    print("ok", out)


def run(bloques, prefijo, orden, rehooks, etiquetas, out, args):
    nombre = args[0]
    if nombre == "final":
        return final(prefijo, orden, out)
    fr = (float(args[args.index("--frames") + 1]), float(args[args.index("--frames") + 2])) if "--frames" in args else None
    for n in (orden if nombre == "todo" else nombre.split(",")):
        render(bloques, prefijo, n, rehooks, etiquetas, fr)
