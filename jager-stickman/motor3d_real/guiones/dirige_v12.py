# Dirección 3D del vídeo 12 «Las 10 modas más peligrosas de la historia». Posiciones relativas al centro de cada decorado.
# Las escenas «I» se repiten en cada bloque: su clave es «<bloque>:I».
import json
L = {"plato": (0, 0), "castillo": (100, 0), "versalles": (-100, 0), "vestidor": (0, 100), "italia": (-100, 100), "tudor": (100, 100),
     "salon": (0, -100), "sombrereria": (-100, -100), "zapateria": (100, -100), "verde": (200, 0), "fabrica": (-200, 0)}
LEVEL = {None: 0.0, 10: 0.1, 9: 0.2, 8: 0.3, 7: 0.42, 6: 0.5, 5: 0.6, 4: 0.72, 3: 0.82, 2: 0.92, 1: 1.0}
PREV = {10: None, 9: 10, 8: 9, 7: 8, 6: 7, 5: 6, 4: 5, 3: 4, 2: 3, 1: 2}
def a(lugar, e=None, m=None, x=0, z=0, t=0, **k):
    d = {"x": x, "z": z, "t": t, "lugar": lugar, **k}
    if e: d["e"] = e
    if m: d["m"] = m
    return d
def esc(lugar, jx=0.0, jz=-1.2, ry=0.0, atrezo=(), **k):
    cx, cz = L[lugar]
    if lugar == "plato" and jz == -1.2: jz = 1.0
    return dict(lugar=lugar, jager=[cx + jx, cz + jz, ry], atrezo=list(atrezo), **k)
def intro(lugar, n, **k):
    return esc(lugar, -1.0, -0.6, 0.3, [a(lugar, m="texto", txt=f"Nº {n}", x=1.4, z=-2.6, t=0.0, s=1.1, col="#ff4a8a")],
               poses=[[0, "miedo"], [1.2, "piensa"]], tomas=["medio"], **k)
