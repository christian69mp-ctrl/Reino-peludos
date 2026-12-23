"""Vídeo 10 «Trabajos asquerosos» con el MOTOR 3D (Christian, 23-12: «todo en el motor 3D»; sale el sáb 02-01, fecha de su carpeta).
Uso: python3 tools/v10_motor3d.py <bloque|todo|b01,b02|final> [--frames a b]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
ARGS = sys.argv[1:]
sys.argv = sys.argv[:1]
import largo3d  # noqa: E402
from jager import motor3d as M3  # noqa: E402

M3.NOVEDAD = "mano"   # Novedad 3D de esta pieza (D-ESTUDIO-047)
import v10_escenas  # noqa: E402

ORDEN = ['gancho', 'n10', 'n09', 'n08', 'n07', 'n06', 'n05', 'n04', 'n03', 'n02', 'n01', 'b99']
# Re-ganchos sin voz que anuncian el bloque siguiente (sacados de los capítulos).
REHOOK = {
    "n10": [(24.0, "Nº 9: RECOGER CACA DE PERRO")],
    "n09": [(25.0, "Nº 8: CAZADOR DE RATAS")],
    "n08": [(25.0, "Nº 7: LAVAR ROPA… CON PIS")],
    "n07": [(24.0, "Nº 6: EL MOZO DEL RETRETE DEL REY")],
    "n06": [(25.0, "Nº 5: BUSCAR EN LAS CLOACAS")],
    "n05": [(25.0, "Nº 4: EL MÉDICO QUE PROBABA ORINA")],
    "n04": [(25.0, "Nº 3: LADRÓN DE CADÁVERES")],
    "n03": [(26.0, "Nº 2: EMBALSAMADOR EGIPCIO")],
    "n02": [(25.0, "Y EL Nº 1… ES PEOR")],
}
ETIQ = {}   # el vídeo ya tiene su propio marcador

if __name__ == "__main__":
    largo3d.run(v10_escenas.BLOQUES, "v10m3", ORDEN, REHOOK, ETIQ, "salida/video10_trabajos_asquerosos_MOTOR3D_v2_USAR_ESTE.mp4", ARGS)
