"""Inserta el logo animado del canal (salida/r3d/logo_sting.mp4 + .wav, 1,4 s, motor3d_real/logo.js) en un vídeo largo
justo en una pausa de la voz después del gancho (D-ESTUDIO-049). Todo lo que va detrás se retrasa 1,4 s.
Uso (desde la raíz del repo): python3 tools/inserta_logo.py <entrada.mp4> <salida.mp4> <segundo>
"""
import os, subprocess, sys
sys.path.insert(0, "tools")
ent, out, T = sys.argv[1], sys.argv[2], float(sys.argv[3])
sys.argv = sys.argv[:1]
import largo3d  # noqa: E402

V, A = "salida/r3d/logo_sting.mp4", "salida/r3d/logo_sting.wav"
# Tres piezas codificadas por separado (sin cargar en memoria todo lo anterior al corte) y unidas sin recodificar el vídeo.
VC = ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2"]
base = out[:-4]
pa, ps, pb, lista = base + "_A.mkv", base + "_S.mkv", base + "_B.mkv", base + "_lista.txt"
ff = ["ffmpeg", "-y", "-loglevel", "error"]
subprocess.run(ff + ["-i", ent, "-t", str(T), "-af", f"afade=t=out:st={T - 0.05}:d=0.05"] + VC + [pa], check=True)
subprocess.run(ff + ["-i", V, "-i", A, "-map", "0:v", "-map", "1:a", "-vf", f"{largo3d.ACABADO},format=yuv420p,setsar=1",
                     "-af", "volume=-1.5dB", "-t", "1.4"] + VC + [ps], check=True)
subprocess.run(ff + ["-ss", str(T), "-i", ent, "-af", "afade=t=in:d=0.06"] + VC + [pb], check=True)
open(lista, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in (pa, ps, pb)))
subprocess.run(ff + ["-f", "concat", "-safe", "0", "-i", lista, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                     "-movflags", "+faststart", out], check=True)
for x in (pa, ps, pb, lista):
    os.remove(x)
largo3d.ajusta(out)
print("MIDE", largo3d.mide(out))
print(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out])))
r = subprocess.run(["ffmpeg", "-nostats", "-i", out, "-vf", "fps=5,freezedetect=n=0.002:d=4", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
print(r.count("freeze_start"))
