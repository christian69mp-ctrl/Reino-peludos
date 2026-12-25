"""Monta un vídeo del MOTOR 3D REAL: cada bloque (salida/r3d/v<N>_<b>.mp4, sin audio) + el audio de su bloque MOTOR3D (salida/v<N>m3_<b>.mp4),
une, normaliza (−14 LUFS, pico ≤ −1,5 dBTP), LUT + grano (tools/largo3d.final) y, si se pide, corta el principio (gancho).
Uso (desde la raíz del repo): python3 motor3d_real/monta.py <N> <salida.mp4> [corte_inicio_s]
"""
import json, os, subprocess, sys
sys.path.insert(0, "tools")
n, out = sys.argv[1], sys.argv[2]
corte = float(sys.argv[3]) if len(sys.argv) > 3 else 0
sys.argv = sys.argv[:1]
import largo3d  # noqa: E402
lin = json.load(open(f"motor3d_real/guiones/v{n}_linea.json"))
orden = [b["id"] for b in lin["bloques"]]
for b in orden:
    v, a = f"salida/r3d/v{n}_{b}.mp4", f"salida/v{n}m3_{b}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-i", a, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "pcm_s16le",
                    "-shortest", f"salida/r3d/v{n}r3d_{b}.mkv"], check=True)
    os.replace(f"salida/r3d/v{n}r3d_{b}.mkv", f"salida/v{n}r3d_{b}.mov")
# largo3d.final espera salida/<prefijo>_<bloque>.mp4: enlaces con esa extensión
for b in orden:
    os.replace(f"salida/v{n}r3d_{b}.mov", f"salida/v{n}r3d_{b}.mp4")
completo = out if not corte else out[:-4] + "_COMPLETO.mp4"
largo3d.final(f"v{n}r3d", orden, completo)
if corte:
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(corte), "-i", completo, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-r", "30", "-af", "afade=t=in:d=0.12", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
    largo3d.ajusta(out); os.remove(completo)
for b in orden:
    os.remove(f"salida/v{n}r3d_{b}.mp4")
print("MIDE", largo3d.mide(out))
print(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out])))
r = subprocess.run(["ffmpeg", "-nostats", "-i", out, "-vf", "fps=5,freezedetect=n=0.002:d=4", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
print(r.count("freeze_start"))
