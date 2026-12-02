"""Une los bloques del vídeo 14 en el vídeo final."""
import os
import subprocess

ORDEN = ["v14_gancho"] + [f"v14_n{n:02d}" for n in range(10, 0, -1)] + ["v14_b99"]
OUT = "salida/video14_inventos_absurdos.mp4"
lista = "salida/_lista14.txt"
with open(lista, "w") as f:
    for n in ORDEN:
        f.write(f"file '{os.path.abspath('salida/' + n + '.mp4')}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11",
                "-movflags", "+faststart", OUT], check=True)
if os.path.exists(lista):
    os.remove(lista)
print("ok", OUT)
