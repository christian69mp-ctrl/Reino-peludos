"""Une los bloques del vídeo 7 en el vídeo final."""
import os
import subprocess

ORDEN = ["v7_gancho", "v7_b01", "v7_b02", "v7_b03", "v7_b04", "v7_b05", "v7_b06", "v7_b07", "v7_b08", "v7_b99"]
OUT = "salida/video07_piratas.mp4"
lista = "salida/_lista7.txt"
with open(lista, "w") as f:
    for n in ORDEN:
        f.write(f"file '{os.path.abspath('salida/' + n + '.mp4')}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11",
                "-movflags", "+faststart", OUT], check=True)
os.remove(lista)
print("ok", OUT)
