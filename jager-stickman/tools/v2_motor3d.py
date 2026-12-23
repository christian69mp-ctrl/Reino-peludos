"""Vídeo 2 «Tradiciones terroríficas» con el MOTOR 3D (Christian 23-12: «todo en el motor 3D»; Muse: sale dom 27-12 con este archivo).
Mismas escenas, voz, música, re-ganchos y marcador «TOP 10 · Nº X» que la versión MOTOR2.
Uso: python3 tools/v2_motor3d.py <bloque|todo|b10,b09|final> [--frames a b]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
ARGS = sys.argv[1:]
sys.argv = sys.argv[:1]
import largo3d  # noqa: E402
from jager import motor3d as M3  # noqa: E402

M3.NOVEDAD = "vertigo"   # Novedad 3D de esta pieza (D-ESTUDIO-047)
from jager import montaje as M  # noqa: E402
import v2_parte1, v2_parte2, v2_parte3  # noqa: E402,E401
from v2_motor2 import REHOOK, NUM  # noqa: E402

M.MUSIC = "vals_oscuro"
BLOQUES = {}
for mod in (v2_parte1, v2_parte2, v2_parte3):
    BLOQUES.update(mod.BLOQUES)
ORDEN = ["gancho", "b10", "b09", "b08", "b07", "b06", "b05", "b04", "b03", "b02", "b01", "b99"]
ETIQ = {k: f"TOP 10 · Nº {v}" for k, v in NUM.items()}

if __name__ == "__main__":
    largo3d.run(BLOQUES, "v2m3", ORDEN, REHOOK, ETIQ, "salida/video02_tradiciones_terrorificas_MOTOR3D_v2_USAR_ESTE.mp4", ARGS)
