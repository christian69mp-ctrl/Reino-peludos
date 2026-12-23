"""Vídeo 12 «Modas peligrosas» con el MOTOR 3D (Christian, 23-12: «todo en el motor 3D»; sale el vie 08-01, fecha de su carpeta).
Uso: python3 tools/v12_motor3d.py <bloque|todo|b01,b02|final> [--frames a b]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
ARGS = sys.argv[1:]
sys.argv = sys.argv[:1]
import largo3d  # noqa: E402
from jager import motor3d as M3  # noqa: E402

M3.NOVEDAD = "luz"   # Novedad 3D de esta pieza (D-ESTUDIO-047)
import v12_escenas  # noqa: E402

ORDEN = ['gancho', 'n10', 'n09', 'n08', 'n07', 'n06', 'n05', 'n04', 'n03', 'n02', 'n01', 'b99']
# Re-ganchos sin voz que anuncian el bloque siguiente (sacados de los capítulos).
REHOOK = {
    "n10": [(25.0, "Nº 9: PEINADOS GIGANTES")],
    "n09": [(25.0, "Nº 8: EL CORSÉ")],
    "n08": [(22.0, "Nº 7: VENENO EN LOS OJOS")],
    "n07": [(26.0, "Nº 6: MAQUILLAJE DE PLOMO")],
    "n06": [(25.0, "Nº 5: LA CRINOLINA")],
    "n05": [(25.0, "Nº 4: SOMBREROS DE MERCURIO")],
    "n04": [(25.0, "Nº 3: RAYOS X EN LA ZAPATERÍA")],
    "n03": [(26.0, "Nº 2: VERDE DE ARSÉNICO")],
    "n02": [(25.0, "Y EL Nº 1… BRILLABA")],
}
ETIQ = {}   # el vídeo ya tiene su propio marcador

if __name__ == "__main__":
    largo3d.run(v12_escenas.BLOQUES, "v12m3", ORDEN, REHOOK, ETIQ, "salida/video12_modas_peligrosas_MOTOR3D_v2_USAR_ESTE.mp4", ARGS)
