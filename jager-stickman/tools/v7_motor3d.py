"""Vídeo 7 «Piratas» con el MOTOR 3D (Muse, 23-12: estándar para los largos nuevos; sale el sáb 26-12).
Uso: python3 tools/v7_motor3d.py <bloque|todo|b01,b02|final> [--frames a b]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
ARGS = sys.argv[1:]
sys.argv = sys.argv[:1]
import largo3d  # noqa: E402
from jager import motor3d as M3  # noqa: E402

M3.NOVEDAD = "oleaje"   # Novedad 3D de esta pieza (D-ESTUDIO-047)
import v7_escenas  # noqa: E402

ORDEN = ["gancho", "b01", "b02", "b03", "b04", "b05", "b06", "b07", "b08", "b99"]
# Re-ganchos sin voz, uno cada ~60 s, todos sacados de la locución (se pagan en el bloque siguiente).
REHOOK = {
    "b01": [(28.0, "EL CONTRATO PIRATA TENÍA SEGURO")],
    "b02": [(30.0, "Y AHORA… GALLETAS CON GUSANOS")],
    "b03": [(35.0, "EL PIRATA MÁS TEMIDO… ¿NO MATABA?")],
    "b04": [(25.0, "SE PONÍA FUEGO BAJO EL SOMBRERO")],
    "b05": [(38.0, "SOLO ELLAS DOS SE QUEDARON A PELEAR")],
    "b06": [(22.0, "¿Y EL TESORO ENTERRADO?")],
    "b07": [(35.0, "EL BAÑO: UN AGUJERO SOBRE EL MAR")],
    "b08": [(30.0, "¿SOBREVIVIRÍAS? AHORA LO VEMOS")],
}
ETIQ = {}   # el vídeo ya tiene su propio marcador (reloj y barra de vida)

if __name__ == "__main__":
    largo3d.run(v7_escenas.BLOQUES, "v7m3", ORDEN, REHOOK, ETIQ, "salida/video07_piratas_MOTOR3D_v2_USAR_ESTE.mp4", ARGS)
