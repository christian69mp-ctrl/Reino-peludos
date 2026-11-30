"""Une los bloques del vídeo 2 en el vídeo final."""
import os
import subprocess

ORDEN = ["v2_gancho", "v2_b10", "v2_b09", "v2_b08", "v2_b07", "v2_b06", "v2_b05", "v2_b04", "v2_b03",
         "v2_b02", "v2_b01", "v2_b99"]
OUT = "salida/video02_tradiciones_terrorificas.mp4"
lista = "salida/_lista2.txt"
with open(lista, "w") as f:
    for n in ORDEN:
        f.write(f"file '{os.path.abspath('salida/' + n + '.mp4')}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11",
                "-movflags", "+faststart", OUT], check=True)
os.remove(lista)
print("ok", OUT)
