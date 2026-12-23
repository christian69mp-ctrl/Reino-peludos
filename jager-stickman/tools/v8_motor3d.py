"""Vídeo 8 «Prehistoria» con el MOTOR 3D (Muse, 23-12: estándar para los largos nuevos; sale el lun 28-12 (fecha de su carpeta)).
Uso: python3 tools/v8_motor3d.py <bloque|todo|b01,b02|final> [--frames a b]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
ARGS = sys.argv[1:]
sys.argv = sys.argv[:1]
import largo3d  # noqa: E402
from jager import motor3d as M3  # noqa: E402

M3.NOVEDAD = "diorama"   # Novedad 3D de esta pieza (D-ESTUDIO-047)
import v8_escenas  # noqa: E402

ORDEN = ["gancho", "b01", "b02", "b03", "b04", "b05", "b06", "b07", "b08", "b99"]
# Re-ganchos sin voz, uno cada ~60 s, todos sacados de la locución (se pagan en el bloque siguiente).
REHOOK = {
    "b01": [(30.0, "TU CEREBRO ERA MÁS GRANDE QUE HOY")],
    "b02": [(28.0, "PARA DESAYUNAR… HUESOS")],
    "b03": [(30.0, "HOY TOCA CAZAR… ¿UN MAMUT?")],
    "b04": [(30.0, "LLEVAS UN NEANDERTAL DENTRO")],
    "b05": [(28.0, "UN LOBO QUE NO SE VA")],
    "b06": [(30.0, "ENTRAMOS DONDE NADIE VIVE")],
    "b07": [(30.0, "UNA FLAUTA DE HUESO DE BUITRE")],
    "b08": [(30.0, "¿SOBREVIVIRÍAS? AHORA LO VEMOS")],
}
ETIQ = {}   # el vídeo ya tiene su propio marcador (reloj y barra de vida)

if __name__ == "__main__":
    largo3d.run(v8_escenas.BLOQUES, "v8m3", ORDEN, REHOOK, ETIQ, "salida/video08_prehistoria_MOTOR3D_v2_USAR_ESTE.mp4", ARGS)
