"""Une los bloques del vídeo 8 en el vídeo final."""
import os
import subprocess

ORDEN = ["v8_gancho", "v8_b01", "v8_b02", "v8_b03", "v8_b04", "v8_b05", "v8_b06", "v8_b07", "v8_b08", "v8_b99"]
OUT = "salida/video08_prehistoria.mp4"
lista = "salida/_lista8.txt"
with open(lista, "w") as f:
    for n in ORDEN:
        f.write(f"file '{os.path.abspath('salida/' + n + '.mp4')}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11",
                "-movflags", "+faststart", OUT], check=True)
os.remove(lista)
print("ok", OUT)
