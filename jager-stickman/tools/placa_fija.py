"""Fotograma congelado de una placa real (nítido y/o desenfocado) como capa de fondo del motor «cine».
Uso: python3 tools/placa_fija.py placas/emu_px224944.mp4 2.0 fondos3d/t4_02_emus/fijo [--borroso fondos3d/t4_02_emus/borroso]"""
import os, subprocess, sys
from PIL import Image, ImageEnhance, ImageFilter
src, t, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
os.makedirs(out, exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", f"{out}/fondo.png"], check=True)
if "--borroso" in sys.argv:
    b = sys.argv[sys.argv.index("--borroso") + 1]; os.makedirs(b, exist_ok=True)
    im = Image.open(f"{out}/fondo.png").convert("RGB").filter(ImageFilter.GaussianBlur(38))
    ImageEnhance.Brightness(im).enhance(0.55).save(f"{b}/fondo.png")
print("ok", out)
