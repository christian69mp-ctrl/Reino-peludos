# Dirección 3D del vídeo 8 «Prehistoria»: lugar, Jager [x, z, giro], paseo, atrezo (emoji o modelo) y cuándo aparece (segundo de la escena).
import json
C = "campamento"; E = "entrada"; L = "llanura"; K = "cueva"; P = "plato"
J_C = [-1.4, 2.2, 0.35]; J_E = [0.8, -13.6, 0.2]; J_L = [34, 7, 0]; J_K = [220.6, 0.8, -0.3]; J_P = [-220, 0, 0]
def a(e=None, m=None, x=0, z=0, t=0, s=1, lugar=None, **k):
    d = {"x": x, "z": z, "t": t, "s": s, **k}
    if e: d["e"] = e
    if m: d["m"] = m
    if lugar: d["lugar"] = lugar
    return d
D = {
 # ---------- gancho
 "G_Despierta": dict(lugar=C, jager=[-0.4, 1.6, 0.6], pose0="cansado", atrezo=[a("🥶", x=1.6, z=1.0, t=1.5, tam=0.9, y=1.6, lugar=C, flota=1)]),
 "G_Lugar": dict(lugar=C, jager=J_C, anda=[-4, 4, -1.4, 2.2, 0, 0.5], atrezo=[a("🧊", x=2.2, z=0.5, t=3.4, tam=1.2, lugar=C)]),
 "G_Mitos": dict(lugar=E, jager=J_E, pose0="senala", tomas=["medio", "atrezo", "orbita"], atrezo=[a("🚫", x=0, z=-16.6, t=0.4, tam=2.6, y=0.6), a("🦖", x=3.0, z=-12.8, t=2.3, tam=1.6), a("🚫", x=3.0, z=-12.6, t=2.6, tam=1.9, y=0.0)]),
 "G_Lista": dict(lugar=C, jager=J_C, atrezo=[a(m="hueso", x=1.0, z=2.4, t=0.3, s=1), a(m="propulsor", x=-2.8, z=2.0, t=2.4, s=0.9), a("🦬", x=2.4, z=1.2, t=5.0, tam=1.4), a("🧠", x=-0.3, z=3.2, t=7.1, tam=0.9, y=1.0, flota=1)]),
 "G_Titulo": dict(lugar=C, jager=[-0.6, 1.8, 0.2], pose0="brazosArriba", atrezo=[a(m="texto", txt="¿SOBREVIVIRÍAS?", x=0.4, z=-1.2, t=0.2, s=1.1)]),
 # ---------- b01 mitos
 "H_Cueva": dict(lugar=E, jager=J_E, anda=[-2, -7.4, 0.8, -13.6, 0, 0.3], atrezo=[a(m="fuego", x=1.6, z=-12.6, t=6, s=0.7), a(m="tribu", n=3, x=-2.2, z=-13.0, t=6.5, s=1), a("🦣", x=3.6, z=-9.8, t=13, tam=1.6), a("🏠", x=2.4, z=-8.8, t=14, tam=1.1)]),
 "H_Sagrada": dict(lugar=K, jager=J_K, pose0="piensa", atrezo=[a(m="lampara", x=220.9, z=1.1, y=0.95, t=0, s=1.2)]),
 "H_Dinos": dict(lugar=P, jager=J_P, atrezo=[a("🦖", x=-221.6, z=-0.5, t=0, tam=1.8), a(m="texto", txt="-66 M", x=-219, z=-1.2, t=6, s=1, col="#ff5a4a"), a("🦣", x=-221.8, z=0.8, t=11, tam=1.7), a("🦬", x=-218.2, z=0.8, t=12.2, tam=1.5), a("🐻", x=-219.6, z=1.8, t=13.4, tam=1.2)]),
 "H_Sapiens": dict(lugar=C, jager=J_C, pose0="explica", atrezo=[a("🗣️", x=0.4, z=2.6, t=2, tam=0.9, y=1.2, flota=1), a(m="tribu", n=2, x=1.8, z=0.6, t=4, s=1)]),
 # ---------- b02 cuerpo
 "C_Cerebro": dict(lugar=P, jager=J_P, atrezo=[a("🧠", x=-221.3, z=0.3, t=0.5, tam=1.5, y=0.8, gira=0.6), a("🧠", x=-218.8, z=0.3, t=3.0, tam=1.1, y=0.8, gira=0.6), a("🤷", x=-220, z=1.6, t=6.5, tam=0.9, y=1.4)]),
 "C_Dientes": dict(lugar=C, jager=J_C, pose0="feliz", atrezo=[a("🦷", x=0.4, z=2.8, t=0.5, tam=1.0, y=1.1, flota=1), a("🍞", x=-2.9, z=1.4, t=4, tam=0.8), a("🚫", x=-2.9, z=1.45, t=4.3, tam=1.0)]),
 "C_Edad": dict(lugar=P, jager=J_P, pose0="piensa", atrezo=[a(m="texto", txt="≈ 30", x=-221.8, z=-0.8, t=0.3, s=0.9), a("👶", x=-218.6, z=0.6, t=3.5, tam=1.0), a(m="texto", txt="50-60", x=-218.4, z=-1.2, t=6.5, s=0.9, col="#7dff8a")]),
 "C_Peligros": dict(lugar=C, jager=J_C, pose0="miedo", atrezo=[a("🦠", x=1.2, z=2.6, t=0.5, tam=0.8, y=1.3, flota=1), a("🦴", x=-2.4, z=2.6, t=2, tam=0.9), a("🦣", x=3.5, z=0.4, t=4, tam=1.6, anda=[-0.4, 0])]),
 # ---------- b03 comida
 "D_Tuetano": dict(lugar=C, jager=J_C, pose0="explica", atrezo=[a(m="hueso", x=0.2, z=2.9, t=0.2, s=1.3), a("🪨", x=-0.3, z=3.2, t=2.2, tam=0.6), a("😋", x=-1.6, z=3.0, t=5.5, tam=0.8, y=1.9, flota=1)]),
 "D_Menu": dict(lugar=C, jager=J_C, atrezo=[a("🍖", x=-3.0, z=1.6, t=0, tam=0.8), a("🐟", x=-2.2, z=2.6, t=1.6, tam=0.8), a("🦐", x=-0.8, z=3.3, t=2.4, tam=0.7), a("🌰", x=0.6, z=3.3, t=3.3, tam=0.7), a("🥕", x=1.8, z=2.8, t=4.4, tam=0.7), a("🍄", x=2.6, z=1.8, t=5.2, tam=0.8), a("🐛", x=3.0, z=0.6, t=6.4, tam=0.7), a("🌾", x=-0.2, z=0.2, t=10, tam=1.4)]),
 "D_Paleo": dict(lugar=P, jager=J_P, pose0="piensa", atrezo=[a("📦", x=-221.2, z=0.4, t=0.3, tam=1.3, gira=0.8), a(m="texto", txt="49,99 €", x=-218.6, z=-0.8, t=2.5, s=0.9, col="#ff5a4a")]),
 "D_Horas": dict(lugar=L, jager=J_L, anda=[30, 9, 34, 7, 0, 0.35], atrezo=[a("⏰", x=36, z=6.4, t=0.5, tam=1.0, y=1.4, flota=1), a("😴", x=32.6, z=6.6, t=8, tam=0.9, y=1.6, flota=1), a("🦌", x=38, z=2, t=12, tam=1.6, fondo=True)]),
 # ---------- b04 caza
 "E_NoMamut": dict(lugar=L, jager=J_L, pose0="miedo", atrezo=[a("🦣", x=37.5, z=3.5, t=0, tam=3.2), a("🦌", x=30.5, z=3.5, t=4, tam=1.5), a("🐎", x=31.6, z=1.6, t=5.5, tam=1.6), a("🐇", x=33.2, z=4.4, t=7, tam=0.7)]),
 "E_Propulsor": dict(lugar=L, jager=J_L, pose0="explica", atrezo=[a(m="propulsor", x=34.3, z=7.5, t=0.3, s=1.1), a("🎯", x=40, z=1, t=5, tam=1.2, y=0.6)]),
 "E_Grupo": dict(lugar=L, jager=J_L, atrezo=[a(m="tribu", n=4, x=31, z=6, t=0.5, s=1), a("🦌", x=40, z=2, t=3, tam=1.6, anda=[-0.6, 0.1])]),
 "E_Porra": dict(lugar=C, jager=J_C, pose0="enfado", atrezo=[a("🏏", x=1.5, z=2.2, t=0.3, tam=1.0), a("❌", x=1.5, z=2.3, t=3.5, tam=1.3, y=0.1), a(m="tribu", n=3, x=0.6, z=-0.6, t=7, s=1)]),
 "E_Vecinos": dict(lugar=C, jager=J_C, pose0="piensa", atrezo=[a("👀", x=4.5, z=-2.5, t=0.8, tam=1.0, y=1.4, flota=1)]),
 # ---------- b05 neandertales
 "F_Neander": dict(lugar=E, jager=J_E, atrezo=[a(m="tribu", n=2, x=3.0, z=-12.0, t=0.4, s=1.12), a("🗺️", x=-2.2, z=-10.2, t=6, tam=1.2, y=1.0)]),
 "F_ADN": dict(lugar=P, jager=J_P, pose0="senala", atrezo=[a("🧬", x=-221.3, z=0.2, t=0.3, tam=1.6, y=0.6, gira=1.0), a(m="texto", txt="1-2 %", x=-218.6, z=-1, t=0.6, s=1)]),
 "F_Listos": dict(lugar=E, jager=J_E, atrezo=[a("🪵", x=-1.6, z=-10.2, t=0.4, tam=0.8), a("🩹", x=2.2, z=-10.6, t=6, tam=0.8, y=1.0, flota=1), a(m="tribu", n=2, x=2.6, z=-12.8, t=9, s=1)]),
 "F_Cumplido": dict(lugar=C, jager=J_C, pose0="brazosArriba", atrezo=[a("👍", x=1.2, z=2.6, t=1, tam=1.0, y=1.4, flota=1), a("🛠️", x=-2.4, z=2.6, t=4, tam=0.9)]),
 # ---------- b06 vida diaria
 "G_Ropa": dict(lugar=C, jager=J_C, pose0="miedo", atrezo=[a(m="aguja", x=0.6, z=2.9, t=2, s=1.2), a("🧥", x=-2.6, z=2.2, t=6, tam=1.0), a("🎬", x=2.6, z=1.6, t=10, tam=0.9, y=0.8)]),
 "G_Adornos": dict(lugar=C, jager=J_C, pose0="explica", atrezo=[a(m="collar", x=0.2, z=2.9, t=0.3, s=1.1, gira=0.7), a("🐚", x=-2.6, z=2.0, t=4, tam=0.8), a("🌊", x=-3.4, z=0.4, t=4.5, tam=1.2), a("🤝", x=2.6, z=1.8, t=10, tam=1.0, y=1.0, flota=1)]),
 "G_Lobo": dict(lugar=C, jager=J_C, pose0="feliz", atrezo=[a("🐺", x=1.8, z=1.4, t=0.2, tam=1.3, anda=[-0.05, 0.03]), a("🍖", x=0.4, z=2.2, t=4, tam=0.6), a("🐕", x=2.5, z=2.8, t=11, tam=1.0)]),
 "G_Lampara": dict(lugar=E, jager=J_E, anda=[0.8, -13.6, 0, -16.8, 0.2, 1], pose0="normal", atrezo=[a(m="lampara", x=0.9, z=-7.3, y=1.05, t=0, s=1.2)]),
 # ---------- b07 cueva profunda
 "K_Oscuridad": dict(lugar=K, jager=J_K, pose0="miedo", atrezo=[a(m="lampara", x=221.0, z=1.2, y=0.95, t=0, s=1.3)]),
 "K_Altamira": dict(lugar=K, jager=[220.4, 1.0, 3.0], pose0="senala", mira=3.14, tomas=["hombro", "general", "orbita", "medio"], atrezo=[a(m="lampara", x=220.6, z=2.2, y=0.95, t=0, s=1.3), a("🖌️", x=219.4, z=1.6, t=4, tam=0.6, y=1.2, flota=1)]),
 "K_Manos": dict(lugar=K, jager=[221.6, 1.4, 2.4], pose0="explica", atrezo=[a("✋", x=220.6, z=0.6, t=0.4, tam=0.9, y=1.0, flota=1), a("👩‍🎨", x=219.2, z=0.8, t=8, tam=1.0)]),
 "K_Porque": dict(lugar=K, jager=J_K, pose0="piensa", atrezo=[a("✨", x=219.8, z=0.4, t=0.5, tam=0.8, y=1.6, flota=1), a("❓", x=221.6, z=0.4, t=4, tam=0.9, y=1.9, flota=1)]),
 "K_Sale": dict(lugar=E, jager=J_E, anda=[0, -16.8, 0.8, -13.6, 0, 1], pose0="normal", atrezo=[]),
 # ---------- b08 noche
 "I_Fuego": dict(lugar=C, jager=[-1.0, 1.9, 0.6], pose0="miedo", atrezo=[a("🐺", x=-6, z=-3, t=1, tam=1.3, fondo=True), a("🐻", x=5.5, z=-4, t=2.2, tam=1.6, fondo=True), a(m="tribu", n=3, x=1.2, z=-0.6, t=5, s=1)]),
 "I_Musica": dict(lugar=C, jager=[-1.0, 1.9, 0.6], pose0="feliz", atrezo=[a(m="flauta", x=-0.2, z=2.3, t=0.5, s=1.1), a("🎵", x=0.8, z=2.0, t=2, tam=0.6, y=1.8, flota=1), a(m="tribu", n=3, x=1.6, z=-0.4, t=6, s=1)]),
 "I_Historias": dict(lugar=C, jager=[-1.0, 1.9, 0.6], pose0="explica", atrezo=[a(m="tribu", n=4, x=1.4, z=-0.8, t=0, s=1), a("🌊", x=-3.0, z=0.6, t=7, tam=1.1, y=1.0), a("🚶", x=-3.0, z=2.0, t=11, tam=1.0)]),
 "I_Dormir": dict(lugar=C, jager=[-1.0, 1.9, 0.6], pose0="cansado", atrezo=[a("💤", x=-0.6, z=2.2, t=1.5, tam=0.8, y=1.9, flota=1)]),
 # ---------- b99 veredicto
 "V_Cuentas": dict(lugar=C, jager=J_C, pose0="explica", atrezo=[a(m="hueso", x=-3.0, z=1.6, t=1.0, s=0.8), a(m="propulsor", x=-1.0, z=3.2, t=2.6, s=0.7), a("🦬", x=1.2, z=3.2, t=4.2, tam=0.9), a(m="flauta", x=2.8, z=2.0, t=5.8, s=0.9)]),
 "V_Mito": dict(lugar=C, jager=J_C, pose0="senala", atrezo=[a(m="tribu", n=2, x=1.8, z=0.8, t=0, s=1), a("🌿", x=-2.8, z=2.0, t=8, tam=1.0), a("⭐", x=-1.4, z=3.0, t=10, tam=0.8, y=1.8, flota=1)]),
 "V_Sobrevives": dict(lugar=C, jager=J_C, pose0="piensa", atrezo=[a("✅", x=1.6, z=2.6, t=5, tam=1.0, y=1.6, flota=1)]),
 "V_CTA": dict(lugar=C, jager=[-0.6, 1.8, 0.2], pose0="saluda", atrezo=[a("👍", x=1.4, z=2.2, t=0.5, tam=1.0, y=1.4, flota=1), a("🔔", x=-2.2, z=2.2, t=3, tam=0.9, y=1.5, flota=1)]),
}
json.dump({"mundo": "prehistoria", "escenas": D}, open("guiones/v8_dirige.json", "w"), ensure_ascii=False, indent=0)
print(len(D))
