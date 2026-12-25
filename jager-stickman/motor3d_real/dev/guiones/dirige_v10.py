# Dirección 3D del vídeo 10 «Los 10 trabajos más asquerosos de la historia». Posiciones relativas al centro de cada decorado.
import json
L = {"plato": (0, 0), "charca": (100, 0), "victoriana": (-100, 0), "fullonica": (0, 100), "tudor": (0, -100), "cloaca": (100, 100),
     "consulta": (-100, 100), "cementerio": (100, -100), "egipto": (-100, -100), "pozos": (200, 0)}
LEVEL = {None: 0.0, 10: 0.1, 9: 0.2, 8: 0.3, 7: 0.42, 6: 0.5, 5: 0.6, 4: 0.72, 3: 0.82, 2: 0.92, 1: 1.0}
PREV = {10: None, 9: 10, 8: 9, 7: 8, 6: 7, 5: 6, 4: 5, 3: 4, 2: 3, 1: 2}
def a(lugar, e=None, m=None, x=0, z=0, t=0, **k):
    d = {"x": x, "z": z, "t": t, "lugar": lugar, **k}
    if e: d["e"] = e
    if m: d["m"] = m
    return d
def esc(lugar, jx=-0.6, jz=0.6, ry=0.0, atrezo=(), **k):
    cx, cz = L[lugar]
    return dict(lugar=lugar, jager=[cx + jx, cz + jz, ry], atrezo=list(atrezo), **k)
def intro(lugar, n, titulo, **k):
    return esc(lugar, -1.0, 0.8, 0.3, [a(lugar, m="texto", txt=f"Nº {n}", x=1.4, z=-1.0, t=0.0, s=1.1, col="#9adb4a")],
               poses=[[0, "miedo"], [1.2, "asco"]], tomas=["medio"], **k)
