"""Une los bloques del vídeo 15 en el vídeo final."""
import os
import subprocess

ORDEN = ["v15_gancho", "v15_b01", "v15_b02", "v15_b03", "v15_b04", "v15_b05", "v15_b06", "v15_b07", "v15_b08", "v15_b99"]
OUT = "salida/video15_lejano_oeste.mp4"
lista = "salida/_lista15.txt"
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
