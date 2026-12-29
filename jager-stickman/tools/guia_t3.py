"""Pista GUÍA (sin voz, coste 0) para la tanda 3 de Reels: saca los 10 guiones de guiones/REELS_T3_propuesta.md,
escribe guiones/shorts_nativos/<sid>.txt (solo lo que se dice) y unos tiempos por palabra sintéticos en
_tiempos.json (marcados "guia": true), calibrados con la voz real del canal (≈0,0457 s por carácter + 0,08 s de hueco;
«[pausa]» = 0,6 s de silencio cómico). También crea un MP3 de silencio de la misma duración en salida/voz_shorts/,
para que el montaje funcione. Cuando llegue la voz real, se sustituyen el MP3 y los tiempos (los de ElevenLabs).
Uso: python3 tools/guia_t3.py [--t4]"""
import json, os, re, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
IDS = {1: "t3_01_trex", 2: "t3_02_tabla", 3: "t3_03_radio", 4: "t3_04_llave", 5: "t3_05_tesoro",
       6: "t3_06_arbol", 7: "t3_07_vikingos", 8: "t3_08_rayosx", 9: "t3_09_barril", 10: "t3_10_gryla"}
import sys
if "--t4" in sys.argv:          # tanda de temas nuevos (guiones/REELS_T3_guiones_nuevos.md)
    IDS = {1: "t4_01_pinguino", 2: "t4_02_emus", 3: "t4_03_plastilina", 4: "t4_04_correo", 5: "t4_05_ratas",
           6: "t4_06_ketchup", 7: "t4_07_rayos", 8: "t4_08_guisantes", 9: "t4_09_burbujas", 10: "t4_10_cuervos"}
    md = open("guiones/REELS_T4_guiones_desvelar.md" if os.path.exists("guiones/REELS_T4_guiones_desvelar.md") else "guiones/REELS_T3_guiones_nuevos.md").read()
else:
    md = open("guiones/REELS_T3_propuesta.md").read()
secs = re.split(r"\n## (\d+) · ", md)
guiones = {}
for i in range(1, len(secs) - 1, 2):
    n = int(secs[i]); m = re.search(r"- \*\*Guion[^:]*:\*\* (.+)", secs[i + 1])
    guiones[IDS[n]] = m.group(1).strip()
T = json.load(open("guiones/shorts_nativos/_tiempos.json"))
os.makedirs("salida/voz_shorts", exist_ok=True)
for sid, g in guiones.items():
    g = g.replace("[bucle] ", "").replace("[bucle]", "")
    toks = g.split()
    words, starts, t, gap_next = [], [], 0.25, 0.0
    for w in toks:
        if w == "[pausa]":
            t += 0.6; continue
        words.append(w); starts.append(round(t, 3))
        t += 0.0457 * len(w) + 0.08 + (0.22 if w[-1] in ".?!…" else 0.1 if w[-1] in ",:;" else 0)
    end = round(t + 0.1, 3)
    open(f"guiones/shorts_nativos/{sid}.txt", "w").write(" ".join(words) + "\n")
    T[sid] = {"starts": starts, "end": end, "guia": True}
    mp3 = f"salida/voz_shorts/{sid}.mp3"
    if not os.path.exists(mp3) or os.path.exists(mp3 + ".guia"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", str(end), "-q:a", "9", mp3], check=True)
        open(mp3 + ".guia", "w").write("silencio de guía; se borra al poner la voz real\n")
    print(sid, len(words), "palabras", end, "s")
json.dump(T, open("guiones/shorts_nativos/_tiempos.json", "w"), ensure_ascii=False, indent=1)
