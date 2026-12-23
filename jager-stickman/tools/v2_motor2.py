"""Vídeo 2 «Tradiciones terroríficas» · versión _v2_MOTOR2 (D-ESTUDIO-043): misma voz, 0 créditos.

Reutiliza las escenas de v2_parte1/2/3 y las pasa por el MOTOR 2 de jager/montaje.py:
tomas de ~5 s con encuadres distintos (ningún plano quieto > 4 s), cambio con desenfoque de movimiento y whoosh,
deriva continua, polvo en primer plano con paralaje, viñeta, sacudida en los impactos, música bajo la voz,
re-gancho cinético cada 60-90 s y marcador «TOP 10 · Nº X».
Uso: python3 tools/v2_motor2.py gancho|b10|...|b99|todo [--frames a b]   (salida: salida/v2m2_<bloque>.mp4)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
ARGS = sys.argv[1:]
sys.argv = sys.argv[:1]
from jager import audio as A  # noqa: E402
from jager import montaje as M  # noqa: E402
import v2_parte1, v2_parte2, v2_parte3  # noqa: E402,E401

M.MUSIC = "vals_oscuro"
M.MOTOR2 = True
A.DUCK_MUSIC = 0.25                       # música más baja bajo la voz (norma: música por debajo de la voz)

# Re-ganchos (sin voz, todos ciertos según el guion): uno cada 60-90 s.
REHOOK = {
    "b10": [(24.0, "Y ESTA ES LA MÁS SUAVE…")],
    "b08": [(22.0, "EN LA Nº 4 LLAMA A TU PUERTA UNA CALAVERA")],
    "b06": [(22.0, "QUEDAN 5… Y LLEGAN LAS PEORES")],
    "b04": [(22.0, "EN LA Nº 3, UNOS DUENDES SIERRAN EL MUNDO")],
    "b03": [(50.0, "LA Nº 1 TE RELLENA LA TRIPA DE PAJA")],
    "b02": [(28.0, "Y AHORA… LA PEOR DE TODAS")],
}
NUM = {"b10": 10, "b09": 9, "b08": 8, "b07": 7, "b06": 6, "b05": 5, "b04": 4, "b03": 3, "b02": 2, "b01": 1}


def bloques():
    d = {}
    for mod in (v2_parte1, v2_parte2, v2_parte3):
        d.update(mod.BLOQUES)
    return d


def render(name, frames=None):
    voice, _, scenes = bloques()[name]
    M.REHOOKS = REHOOK.get(name, [])
    M.ETIQUETA = f"TOP 10 · Nº {NUM[name]}" if name in NUM else None
    out = f"salida/v2m2_{name}.mp4" if frames is None else f"salida/_v2m2_{name}_prueba.mp4"
    fr = range(int(frames[0] * M.FPS), int(frames[1] * M.FPS)) if frames else None
    print(M.montar(scenes, voice, out, frames=fr), flush=True)


if __name__ == "__main__":
    name = ARGS[0]
    fr = (float(ARGS[ARGS.index("--frames") + 1]), float(ARGS[ARGS.index("--frames") + 2])) if "--frames" in ARGS else None
    names = ["gancho", "b10", "b09", "b08", "b07", "b06", "b05", "b04", "b03", "b02", "b01", "b99"] if name == "todo" else [name]
    for n in names:
        render(n, fr)
