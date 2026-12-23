"""Vídeo 11 «Titanic» con el MOTOR 3D (Muse, 23-12: estándar para los largos nuevos; sale el mar 05-01 (fecha de su carpeta)).
Uso: python3 tools/v11_motor3d.py <bloque|todo|b01,b02|final> [--frames a b]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
ARGS = sys.argv[1:]
sys.argv = sys.argv[:1]
import largo3d  # noqa: E402
from jager import motor3d as M3  # noqa: E402

M3.NOVEDAD = "niebla"   # Novedad 3D de esta pieza (D-ESTUDIO-047)
import v11_escenas  # noqa: E402

ORDEN = ["gancho", "b01", "b02", "b03", "b04", "b05", "b06", "b07", "b08", "b99"]
# Re-ganchos sin voz, uno cada ~60 s, todos sacados de la locución (se pagan en el bloque siguiente).
REHOOK = {
    "b01": [(26.0, "ARRIBA: UNA PISCINA PARA RICOS")],
    "b02": [(28.0, "SEIS AVISOS DE HIELO… IGNORADOS")],
    "b03": [(28.0, "LOS VIGÍAS NO TENÍAN PRISMÁTICOS")],
    "b04": [(28.0, "«¡ICEBERG JUSTO DELANTE!»")],
    "b05": [(32.0, "BOTES PARA LA MITAD")],
    "b06": [(26.0, "UN PANADERO, UN WHISKY… Y SOBREVIVE")],
    "b07": [(26.0, "EL BARCO QUE PODÍA SALVARLOS… DORMÍA")],
    "b08": [(30.0, "¿SOBREVIVIRÍAS? AHORA LO VEMOS")],
}
ETIQ = {}   # el vídeo ya tiene su propio marcador (reloj y barra de vida)

if __name__ == "__main__":
    largo3d.run(v11_escenas.BLOQUES, "v11m3", ORDEN, REHOOK, ETIQ, "salida/video11_titanic_MOTOR3D_v2_USAR_ESTE.mp4", ARGS)
