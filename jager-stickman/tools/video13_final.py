"""Une los bloques del vídeo 13 en el vídeo final."""
import os
import subprocess

ORDEN = ["v13_gancho", "v13_b01", "v13_b02", "v13_b03", "v13_b04", "v13_b05", "v13_b06", "v13_b07", "v13_b08", "v13_b99"]
OUT = "salida/video13_egipto.mp4"
lista = "salida/_lista13.txt"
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
