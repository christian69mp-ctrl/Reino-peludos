"""Une el gancho y los 11 bloques en el vídeo final (1080p, 30 fps)."""
import os
import subprocess

ORDEN = ["gancho_v3", "bloque10", "bloque09", "bloque08", "bloque07", "bloque06", "bloque05",
         "bloque04", "bloque03", "bloque02", "bloque01", "bloque99"]
OUT = "salida/video01_historia_oscura_navidad.mp4"

lista = "salida/_lista.txt"
with open(lista, "w") as f:
    for n in ORDEN:
        f.write(f"file '{os.path.abspath('salida/' + n + '.mp4')}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                "-af", "loudnorm=I=-14:TP=-1.0:LRA=11", "-movflags", "+faststart", OUT], check=True)
os.remove(lista)
print("ok", OUT)
