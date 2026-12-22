"""Une los bloques del vídeo 16 en el vídeo final."""
import os
import subprocess

ORDEN = ["v16_gancho", "v16_b01", "v16_b02", "v16_b03", "v16_b04", "v16_b05", "v16_b06", "v16_b07", "v16_b08", "v16_b99", "v16_fin"]
OUT = "salida/video16_cosas_raras_cuerpo.mp4"
lista = "salida/_lista16.txt"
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
