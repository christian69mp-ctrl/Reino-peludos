# Dirección 3D del vídeo 11 «¿Sobrevivirías un día en el Titanic?». Posiciones del atrezo relativas al centro de cada decorado.
import json
L = {"camarote": (0, 0), "cubierta": (100, 0), "lujo": (-100, 0), "radio": (0, 100), "cofa": (100, 100), "mar": (-100, 100),
     "pecio": (0, -100), "plato": (100, -100), "comedor": (-100, -100)}
JP = {"camarote": (0, 0.4, 0), "cubierta": (0, -2.2, 0), "lujo": (0, 0.6, 0), "radio": (1.0, -2.0, 0), "cofa": (0, 0.2, 0), "mar": (-0.6, 0.6, 0),
      "pecio": (-0.6, 0.6, 0), "plato": (0, 0.4, 0), "comedor": (0, -0.4, 0)}
def a(lugar, e=None, m=None, x=0, z=0, t=0, **k):
    d = {"x": x, "z": z, "t": t, "lugar": lugar, **k}
    if e: d["e"] = e
    if m: d["m"] = m
    return d
def esc(lugar, atrezo=(), j=None, **k):
    cx, cz = L[lugar]; jx, jz, ry = j or JP[lugar]
    return dict(lugar=lugar, jager=[cx + jx, cz + jz, ry], atrezo=list(atrezo), **k)
def p(lugar, x, z, **k):   # otra persona
    return a(lugar, m="persona", x=x, z=z, t=k.pop("t", 0), **k)
