"""Rehace solo el audio de los bloques del vídeo 2 (con su música propia)."""
import os
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
sys.argv = sys.argv[:1]
from jager import montaje as M  # noqa: E402
from jager.voz import mouth_track  # noqa: E402
import v2_parte1, v2_parte2, v2_parte3  # noqa: E402,E401

M.MUSIC = "vals_oscuro"
for mod in (v2_parte1, v2_parte2, v2_parte3):
    for name, (voice, out, scenes) in mod.BLOQUES.items():
        total = len(mouth_track(voice, M.FPS)) / M.FPS + 0.4
        scenes[-1].t1 = max(scenes[-1].t1, total)
        wav = os.path.splitext(out)[0] + "_mezcla.wav"
        M.build_audio(voice, scenes, total, wav)
        tmp = out + ".tmp.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", tmp], check=True)
        os.replace(tmp, out)
        print("ok", name, flush=True)
