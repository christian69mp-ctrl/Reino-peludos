"""Renderiza un vídeo largo existente con el MOTOR 3D (jager/motor3d.py + motor 2): misma voz, 0 créditos.

Uso desde una configuración (p. ej. tools/v7_motor3d.py):
    largo3d.run(modulo, prefijo, orden, rehooks, etiquetas, final, args)
args: <bloque|todo|final> [--frames a b]
  - bloque/todo: renderiza salida/<prefijo>_<bloque>.mp4
  - final: une los bloques en <final> (loudnorm en dos pasadas: -14 LUFS, pico ≤ -1,5 dBTP; LUT jager_cine + grano)
"""
import os
import subprocess
import sys

os.environ["MOTOR3D"] = "1"
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import audio as A  # noqa: E402
from jager import montaje as M  # noqa: E402

M.MOTOR3D = True
A.DUCK_MUSIC = 0.40          # al hablar, la música baja 8 dB
A.MUSIC_TARGET_DB = -20      # D-ESTUDIO-047: música a −20 dB bajo la voz
LUT = os.path.join(os.path.dirname(__file__), "..", "jager", "lut", "jager_cine.cube")
ACABADO = f"lut3d=file='{os.path.abspath(LUT)}',noise=c0s=7:c0f=t+u:c1s=3:c1f=t+u:c2s=3:c2f=t+u"   # LUT + grano de película


def render(bloques, prefijo, nombre, rehooks, etiquetas, frames=None):
    voice, _, scenes = bloques[nombre]
    M.REHOOKS = rehooks.get(nombre, [])
    M.ETIQUETA = etiquetas.get(nombre)
    out = f"salida/{prefijo}_{nombre}.mp4" if frames is None else f"salida/_{prefijo}_{nombre}_prueba.mp4"
    fr = range(int(frames[0] * M.FPS), int(frames[1] * M.FPS)) if frames else None
    print(M.montar(scenes, voice, out, frames=fr), flush=True)


def final(prefijo, orden, out):
    """Une los bloques y normaliza en dos pasadas (loudnorm lineal): −14 LUFS integrados, pico real ≤ −1,5 dBTP."""
    import json
    lista = f"salida/_lista_{prefijo}.txt"
    tmp = f"salida/_{prefijo}_unido.mkv"
    with open(lista, "w") as f:
        for n in orden:
            f.write(f"file '{os.path.abspath(f'salida/{prefijo}_{n}.mp4')}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                    "-c:v", "copy", "-c:a", "pcm_s16le", tmp], check=True)
    os.remove(lista)
    obj = "I=-14:TP=-1.5:LRA=11"
    pre = "alimiter=limit=0.35:attack=3:release=60:level=false,"     # recorta picos para que la ganancia lineal llegue a −14
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", tmp, "-af", pre + f"loudnorm={obj}:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    m = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    af = (pre + f"loudnorm={obj}:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
          f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}"
          ",aresample=48000,alimiter=limit=0.70:attack=1:release=40:level=false")   # loudnorm sale a 192 kHz: remuestrear ANTES del limitador
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp,
                    "-vf", ACABADO, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", af,
                    "-movflags", "+faststart", out], check=True)
    os.remove(tmp)
    ajusta(out)
    print("ok", out)


def mide(f):
    import re
    r = subprocess.run(["ffmpeg", "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    r = r[r.rindex("Summary"):]
    return float(re.search(r"I:\s+(-?[\d.]+)", r).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+)", r).group(1))


def ajusta(f, obj=-14.0, techo=-1.6):
    """Retoque fino de ganancia (solo audio) para clavar −14 LUFS sin pasar el pico de −1,5 dBTP."""
    for _ in range(3):
        i, tp = mide(f)
        g = obj - i
        if abs(g) < 0.15 and tp <= techo + 0.1:
            return
        af = f"volume={g:.2f}dB"
        if tp + g > techo:                       # la ganancia pasaría el pico: limitador con margen para el pico real
            af += ",aresample=192000,alimiter=limit=0.76:attack=1:release=50:level=false,aresample=48000"
        _remux(f, af)


def _remux(f, af):
    tmp = f[:-4] + "_aj.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-c:v", "copy", "-af", af,
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, f)


def run(bloques, prefijo, orden, rehooks, etiquetas, out, args):
    nombre = args[0]
    if nombre == "final":
        return final(prefijo, orden, out)
    fr = (float(args[args.index("--frames") + 1]), float(args[args.index("--frames") + 2])) if "--frames" in args else None
    for n in (orden if nombre == "todo" else nombre.split(",")):
        render(bloques, prefijo, n, rehooks, etiquetas, fr)
