"""Rehace SOLO el audio de los bloques ya renderizados (sin volver a dibujar)."""
import importlib
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
from jager.montaje import build_audio, FPS  # noqa: E402
from jager.voz import mouth_track  # noqa: E402

def remux(video, wav):
    tmp = video + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", tmp], check=True)
    os.replace(tmp, video)

MODS = sys.argv[1:]
sys.argv = sys.argv[:1]
for mod in MODS:
    m = importlib.import_module(mod)
    if mod == "gancho_v3":
        import gancho_v2 as V2
        V2.VOICE = "salida/voz/gancho_manu_toma1.mp3"
        wav = "salida/gancho_v3_mezcla.wav"
        V2.build_audio(wav)
    else:
        track = mouth_track(m.VOICE, FPS)
        total = len(track) / FPS + 0.4
        m.SCENES[-1].t1 = max(m.SCENES[-1].t1, total)
        wav = os.path.splitext(m.OUT)[0] + "_mezcla.wav"
        build_audio(m.VOICE, m.SCENES, total, wav)
    remux(m.OUT if mod != "gancho_v3" else "salida/gancho_v3.mp4", wav)
    print("ok", mod)