P, C, V, F, T, K, M, X, E, Z = "plato", "charca", "victoriana", "fullonica", "tudor", "cloaca", "consulta", "cementerio", "egipto", "pozos"
D = {
 "G_Trabajo": esc(P, 0, 0.4, 0, [a(P, "💼", x=1.6, z=-0.4, t=0.5, tam=0.9, y=1.0, flota=1), a(P, "⏰", x=-1.8, z=-0.2, t=2.5, tam=0.8, y=1.3, flota=1)], pose0="enfado"),
 "G_Top": esc(P, 0, 0.4, 0, [a(P, m="texto", txt="TOP 10", x=1.4, z=-1.4, t=0.2, s=1.1, col="#9adb4a"), a(P, "🤢", x=-1.8, z=-0.6, t=3, tam=1.0, y=1.2, flota=1)], pose0="explica"),
 "G_Avance": esc(P, 0, 0.4, 0, [a(P, "🐛", x=1.6, z=-0.4, t=0.3, tam=0.8, y=1.0, flota=1), a(P, "🚽", x=-1.8, z=-0.4, t=4.5, tam=1.0, y=0.2), a(P, "👑", x=-1.8, z=-0.4, t=5, tam=0.6, y=1.5, flota=1), a(P, "💩", x=0.6, z=-2.0, t=8, tam=1.2, y=0.3, gira=0.8)], pose0="asco"),
 "G_Medidor": esc(P, 0, 0.4, 0, [a(P, m="texto", txt="0 %", x=1.4, z=-1.2, t=0.4, s=1.0, col="#9adb4a")], pose0="senala"),
 "G_Guantes": esc(P, 0, 0.4, 0, [a(P, "🧤", x=1.2, z=0.2, t=0.2, tam=0.8, y=1.3, flota=1)], pose0="brazosArriba"),
 "I10": intro(C, 10, "SANGUIJUELAS"),
 "S10a": esc(C, atrezo=[a(C, "🤕", x=1.4, z=-0.4, t=0.5, tam=0.8, y=1.4, flota=1), a(C, "🌡️", x=-2.2, z=-0.2, t=2.5, tam=0.8, y=1.3, flota=1), a(C, "🩸", x=1.0, z=-1.5, t=6, tam=0.8, y=1.2, flota=1)], pose0="explica"),
 "S10b": esc(C, 0.8, -1.4, 0.2, [a(C, "🐛", x=1.8, z=-1.2, t=3, tam=0.6, y=0.3), a(C, "🐛", x=0.2, z=-1.0, t=5, tam=0.5, y=0.6), a(C, "🐛", x=1.2, z=-0.8, t=7, tam=0.5, y=0.9)], pose0="miedo"),
 "S10c": esc(C, atrezo=[a(C, m="persona", x=1.6, z=-1.0, t=0, pelo=0x3a2010, camiseta=0x6a5a4a, expr="triste"), a(C, m="texto", txt="−100", x=-1.6, z=-1.6, t=9, s=0.8, col="#ff5a4a")], pose0="triste"),
 "I09": intro(V, 9, "CACA DE PERRO"),
 "S09a": esc(V, atrezo=[a(V, "✨", x=1.4, z=-0.4, t=5, tam=0.8, y=1.6, flota=1), a(V, "💩", x=1.2, z=-0.6, t=8.5, tam=0.8, y=0.2, gira=0.7)], pose0="explica"),
 "S09b": esc(V, atrezo=[a(V, "🪣", x=1.4, z=-0.4, t=0.5, tam=0.7, y=0.3), a(V, "🧤", x=1.6, z=-0.2, t=1.5, tam=0.6, y=1.3, flota=1), a(V, "📚", x=-2.0, z=-0.6, t=12, tam=0.8, y=1.2, flota=1)], pose0="asco"),
 "S09c": esc(V, atrezo=[a(V, "💰", x=1.4, z=-0.4, t=0.5, tam=0.8, y=1.3, flota=1), a(V, "🧐", x=-1.8, z=-0.4, t=5, tam=0.8, y=1.5, flota=1)], pose0="piensa"),
 "I08": intro(V, 8, "CAZADOR DE RATAS", noche=True),
 "S08a": esc(V, atrezo=[a(V, "🐀", x=1.4, z=-0.6, t=0.5, tam=0.6, y=0.1), a(V, "🐀", x=-1.6, z=-1.0, t=1.5, tam=0.5, y=0.1), a(V, "🐀", x=0.4, z=-2.2, t=2.5, tam=0.6, y=0.1), a(V, "🐕", x=-2.4, z=0.2, t=7, tam=0.9, y=0.1)], noche=True, pose0="miedo"),
 "S08b": esc(V, atrezo=[a(V, m="persona", x=1.4, z=-0.8, t=0, pelo=0x1a1a1a, camiseta=0x2a3a6a, alto=1.05, expr="feliz"), a(V, "🐀", x=1.0, z=-0.4, t=6, tam=0.5, y=1.0, flota=1), a(V, "👑", x=-1.6, z=-0.6, t=4, tam=0.6, y=1.6, flota=1)], noche=True, pose0="explica"),
 "S08c": esc(V, atrezo=[a(V, "🐕", x=1.4, z=-0.6, t=1, tam=0.9, y=0.1), a(V, "🐀", x=0.8, z=-1.2, t=1, tam=0.5, y=0.1), a(V, "💰", x=-1.8, z=-0.6, t=5, tam=0.7, y=1.4, flota=1)], noche=True, pose0="asco"),
 "I07": intro(F, 7, "LAVANDERO ROMANO"),
 "S07a": esc(F, atrezo=[a(F, m="texto", txt="NH₃", x=1.2, z=-1.4, t=0.5, s=0.8, col="#f0d040"), a(F, "🧼", x=-2.0, z=-0.4, t=3, tam=0.7, y=1.2), a(F, "🚫", x=-2.0, z=-0.35, t=3.6, tam=0.8, y=1.15)], pose0="explica"),
 "S07b": esc(F, 1.8, -1.6, 0, [a(F, "🍇", x=-1.6, z=-0.6, t=6, tam=0.7, y=1.3, flota=1)], posefija="normal", anda=None, pose0="asco"),
 "S07c": esc(F, atrezo=[a(F, "🏺", x=1.5, z=-0.4, t=0.5, tam=0.9, y=0.1), a(F, m="persona", x=-1.8, z=-1.2, t=4, pelo=0x6a6a6a, camiseta=0x8a1a2a, alto=1.05, expr="feliz"), a(F, "🪙", x=0.6, z=-1.6, t=8, tam=0.7, y=1.4, gira=1.2)], pose0="piensa"),
 "I06": intro(T, 6, "EL RETRETE DEL REY"),
 "S06a": esc(T, atrezo=[a(T, m="persona", x=1.2, z=-1.2, t=0, pelo=0xb05a20, camiseta=0xa01a2a, alto=1.1, expr="enfado")], pose0="explica"),
 "S06b": esc(T, atrezo=[a(T, "🧻", x=-1.8, z=-0.6, t=1, tam=0.7, y=1.2, flota=1), a(T, "🪣", x=-1.2, z=-1.6, t=3, tam=0.6, y=0.2)], pose0="asco"),
 "S06c": esc(T, atrezo=[a(T, "🤫", x=1.4, z=-0.4, t=0.2, tam=0.8, y=1.6, flota=1), a(T, "💰", x=-1.8, z=-0.6, t=8, tam=0.8, y=1.3, flota=1), a(T, "👑", x=-0.6, z=-2.0, t=14, tam=0.8, y=1.8, gira=0.8)], pose0="feliz"),
 "I05": intro(K, 5, "LAS CLOACAS"),
 "S05a": esc(K, -0.8, 1.0, atrezo=[a(K, "🪙", x=1.4, z=-1.0, t=3, tam=0.5, y=0.3, gira=1.0), a(K, "💍", x=1.2, z=-2.4, t=5, tam=0.5, y=0.3, gira=1.0)], pose0="explica"),
 "S05b": esc(K, -0.8, 1.0, atrezo=[a(K, "🏮", x=-1.6, z=0.2, t=0.5, tam=0.6, y=1.4, flota=1), a(K, "🐀", x=1.2, z=-1.6, t=8, tam=0.9, y=0.1)], pose0="miedo"),
 "S05c": esc(K, -0.8, 1.0, atrezo=[a(K, "💪", x=1.2, z=-0.4, t=3, tam=0.7, y=1.5, flota=1), a(K, "🤢", x=-1.4, z=-0.4, t=11, tam=0.8, y=1.6, flota=1)], pose0="feliz"),
 "I04": intro(M, 4, "CATADOR DE ORINA"),
 "S04a": esc(M, 0.2, -1.2, 0, [a(M, "👃", x=-1.6, z=-0.6, t=3, tam=0.6, y=1.5, flota=1), a(M, "🫧", x=-0.6, z=-1.6, t=5, tam=0.6, y=1.6, flota=1)], pose0="piensa"),
 "S04b": esc(M, 0.2, -1.2, 0, [a(M, "👅", x=-1.6, z=-0.6, t=1, tam=0.7, y=1.5, flota=1), a(M, "🍯", x=-1.0, z=-1.8, t=5, tam=0.7, y=1.3, flota=1), a(M, m="texto", txt="MELLITUS", x=2.6, z=-3.4, t=8, s=0.7, col="#f0d040")], pose0="asco"),
 "S04c": esc(M, atrezo=[a(M, "🩸", x=1.4, z=-0.4, t=0.5, tam=0.6, y=1.4, flota=1), a(M, "🙏", x=-1.6, z=-0.4, t=4, tam=0.8, y=1.5, flota=1)], pose0="feliz"),
 "I03": intro(X, 3, "LADRÓN DE CADÁVERES"),
 "S03a": esc(X, atrezo=[a(X, "🏫", x=-2.0, z=-1.0, t=4, tam=1.0, y=1.0, flota=1), a(X, "⚰️", x=-1.8, z=-1.6, t=9, tam=1.0, y=0.2)], pose0="explica"),
 "S03b": esc(X, atrezo=[a(X, m="persona", x=-1.6, z=-1.2, t=0, pelo=0x1a1a1a, camiseta=0x2a2a2a, expr="miedo"), a(X, "⛏️", x=-1.0, z=-1.0, t=1, tam=0.6, y=0.9), a(X, "🔒", x=2.2, z=-1.6, t=8, tam=0.6, y=1.6, flota=1)], pose0="miedo"),
 "S03c": esc(X, atrezo=[a(X, m="texto", txt="1828", x=1.4, z=-2.2, t=0.5, s=0.8), a(X, m="texto", txt="16", x=-1.8, z=-2.0, t=5, s=0.9, col="#ff5a4a"), a(X, "⚖️", x=1.2, z=-0.4, t=9, tam=0.8, y=1.5, flota=1)], pose0="miedo"),
 "I02": intro(E, 2, "EMBALSAMADOR"),
 "S02a": esc(E, atrezo=[a(E, "📜", x=-1.6, z=-0.6, t=1, tam=0.7, y=1.3, flota=1), a(E, "👃", x=0.6, z=-1.0, t=4, tam=0.6, y=1.6, flota=1), a(E, "🧠", x=1.0, z=-1.2, t=5, tam=0.6, y=1.9, flota=1)], pose0="asco"),
 "S02b": esc(E, atrezo=[a(E, "🧂", x=-1.6, z=-0.6, t=3, tam=0.7, y=1.2, flota=1), a(E, m="texto", txt="70 DÍAS", x=-1.6, z=-2.2, t=8, s=0.8)], pose0="explica"),
 "S02c": esc(E, atrezo=[a(E, "🪨", x=1.4, z=0.4, t=3, tam=0.5, y=1.4, flota=1), a(E, "🪨", x=1.8, z=0.0, t=3.4, tam=0.4, y=1.8, flota=1), a(E, "👋", x=-1.4, z=-0.4, t=8, tam=0.7, y=1.6, flota=1)], pose0="miedo"),
 "I01": intro(Z, 1, "POZOS NEGROS"),
 "S01a": esc(Z, atrezo=[a(Z, "🌙", x=-2.0, z=-1.0, t=6, tam=0.8, y=2.4, flota=1), a(Z, "💩", x=2.0, z=-2.4, t=1, tam=1.2, y=0.1)], pose0="explica"),
 "S01b": esc(Z, 2.0, -1.6, 0.4, [a(Z, "🪣", x=0.6, z=-1.4, t=4, tam=0.6, y=0.3), a(Z, "🛒", x=-2.6, z=-2.2, t=8, tam=0.9, y=1.6, flota=1)], pose0="asco"),
 "S01c": esc(Z, atrezo=[a(Z, "☠️", x=1.6, z=-1.6, t=0.5, tam=1.0, y=1.2, flota=1), a(Z, "💨", x=2.0, z=-2.4, t=1.5, tam=0.9, y=0.8, flota=1)], pose0="miedo"),
 "S01d": esc(Z, atrezo=[a(Z, "💰", x=1.4, z=-0.4, t=0.5, tam=0.7, y=1.4, flota=1), a(Z, "🤮", x=-1.6, z=-0.4, t=5, tam=0.9, y=1.6, flota=1), a(Z, m="texto", txt="100 %", x=1.2, z=-2.0, t=9, s=0.9, col="#c88a3a")], pose0="asco"),
 "V_Recuento": esc(P, 0, 0.4, 0, [a(P, "🐛", x=-2.4, z=-1.0, t=1, tam=0.5, y=1.6, flota=1), a(P, "💩", x=-1.4, z=-1.8, t=3, tam=0.5, y=1.9, flota=1), a(P, "🐀", x=-0.2, z=-2.2, t=5, tam=0.5, y=2.0, flota=1), a(P, "🏺", x=1.0, z=-2.0, t=7, tam=0.5, y=1.9, flota=1), a(P, "🚽", x=2.0, z=-1.4, t=9, tam=0.5, y=1.7, flota=1), a(P, "⚰️", x=2.6, z=-0.6, t=12, tam=0.5, y=1.5, flota=1)], pose0="explica"),
 "V_Elige": esc(P, 0, 0.4, 0, [a(P, "🚽", x=1.4, z=-0.6, t=3, tam=0.9, y=0.2), a(P, "👑", x=1.4, z=-0.6, t=3.4, tam=0.5, y=1.4, flota=1), a(P, "💰", x=-1.6, z=-0.4, t=6, tam=0.8, y=1.4, flota=1)], pose0="feliz"),
 "V_CTA": esc(P, 0, 0.4, 0, [a(P, "👍", x=1.4, z=-0.2, t=0.5, tam=0.9, y=1.4, flota=1), a(P, "🔔", x=-1.8, z=-0.2, t=3, tam=0.8, y=1.5, flota=1), a(P, "🚿", x=0.4, z=-2.0, t=12, tam=1.0, y=1.6, flota=1)], pose0="saluda"),
}
for k, v in D.items():
    if v.get("anda", 0) is None: del v["anda"]
    if v.get("posefija") == "normal": del v["posefija"]
json.dump({"mundo": "asco", "hud": "ranking", "miraJager": True, "escenas": D}, open("guiones/v10_dirige.json", "w"), ensure_ascii=False, indent=0)
# HUD del asquerómetro resuelto: [puesto, asco, asco_destino, t0, t1]
lin = json.load(open("guiones/v10_linea.json"))
for b in lin["bloques"]:
    for e in b["escenas"]:
        h = e.get("hud")
        if b["id"] == "gancho": e["hud"] = [0, 0.0]
        elif b["id"] == "b99": e["hud"] = [0, 1.0] if h else None
        else:
            n = int(b["id"][1:]); base = LEVEL[PREV[n]]
            e["hud"] = [n, base, LEVEL[n], h[3], h[4]] if h and len(h) >= 5 and h[3] is not None else [n, base]
json.dump(lin, open("guiones/v10_linea.json", "w"), ensure_ascii=False)
print(len(D), [e["clase"] for b in lin["bloques"] for e in b["escenas"] if e["clase"] not in D])
