"""Mete la portada DENTRO del vídeo (Instagram y Shorts solo dejan elegir un fotograma del propio vídeo):
los primeros 0,1 s (3 fotogramas) son la portada en el color de su columna del feed; luego arranca el reel.
Para elegirla al subir: «Portada» → fotograma del principio (el primero).
Uso: python3 tools/portada_en_video.py entrada.mp4 portada.jpg salida.mp4"""
import subprocess, sys
src, cov, out = sys.argv[1:4]
d = "0.1"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", d, "-framerate", "30", "-i", cov,
                "-f", "lavfi", "-t", d, "-i", "anullsrc=r=44100:cl=stereo", "-i", src,
                "-filter_complex",
                "[0:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[c];[2:v]fps=30,format=yuv420p,setsar=1[v];"
                "[2:a]aresample=44100,aformat=channel_layouts=stereo[a];[c][1:a][v][a]concat=n=2:v=1:a=1[ov][oa]",
                "-map", "[ov]", "-map", "[oa]", "-c:v", "libx264", "-b:v", "1500k", "-maxrate", "1800k", "-bufsize", "3000k",
                "-preset", "slow", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
print("ok", out)
