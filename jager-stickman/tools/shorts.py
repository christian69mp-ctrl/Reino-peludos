"""Shorts verticales (1080x1920) recortados de los vídeos largos: reutilizan imagen, voz y mezcla
(sin gastar créditos). Gancho arriba, vídeo ampliado en el centro, subtítulos grandes por frases
cortas y cierre «VÍDEO COMPLETO EN EL CANAL».

Uso: python3 tools/shorts.py [id ...]     (sin argumentos: todos)
"""
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
from jager import voz  # noqa: E402

SHORTS = {
    "s04a_vaca": dict(block="v4_b01", voice="salida/voz4/b01.mp3", text="guiones/bloques_v4/01.txt", t0=10.45, t1=39.6,
                      hook=["EN LA EDAD MEDIA", "DORMÍAS CON", "LA VACA"], hook_col="&H00FFFFFF&", hook_hi=2),
    "s04b_cerdo": dict(block="v4_b06", voice="salida/voz4/b06.mp3", text="guiones/bloques_v4/06.txt", t0=0.0, t1=40.25,
                       hook=["JUZGARON", "A UN CERDO", "(DE VERDAD)"], hook_hi=1),
    "s05a_esponja": dict(block="v5_b04", voice="salida/voz5/b04.mp3", text="guiones/bloques_v5/04.txt", t0=0.0, t1=36.35,
                         hook=["EN ROMA", "LA ESPONJA", "ERA DE TODOS"], hook_hi=2),
    "s05b_orina": dict(block="v5_b02", voice="salida/voz5/b02.mp3", text="guiones/bloques_v5/02.txt", t0=9.15, t1=41.05,
                       hook=["SE LAVABAN", "LOS DIENTES", "CON PIS"], hook_hi=2),
}
END = 2.2          # segundos finales con el cierre (se alarga la imagen congelada)
W, H = 1080, 1920
VID_Y, VID_H = 640, 608          # vídeo completo a lo ancho (sin recortar sus textos)


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def chunks(sentence, maxw=4):
    words = sentence.split()
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= maxw or re.search(r"[,.:;…?!]$", w):
            out.append(" ".join(cur)); cur = []
    if cur:
        out.append(" ".join(cur))
    return out


def captions(cfg):
    tr = voz.mouth_track(cfg["voice"])
    sents = voz.align(open(cfg["text"]).read(), tr)
    ev = []
    for a, b, s in sents:
        a, b = float(a), float(b)
        if b <= a:
            b = a + 0.25 * len(s.split())
        if b < cfg["t0"] - 0.05 or a > cfg["t1"] + 0.05:
            continue
        cs = chunks(s)
        tot = sum(len(c) for c in cs)
        t = a
        for c in cs:
            d = (b - a) * len(c) / tot
            ev.append((max(0.0, t - cfg["t0"]), max(0.0, t + d - cfg["t0"]), c))
            t += d
    return ev


def ass(cfg, ev, dur):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Inter Display,104,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,9,4,8,40,40,90,1
Style: Cap,Inter Display,92,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,9,4,8,50,50,1470,1
Style: End,Inter Display,82,&H0026DBFF,&H0026DBFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,9,4,5,40,40,0,1
Style: Tag,Inter Display,44,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,5,2,2,40,40,70,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    hook = []
    for i, h in enumerate(cfg["hook"]):
        col = "{\\c&H0026DBFF&}" if i == cfg["hook_hi"] else ""
        hook.append(col + h + ("{\\c&H00FFFFFF&}" if col else ""))
    pop = "{\\fscx70\\fscy70\\t(0,140,\\fscx100\\fscy100)}"
    lines.append(f"Dialogue: 0,{ts(0)},{ts(dur)},Hook,,0,0,0,,{pop}" + "\\N".join(hook))
    for k, (a, b, c) in enumerate(ev):
        b = min(b, dur - END)
        if b <= a:
            continue
        col = "{\\c&H0026DBFF&}" if k % 3 == 2 else ""
        lines.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\fscx85\\fscy85\\t(0,90,\\fscx100\\fscy100)}}{col}{c.upper()}")
    lines.append(f"Dialogue: 2,{ts(dur - END)},{ts(dur)},End,,0,0,0,,{{\\pos(540,1640)\\fscx60\\fscy60\\t(0,200,\\fscx100\\fscy100)}}VÍDEO COMPLETO\\NEN EL CANAL")
    lines.append(f"Dialogue: 1,{ts(0)},{ts(dur - END)},Tag,,0,0,0,,JAGER STICKMAN")
    return head + "\n".join(lines) + "\n"


def build(sid, cfg):
    os.makedirs("salida/shorts", exist_ok=True)
    clip = cfg["t1"] - cfg["t0"]
    dur = clip + END
    ev = captions(cfg)
    sub = f"salida/shorts/_{sid}.ass"
    open(sub, "w").write(ass(cfg, ev, dur))
    out = f"salida/shorts/{sid}.mp4"
    fc = (f"[0:v]trim=0:{clip},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={END},split[a][b];"
          f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:4,eq=brightness=-0.22[bg];"
          f"[b]scale={W}:{VID_H}:force_original_aspect_ratio=increase,crop={W}:{VID_H}[fg];"
          f"[bg][fg]overlay=0:{VID_Y}[v];[v]ass={sub}[vo];"
          f"[0:a]atrim=0:{clip},asetpts=PTS-STARTPTS,afade=t=out:st={clip - 0.35}:d=0.35,apad=pad_dur={END}[ao]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(cfg["t0"]), "-i", f"salida/{cfg['block']}.mp4",
                    "-filter_complex", fc, "-map", "[vo]", "-map", "[ao]", "-t", str(dur),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-af", "loudnorm=I=-14:TP=-1.0:LRA=11", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", out + ".tmp.mp4"], check=True)
    os.replace(out + ".tmp.mp4", out)
    os.remove(sub)
    print("ok", out, round(dur, 1), "s")


if __name__ == "__main__":
    ids = sys.argv[1:] or list(SHORTS)
    for sid in ids:
        build(sid, SHORTS[sid])
