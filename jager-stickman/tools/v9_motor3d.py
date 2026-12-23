"""Vídeo 9 «7 días sin dormir» con el MOTOR 3D (Christian, 23-12: «todo en el motor 3D»; sale el mié 30-12, fecha de su carpeta).
Uso: python3 tools/v9_motor3d.py <bloque|todo|b01,b02|final> [--frames a b]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
ARGS = sys.argv[1:]
sys.argv = sys.argv[:1]
import largo3d  # noqa: E402
from jager import motor3d as M3  # noqa: E402

M3.NOVEDAD = "rack_focus"   # Novedad 3D de esta pieza (D-ESTUDIO-047)
import v9_escenas  # noqa: E402

ORDEN = ['gancho', 'b01', 'b02', 'b03', 'b04', 'b05', 'b06', 'b07', 'b08', 'b99']
# Re-ganchos sin voz que anuncian el bloque siguiente (sacados de los capítulos).
REHOOK = {
    "b01": [(24.0, "HORA 17: COMO SI HUBIERAS BEBIDO")],
    "b02": [(28.0, "DÍA 2: TU CUERPO SE REBELA")],
    "b03": [(27.0, "DÍA 3: EMPIEZAS A VER COSAS")],
    "b04": [(28.0, "EL RÉCORD: 11 DÍAS SIN DORMIR")],
    "b05": [(28.0, "¿PARA QUÉ DORMIMOS?")],
    "b06": [(27.0, "¿Y SI NO DURMIERAS NUNCA?")],
    "b07": [(26.0, "POR FIN… A DORMIR")],
    "b08": [(27.0, "¿SOBREVIVIRÍAS? AHORA LO VEMOS")],
}
ETIQ = {}   # el vídeo ya tiene su propio marcador

if __name__ == "__main__":
    largo3d.run(v9_escenas.BLOQUES, "v9m3", ORDEN, REHOOK, ETIQ, "salida/video09_sin_dormir_MOTOR3D_v2_USAR_ESTE.mp4", ARGS)
