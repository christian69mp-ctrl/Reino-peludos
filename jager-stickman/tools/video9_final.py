"""Une los bloques del vídeo 9 en el vídeo final."""
import os
import subprocess

ORDEN = ["v9_gancho", "v9_b01", "v9_b02", "v9_b03", "v9_b04", "v9_b05", "v9_b06", "v9_b07", "v9_b08", "v9_b99"]
OUT = "salida/video09_sin_dormir_7_dias.mp4"
lista = "salida/_lista9.txt"
with open(lista, "w") as f:
    for n in ORDEN:
        f.write(f"file '{os.path.abspath('salida/' + n + '.mp4')}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11",
                "-movflags", "+faststart", OUT], check=True)
os.remove(lista)
print("ok", OUT)
