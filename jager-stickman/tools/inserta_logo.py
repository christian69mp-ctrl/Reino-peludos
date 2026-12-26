"""Inserta el logo animado del canal (salida/r3d/logo_sting.mp4 + .wav, 1,4 s, motor3d_real/logo.js) en un vídeo largo
justo en una pausa de la voz después del gancho (D-ESTUDIO-049). Todo lo que va detrás se retrasa 1,4 s.
Uso (desde la raíz del repo): python3 tools/inserta_logo.py <entrada.mp4> <salida.mp4> <segundo>
"""
import subprocess, sys
sys.path.insert(0, "tools")
ent, out, T = sys.argv[1], sys.argv[2], float(sys.argv[3])
sys.argv = sys.argv[:1]
import largo3d  # noqa: E402

V, A = "salida/r3d/logo_sting.mp4", "salida/r3d/logo_sting.wav"
fc = (f"[0:v]trim=0:{T},setpts=PTS-STARTPTS[va];[0:v]trim=start={T},setpts=PTS-STARTPTS[vb];"
      f"[1:v]{largo3d.ACABADO},format=yuv420p,setsar=1,fps=30[vs];"
      f"[0:a]atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=out:st={T - 0.05}:d=0.05[aa];"
      f"[0:a]atrim=start={T},asetpts=PTS-STARTPTS,afade=t=in:d=0.06[ab];"
      f"[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=-1.5dB[as];"
      f"[va][aa][vs][as][vb][ab]concat=n=3:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", ent, "-i", V, "-i", A, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
largo3d.ajusta(out)
print("MIDE", largo3d.mide(out))
print(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out])))
r = subprocess.run(["ffmpeg", "-nostats", "-i", out, "-vf", "fps=5,freezedetect=n=0.002:d=4", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
print(r.count("freeze_start"))
