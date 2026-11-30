"""Une los bloques del vídeo 4 en el vídeo final."""
import os
import subprocess

ORDEN = ["v4_gancho", "v4_b01", "v4_b02", "v4_b03", "v4_b04", "v4_b05", "v4_b06", "v4_b07", "v4_b08", "v4_b99"]
OUT = "salida/video04_edad_media.mp4"
lista = "salida/_lista4.txt"
with open(lista, "w") as f:
    for n in ORDEN:
        f.write(f"file '{os.path.abspath('salida/' + n + '.mp4')}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11",
                "-movflags", "+faststart", OUT], check=True)
os.remove(lista)
print("ok", OUT)
