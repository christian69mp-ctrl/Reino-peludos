"""Subtítulos .srt del piloto M (decisión de Christian 28-12-2026: sin subtítulos grabados; el .srt se sube a YouTube).
Toma las palabras con sus tiempos de la voz final (salida/largo_M/meta.json, ya con los huecos de los remates) y los
desplaza a tiempo del montaje (gancho recortado + logo + stinger de 0,7 s antes de cada «N.º X»), igual que tools/mezcla_largo_m.py.
Reglas: castellano, líneas de 42 caracteres como máximo, 2 líneas por bloque como máximo, corte en puntuación,
de 1 a 6 s en pantalla y sin solaparse.
Uso (desde jager-stickman/): python3 tools/srt_largo_m.py → guiones/PILOTO_M_tratamientos_asquerosos.es.srt
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DIR_M", "salida/largo_M_ss")
import mezcla_largo_m as M

MAXL, MAXD, MIND = 42, 6.0, 1.0
DEBILES = set('a al de del el la las lo los un una unos unas y o en con por para sin que se su sus mi tu te le les me nos ni muy más'.split())


def palabras_globales():
    t, out = 0.0, []
    for nn in sorted(M.META):
        if nn in M.CON_STG: t += M.STG_D
        for w, a, b in M.META[nn]["palabras"]:
            if a < M.dur_bloque(nn): out.append((w, t + a, t + b))
        t += M.dur_bloque(nn)
        if nn == "00": t += M.LOGO_D
    return cifras(out)


# cifras leídas en letra → en cifra (se leen mejor y no se parten entre bloques)
CIFRAS = [("dos coma cuatro", "2,4"), ("cuarenta por ciento", "40 %"), ("cuarenta y dos millones", "42 millones"), ("mil cuatrocientas", "1400")]


def cifras(W):
    out, i = [], 0
    while i < len(W):
        for frase, nueva in CIFRAS:
            n = len(frase.split())
            if " ".join(x[0].lower() for x in W[i:i + n]) == frase:
                out.append((nueva, W[i][1], W[i + n - 1][2])); i += n; break
        else:
            out.append(W[i]); i += 1
    return out


def lineas(ws):
    """Reparte palabras en ≤2 líneas de ≤42 caracteres, lo más equilibradas posible."""
    txt = " ".join(ws)
    if len(txt) <= MAXL: return [txt]
    mejor = None
    for i in range(1, len(ws)):
        a, b = " ".join(ws[:i]), " ".join(ws[i:])
        if len(a) <= MAXL and len(b) <= MAXL:
            c = abs(len(a) - len(b)) + (40 if ws[i - 1].lower() in DEBILES else 0) - (18 if ws[i - 1].endswith((",", ".", ":", ";", "?", "!", "…", "»")) else 0)
            if mejor is None or c < mejor[0]: mejor = (c, [a, b])
    return mejor[1] if mejor else None


FIN = (".", "?", "!", "…", ":", ".»", "?»", "!»")
CORTE_SUAVE = (",", ";", "»")


def bloques(W):
    out, cur = [], []
    def cierra():
        if cur: out.append(list(cur)); cur.clear()
    def sig_frase(i):   # palabras desde i hasta el final de la siguiente frase
        j = i
        while j < len(W) and not W[j][0].endswith(FIN): j += 1
        return [x[0] for x in W[i:j + 1]]
    for i, (w, a, b) in enumerate(W):
        if cur:
            prueba = [x[0] for x in cur] + [w]
            if lineas(prueba) is None or b - cur[0][1] > MAXD or a - cur[-1][2] > 0.6:
                # retroceder a la última coma si deja un trozo razonable
                k = max((j for j, x in enumerate(cur[:-1]) if x[0].endswith(CORTE_SUAVE)), default=-1)
                if k >= 1 and len(" ".join(x[0] for x in cur[:k + 1])) >= 16:
                    resto = cur[k + 1:]; del cur[k + 1:]; cierra(); cur.extend(resto)
                    if lineas([x[0] for x in cur] + [w]) is None or b - cur[0][1] > MAXD: cierra()
                else:
                    k = len(cur) - 1
                    while k > 1 and cur[k][0].lower() in DEBILES: k -= 1
                    resto = cur[k + 1:]; del cur[k + 1:]; cierra(); cur.extend(resto)
        cur.append((w, a, b))
        if w.endswith(FIN):
            corto = len(" ".join(x[0] for x in cur)) <= 14
            junta = i + 1 < len(W) and lineas([x[0] for x in cur] + sig_frase(i + 1)) is not None and W[i + 1][1] - b < 0.6
            if not (corto and junta): cierra()
    cierra()
    return out


def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    B = bloques(palabras_globales()); res = []
    for i, bl in enumerate(B):
        a = bl[0][1]; b = max(bl[-1][2] + 0.25, a + MIND)
        if i + 1 < len(B): b = min(b, B[i + 1][0][1] - 0.04)
        res.append((a, b, lineas([x[0] for x in bl])))
    out = "guiones/PILOTO_M_tratamientos_asquerosos.es.srt"
    with open(out, "w", encoding="utf-8") as f:
        for i, (a, b, ls) in enumerate(res, 1): f.write(f"{i}\n{ts(a)} --> {ts(b)}\n" + "\n".join(ls) + "\n\n")
    print(out, len(res), "bloques · máx. línea", max(len(l) for _, _, ls in res for l in ls), "· máx. líneas", max(len(ls) for _, _, ls in res))


if __name__ == "__main__":
    main()
