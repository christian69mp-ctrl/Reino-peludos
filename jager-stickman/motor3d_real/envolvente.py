"""Apertura de boca por fotograma (30 fps) a partir de la voz de cada bloque. Uso: python3 envolvente.py 8"""
import json, subprocess, sys
import numpy as np
n = sys.argv[1]
d = json.load(open(f"guiones/v{n}_linea.json")); out = {}
for b in d["bloques"]:
    a = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", "../" + b["voz"], "-ac", "1", "-ar", "24000", "-f", "s16le", "-"]), np.int16).astype(float)
    w = 800; r = np.array([np.sqrt((a[i:i + w] ** 2).mean()) for i in range(0, len(a) - w, w)])
    r = np.clip(r / (np.percentile(r, 95) + 1e-6), 0, 1)
    r = np.convolve(r, [0.25, 0.5, 0.25], "same")
    out[b["id"]] = [round(float(x), 2) for x in r]
json.dump(out, open(f"guiones/v{n}_env.json", "w"))
print({k: len(v) for k, v in out.items()})