P, CA, VE, VS, IT, TU, SA, SO, ZA, VR, FA = "plato", "castillo", "versalles", "vestidor", "italia", "tudor", "salon", "sombrereria", "zapateria", "verde", "fabrica"
POU, PEL, GOR, CRI, SOM = "poulaines", "peluca", "gorguera", "crinolina", "sombrero"
D = {
 # ---------- gancho: pasarela
 "G_Incomodo": esc(P, atrezo=[a(P, "👠", x=1.4, z=0.4, t=0.3, tam=0.8, y=1.6, flota=1), a(P, "👖", x=-1.4, z=0.4, t=2.4, tam=0.8, y=1.6, flota=1)], pose0="asco"),
 "G_Top": esc(P, 0, 1.0, 0, [a(P, m="texto", txt="TOP 10", x=1.7, z=-1.2, t=0.3, s=1.0, col="#ff4a8a"), a(P, "💀", x=-1.7, z=-0.8, t=9, tam=0.9, y=1.8, flota=1)], anda=[0, -8, 0, 1.0, 0, 0.55], pose0="explica"),
 "G_Avance": esc(P, atrezo=[a(P, "👞", x=1.4, z=0.4, t=0.5, tam=0.7, y=1.6, flota=1), a(P, "👁️", x=-1.4, z=0.4, t=2.5, tam=0.7, y=1.7, flota=1), a(P, "👗", x=1.6, z=-0.8, t=4.5, tam=0.8, y=2.0, flota=1), a(P, "🔥", x=1.6, z=-0.7, t=5.2, tam=0.6, y=1.4, flota=1), a(P, "☢️", x=-1.6, z=-0.8, t=7, tam=0.9, y=2.0, gira=1.0)], pose0="miedo"),
 "G_Medidor": esc(P, atrezo=[a(P, m="texto", txt="0 %", x=1.6, z=-1.0, t=0.4, s=1.0, col="#ff4a8a")], pose0="senala"),
 # ---------- n10 poulaines: castillo
 "n10:I": intro(CA, 10, viste=POU),
 "S10a": esc(CA, atrezo=[a(CA, "📏", x=1.5, z=-0.6, t=6, tam=0.7, y=1.4, flota=1)], viste=POU, pose0="explica"),
 "S10b": esc(CA, atrezo=[a(CA, "⛓️", x=1.5, z=-0.6, t=5, tam=0.6, y=1.0, flota=1), a(CA, "👑", x=-1.6, z=-0.8, t=11, tam=0.7, y=1.8, flota=1)], viste=POU, pose0="feliz"),
 "S10c": esc(CA, -3.6, -2.6, 0.5, [a(CA, "⚠️", x=-2.0, z=-1.6, t=0.5, tam=0.8, y=1.8, flota=1), a(CA, "✂️", x=-1.4, z=-1.0, t=7, tam=0.7, y=1.4, gira=1.2)], viste=POU, pose0="miedo"),
 # ---------- n09 pelucas: Versalles
 "n09:I": intro(VE, 9, viste=PEL),
 "S09a": esc(VE, atrezo=[a(VE, "🪶", x=1.4, z=-0.6, t=6, tam=0.6, y=1.9, flota=1), a(VE, "🌸", x=-1.4, z=-0.6, t=9, tam=0.6, y=1.9, flota=1), a(VE, "🍎", x=1.6, z=-1.6, t=11, tam=0.6, y=2.3, flota=1), a(VE, "⛵", x=-1.2, z=-1.8, t=14, tam=0.8, y=2.4, flota=1)], viste=PEL, pose0="feliz"),
 "S09b": esc(VE, atrezo=[a(VE, "📅", x=1.4, z=-0.6, t=1, tam=0.6, y=1.8, flota=1), a(VE, "🐛", x=-1.0, z=-0.8, t=6, tam=0.4, y=2.6, flota=1), a(VE, "🐛", x=-0.6, z=-1.0, t=6.4, tam=0.35, y=2.9, flota=1), a(VE, "🐛", x=0.4, z=-1.0, t=6.8, tam=0.4, y=2.7, flota=1), a(VE, "🥢", x=1.6, z=-1.4, t=14, tam=0.7, y=1.8, gira=1.0)], viste=PEL, pose0="asco"),
 "S09c": esc(VE, atrezo=[a(VE, "😮‍💨", x=1.4, z=-0.6, t=0.5, tam=0.7, y=1.8, flota=1)], pose0="cansado"),
 # ---------- n08 corsé: vestidor
 "n08:I": intro(VS, 8),
 "S08a": esc(VS, atrezo=[a(VS, "🐋", x=-1.6, z=-0.6, t=4, tam=0.8, y=1.7, flota=1), a(VS, "🪢", x=1.4, z=-0.6, t=7, tam=0.6, y=1.5, flota=1), a(VS, "😵", x=-1.2, z=-1.8, t=14, tam=0.8, y=2.1, flota=1)], pose0="manosCabeza"),
 "S08b": esc(VS, atrezo=[a(VS, "🦴", x=-1.6, z=-0.6, t=2, tam=0.8, y=1.6, gira=0.8), a(VS, "😱", x=1.4, z=-0.6, t=15, tam=0.8, y=1.8, flota=1)], pose0="miedo"),
 # ---------- n07 belladona: terraza italiana
 "n07:I": intro(IT, 7),
 "S07a": esc(IT, atrezo=[a(IT, "👁️", x=1.4, z=-0.6, t=1.5, tam=0.7, y=1.8, flota=1), a(IT, "🫐", x=-1.6, z=-0.6, t=4.5, tam=0.6, y=1.5, flota=1), a(IT, "💃", x=1.2, z=-1.8, t=8, tam=0.8, y=2.0, flota=1)], pose0="feliz"),
 "S07b": esc(IT, atrezo=[a(IT, "☠️", x=1.4, z=-0.6, t=1, tam=0.8, y=1.8, flota=1), a(IT, "🌫️", x=-1.6, z=-0.8, t=5, tam=0.9, y=1.6, flota=1), a(IT, "😎", x=1.0, z=-1.8, t=15, tam=0.7, y=2.1, flota=1)], pose0="miedo"),
 "S07c": esc(IT, atrezo=[a(IT, m="persona", x=1.5, z=-1.0, t=0, pelo=0x3a2a1a, camiseta=0xf4f4f4, alto=1.05, expr="feliz"), a(IT, "💧", x=-1.6, z=-0.6, t=5, tam=0.6, y=1.6, flota=1)], pose0="explica"),
 # ---------- n06 cerusa: corte Tudor
 "n06:I": intro(TU, 6, viste=GOR),
 "S06a": esc(TU, atrezo=[a(TU, "💰", x=-1.6, z=-0.6, t=1, tam=0.7, y=1.6, flota=1), a(TU, "🫙", x=1.4, z=-0.4, t=7, tam=0.6, y=1.5, flota=1), a(TU, m="persona", x=1.6, z=-2.4, t=13, pelo=0xc8501a, camiseta=0xf0e8d8, alto=1.05, expr="normal")], viste=GOR, pose0="explica"),
 "S06b": esc(TU, atrezo=[a(TU, "☠️", x=1.4, z=-0.6, t=3, tam=0.8, y=1.8, flota=1), a(TU, "🔁", x=-1.6, z=-0.8, t=9, tam=0.8, y=1.8, gira=1.4), a(TU, "⚪", x=-1.0, z=-1.8, t=16, tam=0.6, y=2.2, flota=1)], viste=GOR, pose0="asco"),
 # ---------- n05 crinolina: salón victoriano
 "n05:I": intro(SA, 5, viste=CRI),
 "S05a": esc(SA, atrezo=[a(SA, "⛓️", x=1.4, z=-0.4, t=5, tam=0.6, y=1.6, flota=1)], viste=CRI, pose0="feliz"),
 "S05b": esc(SA, atrezo=[a(SA, "🕯️", x=1.4, z=-0.4, t=0.5, tam=0.6, y=1.5, flota=1), a(SA, "🔥", x=1.0, z=0.0, t=5.5, tam=0.9, y=0.6), a(SA, "🔥", x=-1.0, z=0.0, t=6, tam=0.8, y=0.5), a(SA, "🧯", x=-1.6, z=-1.0, t=12, tam=0.7, y=1.6, flota=1)], viste=CRI, pose0="miedo"),
 "S05c": esc(SA, atrezo=[a(SA, "🛞", x=1.6, z=-0.6, t=0.5, tam=0.8, y=1.0, gira=2.0), a(SA, "🎩", x=-1.6, z=-0.6, t=7.5, tam=0.7, y=1.8, flota=1)], viste=CRI, pose0="asco"),
 # ---------- n04 mercurio: sombrerería
 "n04:I": intro(SO, 4, viste=SOM),
 "S04a": esc(SO, 0.4, -1.0, -0.3, [a(SO, m="texto", txt="Hg", x=-1.6, z=-1.6, t=0.5, s=0.9, col="#c8ccd8"), a(SO, "🧪", x=1.0, z=-0.4, t=7, tam=0.6, y=1.6, flota=1), a(SO, "💨", x=1.4, z=-1.6, t=12, tam=0.8, y=2.0, flota=1)], viste=SOM, pose0="explica"),
 "S04b": esc(SO, 0.4, -1.0, -0.3, [a(SO, "😵‍💫", x=-1.4, z=-0.6, t=0.5, tam=0.7, y=1.8, flota=1), a(SO, "😠", x=1.4, z=-0.6, t=4, tam=0.6, y=1.8, flota=1), a(SO, "🙈", x=-1.0, z=-1.8, t=7.5, tam=0.6, y=2.1, flota=1), a(SO, "🏭", x=1.2, z=-1.8, t=16, tam=0.8, y=2.1, flota=1)], viste=SOM, pose0="miedo"),
 # ---------- n03 fluoroscopio: zapatería
 "n03:I": intro(ZA, 3),
 "S03a": esc(ZA, 0.6, -1.4, -0.4, [a(ZA, "👞", x=-1.4, z=-0.6, t=1, tam=0.6, y=1.5, flota=1), a(ZA, "🦴", x=-1.0, z=-1.8, t=12, tam=0.8, y=2.0, gira=0.8)], pose0="feliz"),
 "S03b": esc(ZA, 0.6, -1.4, -0.4, [a(ZA, "☢️", x=-1.4, z=-0.6, t=0.5, tam=0.8, y=1.8, gira=1.0), a(ZA, "🚫", x=-1.0, z=-1.8, t=9, tam=0.8, y=2.0, flota=1), a(ZA, "👣", x=-2.0, z=-1.2, t=14, tam=0.8, y=1.6, flota=1)], pose0="miedo"),
 "S03c": esc(ZA, 0.6, -1.4, -0.4, [a(ZA, m="texto", txt="2", x=-1.6, z=-1.6, t=0.3, s=1.0, col="#5ad86a")], pose0="senala"),
 # ---------- n02 verde arsénico
 "n02:I": intro(VR, 2),
 "S02a": esc(VR, atrezo=[a(VR, "👗", x=1.4, z=-0.4, t=4, tam=0.6, y=1.6, flota=1), a(VR, "🌹", x=-1.4, z=-0.4, t=6, tam=0.6, y=1.6, flota=1), a(VR, "🍬", x=-1.0, z=-1.6, t=8, tam=0.6, y=2.0, flota=1), a(VR, m="texto", txt="As", x=1.6, z=-2.4, t=13, s=0.9, col="#5ad86a")], pose0="feliz"),
 "S02b": esc(VR, atrezo=[a(VR, "🤢", x=1.4, z=-0.4, t=2, tam=0.7, y=1.8, flota=1), a(VR, "💧", x=-1.6, z=-0.6, t=7.5, tam=0.6, y=1.8, flota=1), a(VR, "🎖️", x=1.2, z=-1.8, t=13, tam=0.7, y=2.1, flota=1), a(VR, "❓", x=-1.0, z=-1.8, t=17, tam=0.6, y=2.1, flota=1)], pose0="asco"),
 "S02c": esc(VR, atrezo=[a(VR, "🌟", x=1.4, z=-0.6, t=1, tam=0.8, y=1.9, gira=1.0)], pose0="miedo"),
 # ---------- n01 radio: fábrica de relojes
 "n01:I": intro(FA, 1),
 "S01a": esc(FA, 0, 0.4, 0, [a(FA, "💄", x=1.4, z=0.0, t=1.5, tam=0.6, y=1.6, flota=1), a(FA, "🪥", x=-1.4, z=0.0, t=4.5, tam=0.6, y=1.6, flota=1), a(FA, "🥤", x=1.2, z=-1.0, t=7.5, tam=0.6, y=2.0, flota=1), a(FA, "☢️", x=-1.2, z=-1.0, t=11, tam=0.9, y=2.0, gira=1.0)], pose0="feliz"),
 "S01b": esc(FA, 0, 0.4, 0, [a(FA, "🖌️", x=1.4, z=0.0, t=1.5, tam=0.6, y=1.6, flota=1), a(FA, "👄", x=-1.4, z=0.0, t=6, tam=0.6, y=1.6, flota=1), a(FA, "⌚", x=1.0, z=-1.0, t=9, tam=0.7, y=2.0, gira=1.0)], pose0="explica"),
 "S01c": esc(FA, 0, 0.4, 0, [a(FA, "🦴", x=1.4, z=0.0, t=0.5, tam=0.7, y=1.6, gira=0.8), a(FA, "⚖️", x=-1.4, z=0.0, t=5, tam=0.7, y=1.7, flota=1), a(FA, "📜", x=1.0, z=-1.0, t=8, tam=0.7, y=2.0, flota=1)], pose0="triste"),
 # ---------- b99: pasarela
 "V_Recuento": esc(P, atrezo=[a(P, "👞", x=-2.0, z=-0.4, t=1, tam=0.5, y=2.0, flota=1), a(P, "💇", x=-1.4, z=-1.0, t=3, tam=0.5, y=2.2, flota=1), a(P, "👁️", x=-0.6, z=-1.4, t=5, tam=0.5, y=2.4, flota=1), a(P, "👗", x=0.6, z=-1.4, t=7, tam=0.5, y=2.4, flota=1), a(P, "🎩", x=1.4, z=-1.0, t=9, tam=0.5, y=2.2, flota=1), a(P, "☢️", x=2.0, z=-0.4, t=11, tam=0.5, y=2.0, flota=1)], anda=[0, -7, 0, 1.0, 0.45, 0.9], pose0="explica"),
 "V_Elige": esc(P, atrezo=[a(P, "😎", x=1.4, z=0.4, t=5, tam=0.7, y=1.9, flota=1)], viste=POU, pose0="feliz"),
 "V_CTA": esc(P, atrezo=[a(P, "👍", x=1.4, z=0.4, t=0.5, tam=0.9, y=1.6, flota=1), a(P, "🔔", x=-1.6, z=0.4, t=3, tam=0.8, y=1.7, flota=1), a(P, "🐪", x=-1.6, z=-1.0, t=8, tam=0.7, y=2.2, flota=1), a(P, "🤠", x=0.0, z=-1.6, t=8.6, tam=0.7, y=2.4, flota=1), a(P, "🏯", x=1.6, z=-1.0, t=9.2, tam=0.7, y=2.2, flota=1), a(P, "👕", x=0.6, z=-0.6, t=13, tam=0.8, y=2.0, flota=1)], pose0="saluda"),
}
json.dump({"mundo": "modas", "hud": "ranking", "medidor": "PELIGRÓMETRO", "miraJager": True, "escenas": D}, open("guiones/v12_dirige.json", "w"), ensure_ascii=False, indent=0)
# HUD del peligrómetro resuelto: [puesto, peligro, peligro_destino, t0, t1]
lin = json.load(open("guiones/v12_linea.json"))
for b in lin["bloques"]:
    for e in b["escenas"]:
        h = e.get("hud")
        if b["id"] == "gancho": e["hud"] = [0, 0.0]
        elif b["id"] == "b99": e["hud"] = [0, 1.0] if h else None
        else:
            n = int(b["id"][1:]); base = LEVEL[PREV[n]]
            e["hud"] = [n, base, LEVEL[n], h[3], h[4]] if h and len(h) >= 5 and h[3] is not None else [n, base]
json.dump(lin, open("guiones/v12_linea.json", "w"), ensure_ascii=False)
falta = [b["id"] + ":" + e["clase"] for b in lin["bloques"] for e in b["escenas"] if e["clase"] not in D and b["id"] + ":" + e["clase"] not in D]
print(len(D), falta)