CM, CB, LJ, RD, CF, MR, PC, PL, CO = "camarote", "cubierta", "lujo", "radio", "cofa", "mar", "pecio", "plato", "comedor"
BARCO_LEJOS = dict(m="barco", s=1.6, x=4, z=-38, y=0.2, fondo=1)
D = {
 # ---------- gancho
 "A_Camarote": esc(CM, [a(CM, "🎫", x=1.4, z=-0.4, t=0.5, tam=0.7, y=1.4, flota=1), a(CM, "🧳", x=2.2, z=0.4, t=3, tam=0.7, y=0.8), a(CM, "🗽", x=-1.6, z=-1.2, t=7, tam=0.9, y=1.6, flota=1)], pose0="feliz"),
 "A_Titanic": esc(PL, [a(PL, m="barco", s=0.32, x=1.9, z=-1.4, y=0.45, ry=0.5, gira=0.12), a(PL, "🐟", x=-1.8, z=-0.6, t=3, tam=0.7, y=1.5, flota=1), a(PL, "🏊", x=-2.2, z=-1.6, t=5.5, tam=0.8, y=1.8, flota=1), a(PL, "🧊", x=0.4, z=-2.6, t=8, tam=0.9, y=1.9, flota=1)], pose0="explica"),
 "A_Botes": esc(CB, [a(CB, m="texto", txt="2.200", x=1.8, z=-0.6, t=0.3, s=0.9), a(CB, "🚣", x=-1.8, z=-0.4, t=2.4, tam=0.9, y=1.5, flota=1)], pose0="senala"),
 "A_Titulo": esc(MR, [a(MR, m="iceberg", tam=5, x=6, z=-18, y=-0.5, fondo=1), a(MR, **BARCO_LEJOS, apaga=0)], pose0="miedo"),
 # ---------- b01: tercera clase
 "B_Tercera": esc(CM, [a(CM, "🛏️", x=-2.6, z=-1.6, t=0.5, tam=0.8, y=1.9, flota=1), a(CM, "🚰", x=0.6, z=-3.4, t=3.5, tam=0.6, y=2.3, flota=1), a(CM, "💡", x=0.0, z=-1.0, t=6.5, tam=0.5, y=2.5, flota=1), a(CM, "🍽️", x=1.6, z=-0.4, t=9.5, tam=0.7, y=1.4, flota=1)], pose0="feliz"),
 "B_Banyeras": esc(CM, [p(CM, 1.3, -0.8, pelo=0x3a2010, camiseta=0x6a5a4a, expr="enfado"), p(CM, 2.1, -1.4, pelo=0x8a6a3a, camiseta=0x2a3a6a, expr="triste"), p(CM, 2.9, -2.0, pelo=0x1a1a1a, camiseta=0x5a2a2a), a(CM, "🛁", x=-1.8, z=-1.2, t=3, tam=1.0, y=1.4, flota=1), a(CM, "📅", x=-1.4, z=-0.2, t=8.5, tam=0.7, y=1.8, flota=1)], pose0="asco"),
 "B_Desayuno": esc(CO, [a(CO, "🐟", x=1.4, z=-1.2, t=1, tam=0.6, y=1.3, flota=1), a(CO, "🥔", x=-1.4, z=-1.2, t=3, tam=0.6, y=1.3, flota=1), a(CO, "🍳", x=1.0, z=-2.2, t=5, tam=0.6, y=1.6, flota=1), a(CO, "🍞", x=-1.0, z=-2.2, t=7, tam=0.6, y=1.6, flota=1), a(CO, "☝️", x=1.4, z=-0.4, t=14, tam=0.6, y=1.9, flota=1)], pose0="feliz"),
 # ---------- b02: primera clase
 "C_Primera": esc(LJ, [a(LJ, "🏋️", x=1.8, z=-0.6, t=2.5, tam=0.8, y=1.5, flota=1), a(LJ, "🧖", x=-1.8, z=-0.6, t=5, tam=0.8, y=1.5, flota=1), a(LJ, "🎾", x=1.2, z=-1.8, t=7.5, tam=0.6, y=1.9, flota=1), a(LJ, "🏊", x=-1.2, z=-1.8, t=10, tam=0.8, y=1.9, flota=1)], pose0="brazosArriba"),
 "C_Suite": esc(LJ, [p(LJ, 1.5, -0.6, pelo=0x9a9a9a, camiseta=0x141414, alto=1.1, expr="feliz"), a(LJ, "🎩", x=1.5, z=-0.6, t=0, tam=0.5, y=1.6), a(LJ, "💰", x=-1.6, z=-0.6, t=1, tam=0.8, y=1.5, flota=1), a(LJ, "💎", x=-1.2, z=-1.6, t=6, tam=0.6, y=1.9, gira=1.0)], pose0="explica"),
 "C_Separados": esc(CB, [p(CB, -3.4, -2.8, pelo=0x9a9a9a, camiseta=0x141414, alto=1.1, expr="feliz"), a(CB, "🎩", x=-3.4, z=-2.8, t=0, tam=0.5, y=1.6), a(CB, "🚧", x=-1.7, z=-2.4, t=4, tam=0.9, y=0.5), a(CB, "🍞", x=1.4, z=-1.6, t=9, tam=0.6, y=1.5, flota=1), a(CB, "🧈", x=1.8, z=-2.2, t=9.6, tam=0.5, y=1.8, flota=1), a(CB, "📻", x=1.4, z=-2.0, t=16.5, tam=0.7, y=1.6, flota=1)], pose0="triste"),
 # ---------- b03: domingo
 "D_Misa": esc(LJ, [p(LJ, 1.4, -1.0, pelo=0xeeeeee, camiseta=0xf4f4f4, alto=1.1, expr="normal"), a(LJ, "🙏", x=-1.6, z=-0.6, t=1, tam=0.7, y=1.6, flota=1), a(LJ, "🚣", x=-1.2, z=-1.6, t=5, tam=0.8, y=1.6, flota=1), a(LJ, "🚫", x=-1.2, z=-1.55, t=8.5, tam=0.9, y=1.6)], pose0="explica"),
 "D_Radio": esc(RD, [p(RD, -0.3, -2.7, pelo=0x2a1a10, camiseta=0x1a2a4a, habla=1, expr="normal"), a(RD, "✉️", x=-1.8, z=-1.2, t=1.5, tam=0.6, y=2.0, flota=1), a(RD, "💼", x=-2.6, z=-1.8, t=5, tam=0.6, y=2.2, flota=1), a(RD, "🏨", x=-2.2, z=-0.6, t=8.5, tam=0.6, y=2.1, flota=1), a(RD, "🧊", x=2.4, z=-1.2, t=12, tam=0.8, y=2.0, flota=1), a(RD, "⚠️", x=2.6, z=-2.0, t=15, tam=0.8, y=2.4, flota=1), a(RD, "💸", x=-1.0, z=-0.4, t=22, tam=0.7, y=2.3, flota=1)], pose0="explica"),
 "D_Velocidad": esc(CB, [a(CB, "💨", x=1.8, z=-1.0, t=0.5, tam=0.9, y=1.4, flota=1), a(CB, "🌙", x=-2.6, z=-4.0, t=5, tam=0.9, y=3.0, flota=1)], pose0="senala"),
 # ---------- b04: la noche
 "E_Noche": esc(CB, [a(CB, "🥶", x=1.5, z=-1.0, t=0.8, tam=0.7, y=1.7, flota=1), a(CB, m="iceberg", tam=9, x=-26, z=-60, y=-12, fondo=1), a(CB, "🪞", x=-1.8, z=-1.2, t=5, tam=0.7, y=1.5, flota=1), a(CB, "🌑", x=2.6, z=-4.6, t=8, tam=0.9, y=3.4, flota=1)], pose0="cansado"),
 "E_Cofa": esc(CF, [p(CF, 0.8, -0.4, pelo=0x3a2010, camiseta=0x1a1a2a, expr="miedo"), a(CF, "🔭", x=-1.6, z=0.4, t=4, tam=0.7, y=1.8, flota=1), a(CF, "🚫", x=-1.6, z=0.45, t=5, tam=0.8, y=1.8), a(CF, "🔑", x=1.8, z=0.8, t=7, tam=0.6, y=2.0, flota=1)], pose0="miedo"),
 "E_Californian": esc(RD, [p(RD, -0.3, -2.7, pelo=0x2a1a10, camiseta=0x1a2a4a, habla=1, expr="enfado"), a(RD, "🤬", x=-1.8, z=-1.0, t=3, tam=0.8, y=2.1, flota=1), a(RD, "🧊", x=2.2, z=-1.0, t=9, tam=0.7, y=2.0, flota=1), a(RD, "🧊", x=2.8, z=-1.8, t=9.4, tam=0.6, y=2.5, flota=1), a(RD, "📴", x=-1.6, z=-1.6, t=16, tam=0.8, y=2.2, flota=1)], pose0="enfado"),
 # ---------- b05: el choque
 "F_Iceberg": esc(CB, [a(CB, m="iceberg", tam=13, x=-18, z=-30, y=-12, avanza=[1.3, 0], fondo=1), a(CB, "🔔", x=1.8, z=-1.2, t=1, tam=0.8, y=1.8, flota=1), a(CB, m="texto", txt="37 s", x=2.0, z=-2.6, t=7, s=0.9, col="#6ac8ff")], pose0="miedo", noche=True),
 "F_Hielo": esc(CB, [p(CB, 1.6, -1.6, pelo=0x8a6a3a, camiseta=0x2a3a6a, expr="feliz"), a(CB, "🧊", x=0.8, z=-1.0, t=0.5, tam=0.4, y=0.15), a(CB, "🧊", x=-1.2, z=-0.8, t=0.5, tam=0.35, y=0.15), a(CB, "🧊", x=2.4, z=-0.6, t=0.5, tam=0.4, y=0.15), a(CB, "⚽", x=-1.6, z=-1.6, t=5, tam=0.6, y=1.4, flota=1)], pose0="piensa", noche=True),
 "F_Compartimentos": esc(PL, [a(PL, m="barco", s=0.4, x=1.6, z=-1.6, y=0.9, ry=0.4, hunde=[5, 9]), a(PL, "💧", x=-1.6, z=-0.8, t=1, tam=0.7, y=1.5, flota=1), a(PL, "🌊", x=-1.0, z=-2.0, t=5.5, tam=0.9, y=1.3, flota=1)], pose0="explica"),
 "F_Insumergible": esc(PL, [p(PL, 1.6, -0.8, pelo=0x2a1a10, camiseta=0x3a3a3a, alto=1.05, expr="miedo"), a(PL, "📰", x=-1.6, z=-0.6, t=1.5, tam=0.8, y=1.5, flota=1), a(PL, "🧮", x=1.0, z=-1.8, t=9, tam=0.7, y=2.0, flota=1), a(PL, "📉", x=-1.2, z=-1.8, t=13.5, tam=0.8, y=1.9, flota=1)], pose0="piensa"),
 # ---------- b06: los botes
 "G_Botes": esc(CB, [a(CB, m="texto", txt="20", x=1.8, z=-1.2, t=1, s=0.9, col="#6ac8ff"), a(CB, "📜", x=-1.8, z=-0.8, t=10, tam=0.8, y=1.6, flota=1)], pose0="explica"),
 "G_Vacios": esc(MR, [a(MR, m="texto", txt="12 / 40", x=2.2, z=-2.4, t=1, s=0.8, col="#6ac8ff"), a(MR, "🛋️", x=-2.4, z=-1.6, t=7, tam=0.9, y=1.8, flota=1), a(MR, **BARCO_LEJOS)], pose0="piensa"),
 "G_Mujeres": esc(CM, [a(CM, "👩‍👧", x=1.6, z=-0.6, t=0.5, tam=0.8, y=1.6, flota=1), a(CM, "🧭", x=-1.6, z=-0.8, t=5.5, tam=0.7, y=1.6, flota=1), a(CM, "🌀", x=-1.0, z=-2.2, t=7.5, tam=0.9, y=2.2, gira=1.5), a(CM, "📉", x=1.2, z=-2.0, t=10.5, tam=0.8, y=2.2, flota=1)], pose0="miedo", noche=True),
 # ---------- b07: quién se salva
 "H_Cifras": esc(PL, [a(PL, "🎩", x=-2.0, z=-1.0, t=1, tam=0.8, y=1.6, flota=1), a(PL, "🧢", x=0.0, z=-2.2, t=4.5, tam=0.8, y=2.0, flota=1), a(PL, "⚓", x=2.0, z=-1.0, t=8, tam=0.8, y=1.6, flota=1)], pose0="explica"),
 "H_Orquesta": esc(CB, [p(CB, -2.2, -3.2, pelo=0x1a1a1a, camiseta=0x141414), p(CB, -1.2, -3.6, pelo=0x6a4a2a, camiseta=0x141414), p(CB, 2.2, -3.2, pelo=0x9a9a9a, camiseta=0x141414), a(CB, "🎻", x=-2.2, z=-3.0, t=0.3, tam=0.5, y=1.2, flota=1), a(CB, "🎵", x=0.6, z=-3.4, t=1.5, tam=0.7, y=2.2, flota=1), a(CB, "🕯️", x=1.6, z=-1.2, t=5, tam=0.6, y=1.6, flota=1)], pose0="triste"),
 "H_Joughin": esc(CB, [p(CB, 1.5, -1.4, pelo=0x5a3a1a, camiseta=0xf4f4f4, alto=1.05, expr="feliz"), a(CB, "🥃", x=1.9, z=-1.2, t=2, tam=0.5, y=1.5, flota=1), a(CB, "🪑", x=-1.6, z=-1.2, t=5, tam=0.7, y=1.4, flota=1), a(CB, "🥶", x=-1.0, z=-2.2, t=8, tam=0.7, y=2.0, flota=1), a(CB, "💪", x=1.0, z=-2.2, t=11, tam=0.7, y=2.0, flota=1)], pose0="explica"),
 "H_Perros": esc(LJ, [p(LJ, 1.5, -0.8, pelo=0xb06a2a, camiseta=0x6a2a5a, expr="feliz"), a(LJ, "🐩", x=1.2, z=-0.4, t=1, tam=0.5, y=1.0), a(LJ, "🐕", x=-1.6, z=-0.4, t=2, tam=0.6, y=0.3), a(LJ, "🐶", x=-0.6, z=-1.4, t=3, tam=0.5, y=0.3)], pose0="feliz"),
 "H_Proa": esc(MR, [a(MR, **{**BARCO_LEJOS, "hunde": [-4, 8]})], pose0="miedo"),
 # ---------- b08: el hundimiento
 "I_Hunde": esc(MR, [a(MR, **{**BARCO_LEJOS, "hunde": [-4, 3], "parte": 5.2, "apaga": 4.0})], pose0="miedo"),
 "I_Agua": esc(MR, [a(MR, m="texto", txt="−2 °C", x=2.2, z=-2.2, t=1.5, s=0.9, col="#6ac8ff"), a(MR, "🥶", x=-2.2, z=-1.2, t=3, tam=0.8, y=1.8, flota=1), a(MR, "⏱️", x=-1.4, z=-2.4, t=5.5, tam=0.8, y=2.2, flota=1)], pose0="triste"),
 "I_Carpathia": esc(MR, [a(MR, m="barco", s=1.3, x=40, z=-70, y=0.2, ry=0.6, avanza=[-1.6, 1.4], fondo=1), a(MR, "🛟", x=1.8, z=-1.2, t=5, tam=0.8, y=1.8, flota=1), a(MR, "🌅", x=-3.0, z=-6, t=2, tam=1.2, y=2.0)], pose0="feliz"),
 "I_Californian": esc(MR, [a(MR, m="barco", s=1.0, x=-30, z=-60, y=0.2, ry=-0.3, apaga=0, fondo=1), a(MR, "📴", x=1.8, z=-1.2, t=1, tam=0.8, y=1.9, flota=1)], pose0="enfado"),
 "I_Violet": esc(PL, [p(PL, 1.5, -0.8, pelo=0x4a2a14, camiseta=0x1a1a1a, expr="feliz"), a(PL, "🚢", x=-2.2, z=-1.2, t=0.5, tam=0.6, y=1.9, flota=1), a(PL, "💥", x=-1.2, z=-2.0, t=3.5, tam=0.6, y=2.2, flota=1), a(PL, "🚢", x=-0.2, z=-2.4, t=6.5, tam=0.6, y=2.3, flota=1), a(PL, "🍀", x=2.0, z=-1.6, t=11, tam=0.8, y=2.1, gira=1.0)], pose0="feliz"),
 # ---------- b99: veredicto
 "V_Cuentas": esc(PL, [a(PL, "🐟", x=-2.4, z=-1.0, t=1, tam=0.5, y=1.6, flota=1), a(PL, "🛁", x=-1.4, z=-1.8, t=3, tam=0.5, y=1.9, flota=1), a(PL, "🏊", x=-0.2, z=-2.2, t=5, tam=0.5, y=2.0, flota=1), a(PL, "🧊", x=1.0, z=-2.0, t=7, tam=0.5, y=1.9, flota=1), a(PL, "🚣", x=2.0, z=-1.4, t=9, tam=0.5, y=1.7, flota=1)], pose0="explica"),
 "V_Sobrevives": esc(PL, [a(PL, "🎫", x=-1.8, z=-0.6, t=1, tam=0.7, y=1.6, flota=1), a(PL, "⏰", x=-1.0, z=-1.8, t=3, tam=0.6, y=2.0, flota=1), a(PL, "🍀", x=1.0, z=-1.8, t=5, tam=0.6, y=2.0, gira=1.0), a(PL, "❌", x=1.8, z=-0.6, t=9.5, tam=0.9, y=1.6, flota=1)], pose0="piensa"),
 "V_Pecio": esc(PC, [a(PC, "🔦", x=1.6, z=-0.6, t=2, tam=0.7, y=1.6, flota=1), a(PC, m="texto", txt="1985", x=-3.4, z=-2.8, t=5.5, s=0.9, col="#6ac8ff"), a(PC, "🛟", x=1.2, z=-1.6, t=10, tam=0.8, y=2.0, flota=1)], pose0="explica"),
 "V_CTA": esc(PL, [a(PL, "👍", x=1.4, z=-0.2, t=0.5, tam=0.9, y=1.4, flota=1), a(PL, "🔔", x=-1.8, z=-0.2, t=3, tam=0.8, y=1.5, flota=1), a(PL, "🐪", x=-1.6, z=-2.0, t=7, tam=0.7, y=2.0, flota=1), a(PL, "🤠", x=0.0, z=-2.4, t=7.6, tam=0.7, y=2.2, flota=1), a(PL, "🏯", x=1.6, z=-2.0, t=8.2, tam=0.7, y=2.0, flota=1), a(PL, "🛟", x=0.6, z=-1.2, t=12, tam=0.8, y=1.8, flota=1)], pose0="saluda"),
}
json.dump({"mundo": "titanic", "hud": "reloj", "miraJager": True, "escenas": D}, open("guiones/v11_dirige.json", "w"), ensure_ascii=False, indent=0)
# HUD: [día, hora, vida, vida_destino, t0, t1]; el día cambia a LUN 15 ABR a medianoche (bloque b06 en adelante)
lin = json.load(open("guiones/v11_linea.json"))
dia = "DOM 14 ABR"
for b in lin["bloques"]:
    if b["id"] in ("b06", "b07", "b08", "b99"): dia = "LUN 15 ABR"
    for e in b["escenas"]:
        h = e.get("hud")
        if h and h[0] is None or (h and isinstance(h[0], str) and not h[0].startswith(("DOM", "LUN"))): pass
        if h:
            if isinstance(h[0], str) and h[0][:3] in ("DOM", "LUN"): continue   # ya resuelto
            r = h[1:] + [None] * (5 - len(h[1:]))
            e["hud"] = [dia, r[0], r[1], r[2], r[3] if r[3] is not None else 0, r[4] if r[4] is not None else 0.6]
json.dump(lin, open("guiones/v11_linea.json", "w"), ensure_ascii=False)
print(len(D), [e["clase"] for b in lin["bloques"] for e in b["escenas"] if e["clase"] not in D])
