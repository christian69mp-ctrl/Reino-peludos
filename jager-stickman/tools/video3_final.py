"""Une los bloques del vídeo 3 en el vídeo final."""
import os
import subprocess

ORDEN = ["v3_gancho", "v3_b10", "v3_b09", "v3_b08", "v3_b07", "v3_b06", "v3_b05", "v3_b04", "v3_b03",
         "v3_b02", "v3_b01", "v3_b99"]
OUT = "salida/video03_regalos_peligrosos.mp4"
lista = "salida/_lista3.txt"
with open(lista, "w") as f:
    for n in ORDEN:
        f.write(f"file '{os.path.abspath('salida/' + n + '.mp4')}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11",
                "-movflags", "+faststart", OUT], check=True)
os.remove(lista)
print("ok", OUT)
