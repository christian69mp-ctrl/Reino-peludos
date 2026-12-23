"""Une los bloques del vídeo 2 _v2_MOTOR2 (tools/v2_motor2.py) en el vídeo final."""
import os
import subprocess

ORDEN = ["v2m2_gancho", "v2m2_b10", "v2m2_b09", "v2m2_b08", "v2m2_b07", "v2m2_b06", "v2m2_b05", "v2m2_b04", "v2m2_b03",
         "v2m2_b02", "v2m2_b01", "v2m2_b99"]
OUT = "salida/video02_tradiciones_terrorificas_v2_MOTOR2.mp4"
lista = "salida/_lista2m2.txt"
with open(lista, "w") as f:
    for n in ORDEN:
        f.write(f"file '{os.path.abspath('salida/' + n + '.mp4')}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.79:level=false",
                "-movflags", "+faststart", OUT], check=True)
os.remove(lista)
print("ok", OUT)
