"""Tiempos por palabra de la voz real: usa los tiempos que devuelve ElevenLabs con la propia toma (gratis, vienen con la
generación; salida/voz_shorts/real_t4/_palabras_elevenlabs.json). Empareja en orden las palabras del guion
(guiones/shorts_nativos/<sid>.txt) con las habladas; un número escrito («1932») se come las palabras habladas
(«mil novecientos treinta y dos») hasta la siguiente que coincide. Copia el MP3 a salida/voz_shorts/<sid>.mp3, borra la
marca .guia y escribe starts/end en _tiempos.json.
Uso: python3 tools/alinear_voz.py t4_01_pinguino [t4_02_emus ...]"""
import json, os, re, shutil, subprocess, sys, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
norm = lambda w: re.sub(r"[^a-z0-9ñ]", "", unicodedata.normalize("NFKD", w.lower()).replace("\u0303", "~").replace("n~", "ñ").encode("ascii", "ignore").decode() if False else "".join(c for c in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(c) != "Mn"))


def alinea(sid):
    src = f"salida/voz_shorts/real_t4/{sid}.mp3"
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                               capture_output=True, text=True).stdout)
    habl = json.load(open("salida/voz_shorts/real_t4/_palabras_elevenlabs.json"))[sid]
    habl = [h for h in habl if h.get("type") == "word"]
    words = open(f"guiones/shorts_nativos/{sid}.txt").read().split()
    starts, j, fallos = [], 0, []
    for i, w in enumerate(words):
        nw = norm(w)
        if j < len(habl) and norm(habl[j]["text"]) == nw:
            starts.append(habl[j]["start"]); j += 1; continue
        # sin coincidencia directa (número, «Noruega…» vs «noruega»...): busca la siguiente palabra del guion
        sig = norm(words[i + 1]) if i + 1 < len(words) else None
        starts.append(habl[min(j, len(habl) - 1)]["start"]); fallos.append(w)
        j += 1
        while sig and j < len(habl) and norm(habl[j]["text"]) != sig:
            j += 1
    assert len(starts) == len(words)
    T = json.load(open("guiones/shorts_nativos/_tiempos.json"))
    T[sid] = {"starts": [round(s, 3) for s in starts], "end": round(dur, 3), "voz": "elevenlabs eleven_v4 Manu Arias (tiempos de la toma)"}
    json.dump(T, open("guiones/shorts_nativos/_tiempos.json", "w"), ensure_ascii=False, indent=1)
    shutil.copy(src, f"salida/voz_shorts/{sid}.mp3")
    if os.path.exists(f"salida/voz_shorts/{sid}.mp3.guia"):
        os.remove(f"salida/voz_shorts/{sid}.mp3.guia")
    print(sid, f"{dur:.1f} s", len(words), "palabras; sin coincidencia directa:", fallos)


if __name__ == "__main__":
    for sid in sys.argv[1:]:
        alinea(sid)
