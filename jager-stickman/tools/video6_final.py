"""Une los bloques del vídeo 6 en el vídeo final."""
import os
import subprocess

ORDEN = ["v6_gancho", "v6_b01", "v6_b02", "v6_b03", "v6_b04", "v6_b05", "v6_b06", "v6_b07", "v6_b08", "v6_b99"]
OUT = "salida/video06_vikingos.mp4"
lista = "salida/_lista6.txt"
with open(lista, "w") as f:
    for n in ORDEN:
        f.write(f"file '{os.path.abspath('salida/' + n + '.mp4')}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", "loudnorm=I=-14:TP=-1.0:LRA=11",
                "-movflags", "+faststart", OUT], check=True)
os.remove(lista)
print("ok", OUT)
