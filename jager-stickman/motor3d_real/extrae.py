"""Saca de un vídeo existente (tools/v<N>_escenas.py) la línea de tiempo: bloques, duración de cada bloque (de su MP4 MOTOR3D),
escenas (t0, t1, transición) y los textos que aparecen en pantalla con su segundo, para reconstruirlo en 3D con la MISMA voz y audio.
Uso: python3 motor3d_real/extrae.py 8 v8m3 > motor3d_real/guiones/v8_linea.json
"""
import importlib, inspect, json, os, re, subprocess, sys
sys.path.insert(0, "tools"); sys.path.insert(0, ".")
n, pref = sys.argv[1], sys.argv[2]
sys.argv = sys.argv[:1]
mod = importlib.import_module(f"v{n}_escenas")
cfg = open(f"tools/v{n}_motor3d.py").read()
orden = eval(re.search(r"ORDEN = (\[.*?\])", cfg).group(1))
TXT = re.compile(r'(pop_text|stamp|text_center|big_text|label)\(ctx, ([fr]?"[^"]+"|[fr]?\'[^\']+\')[^\n]*?(?:win\(lt, ([\d.]+)|lt > ([\d.]+)|lt >= ([\d.]+))?')
def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
rh = re.search(r"REHOOK = (\{.*?\n\})", cfg, re.S)
out = {"video": n, "bloques": [], "rehook": eval(rh.group(1)) if rh else {}}
for b in orden:
    voz, _, escenas = mod.BLOQUES[b]
    bl = {"id": b, "voz": voz, "dur": dur(f"salida/{pref}_{b}.mp4"), "dur_voz": dur(voz), "escenas": []}
    for e in escenas:
        src = inspect.getsource(type(e))
        textos = []
        for line in src.splitlines():
            for m in re.finditer(r'\(([\d.]+), "([^"]+)"', line):          # tuplas (t, "TEXTO")
                textos.append([float(m.group(1)), m.group(2), "lista"])
            m = re.search(r'(pop_text|stamp|text_center|big_text|label)\(ctx, "([^"]+)"', line)
            if m:
                w = re.search(r"win\(lt, ([\d.]+)|lt > ([\d.]+)|lt >= ([\d.]+)|lt - ([\d.]+)", line)
                t = next((float(g) for g in w.groups() if g), None) if w else None
                textos.append([t, m.group(2), m.group(1)])
        hm = re.search(r'hud\(ctx, [^,]+, (.*?)\)\s*$', src, re.M)
        hud = None
        if hm:
            import ast
            hud = []
            for arg in ast.parse(f"f({hm.group(1)})").body[0].value.args:
                try: hud.append(ast.literal_eval(arg))
                except Exception: hud.append(None)
        bl["escenas"].append({"hud": hud, "clase": type(e).__name__, "t0": e.t0, "t1": e.t1, "trans": getattr(e, "trans", ""),
                              "doc": (type(e).__doc__ or "").strip()[:200], "textos": textos})
    out["bloques"].append(bl)
print(json.dumps(out, ensure_ascii=False, indent=1))
