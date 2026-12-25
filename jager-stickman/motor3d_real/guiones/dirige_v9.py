# Dirección 3D del vídeo 9 «7 días sin dormir».
import json
C = "cuarto"; R = "carretera"; T = "times"; F = "feria"; P = "plato"
J_C = [-0.4, 1.0, 0.35]; J_P = [0, -80, 0]; J_T = [-80, -1.6, 0]; J_F = [-1.0, 81.2, 0.3]
CAMA = dict(jager=[2.6, -0.9, 0], tumbado=0.78, foco=[2.6, -1.8], tomas=["medio", "primer", "general", "orbita", "medio"])
def a(e=None, m=None, x=0, z=0, t=0, s=1, lugar=None, **k):
    d = {"x": x, "z": z, "t": t, "s": s, **k}
    if e: d["e"] = e
    if m: d["m"] = m
    if lugar: d["lugar"] = lugar
    return d
D = {
 "A_Despertador": dict(lugar=C, **CAMA, atrezo=[a("⏰", x=4.2, z=-2.6, t=1.6, tam=0.7, y=1.0, flota=1)]),
 "A_Siete": dict(lugar=C, jager=J_C, pose0="senala", atrezo=[a(m="texto", txt="7 DÍAS", x=1.4, z=-1.2, t=0.2, s=1.0), a("🚫", x=2.6, z=-1.6, t=2.0, tam=1.3, y=0.7), a("🛌", x=2.6, z=-1.7, t=2.0, tam=0.9, y=0.9)]),
 "A_Avances": dict(lugar=C, jager=J_C, atrezo=[a("🍺", x=1.4, z=1.6, t=0.3, tam=0.8, y=1.0, flota=1), a("👻", x=-2.4, z=0.2, t=4.5, tam=1.0, y=1.0, flota=1), a("⚽", x=1.2, z=2.6, t=8.5, tam=0.7, y=0.2), a("⭐", x=-1.2, z=2.6, t=9, tam=0.7, y=1.9, flota=1)]),
 "A_Bateria": dict(lugar=C, jager=J_C, pose0="brazosArriba", atrezo=[a(m="bateria", x=1.6, z=1.0, t=0.4, s=1.0, de=1.0)]),
 "A_Titulo": dict(lugar=C, jager=J_C, pose0="piensa", atrezo=[a(m="texto", txt="¿7 DÍAS?", x=0.6, z=-1.6, t=0.2, s=1.1), a("⚠️", x=-2.2, z=1.0, t=4.6, tam=0.9, y=1.0, flota=1)]),
 "B_Hora1": dict(lugar=C, jager=J_C, pose0="feliz", atrezo=[a("☕", x=1.2, z=1.8, t=0.5, tam=0.7, y=1.1, flota=1), a("⏳", x=-2.0, z=1.6, t=5, tam=0.8, y=1.0, flota=1)]),
 "B_Adenosina": dict(lugar=P, jager=J_P, atrezo=[a(m="arena", x=1.6, z=-80.4, t=0.2, s=1.0, dura=10), a("🦛", x=-1.8, z=-79.6, t=9.5, tam=1.3), a("🥱", x=-0.2, z=-78.6, t=10, tam=0.7, y=1.7, flota=1)]),
 "B_Cafe": dict(lugar=C, jager=J_C, pose0="explica", atrezo=[a("☕", x=1.2, z=1.6, t=4.5, tam=0.9, y=1.0, flota=1), a("🧲", x=-1.6, z=1.6, t=8, tam=0.8, y=1.0, flota=1), a("🙈", x=-0.6, z=2.4, t=12, tam=0.8, y=1.7, flota=1)]),
 "B_Medianoche": dict(lugar=C, jager=J_C, pose0="enfado", atrezo=[a("🛏️", x=2.6, z=-1.2, t=0.4, tam=1.0, y=0.9), a("🚫", x=0.8, z=1.8, t=4.6, tam=0.9, y=1.0)]),
 "C_Borracho": dict(lugar=R, jager=[78.0, 0.2, 3.14], coche=True, posefija="conduce", foco=[78.0, 0.2], tomas=["medio", "primer", "general", "hombro", "orbita", "medio"], atrezo=[a("🍺", x=75.6, z=-1.5, t=1.0, tam=1.0, y=1.4, flota=1), a(m="texto", txt="0,5 g/l", x=75.2, z=-3.0, t=3.5, s=0.9, col="#ff5a4a"), a("🚔", x=76.0, z=-8, t=14, tam=1.4)]),
 "C_Micro": dict(lugar=R, jager=[78.0, 0.2, 3.14], coche=True, posefija="conduce", foco=[78.0, 0.2], tomas=["primer", "general", "orbita", "medio"], atrezo=[a("😴", x=75.8, z=-1.2, t=2.0, tam=0.8, y=1.6, flota=1), a("⏱️", x=75.6, z=-2.8, t=8, tam=0.8, y=1.4, flota=1)]),
 "C_Peligro": dict(lugar=R, jager=[78.0, 0.2, 3.14], coche=True, posefija="conduce", foco=[78.0, 0.2], atrezo=[a("⚠️", x=76.2, z=-6, t=0.5, tam=1.6, y=0.6), a("🚑", x=83.6, z=-9, t=3, tam=1.4)]),
 "C_Martes": dict(lugar=C, jager=J_C, pose0="agotado", atrezo=[a("🌅", x=5.0, z=1.0, t=0.5, tam=1.0, y=1.8)]),
 "D_Hambre": dict(lugar=C, jager=J_C, pose0="feliz", atrezo=[a("🍕", x=1.4, z=1.2, t=1.0, tam=0.9, y=1.0, flota=1), a("🍔", x=-1.8, z=1.4, t=3.5, tam=0.9, y=1.0, flota=1), a("🍩", x=0.6, z=2.6, t=6, tam=0.7, y=1.6, flota=1), a("🥗", x=-0.8, z=2.6, t=11, tam=0.8, y=0.9), a("🚫", x=-0.8, z=2.65, t=11.4, tam=0.9, y=0.8)]),
 "D_Humor": dict(lugar=P, jager=J_P, atrezo=[a("🧠", x=1.4, z=-80.2, t=2, tam=1.3, y=0.8, gira=0.6), a("😂", x=-1.6, z=-79.8, t=8, tam=1.0, y=1.0, flota=1), a("😭", x=-1.6, z=-79.0, t=11, tam=1.0, y=1.0, flota=1)]),
 "D_Defensas": dict(lugar=C, jager=J_C, pose0="agotado", atrezo=[a("🦠", x=1.2, z=1.6, t=0.5, tam=0.8, y=1.3, flota=1), a("🤧", x=-1.6, z=1.6, t=4, tam=0.9, y=1.2, flota=1)]),
 "D_Bateria": dict(lugar=C, jager=J_C, pose0="miedo", atrezo=[a(m="bateria", x=1.6, z=1.0, t=0.3, s=1.0, de=0.62, a=0.45, dura=3)]),
 "E_Pared": dict(lugar=C, jager=J_C, pose0="miedo", atrezo=[a("👁️", x=-2.0, z=-3.6, t=3, tam=1.2, y=2.0, flota=1), a("🕷️", x=1.6, z=-3.6, t=8, tam=0.9, y=2.6, flota=1), a("👀", x=-4.0, z=-1.0, t=13, tam=1.0, y=2.2, flota=1)]),
 "E_Tripp": dict(lugar=T, jager=[-77.6, 1.6, -0.5], pose0="explica", atrezo=[a(m="persona", x=-80, z=-2.6, t=0, pelo=0x1a1a1a, camiseta=0x4a5a8a, habla=1, expr="miedo"), a("🎙️", x=-80.8, z=-1.2, t=3, tam=0.7, y=1.6, flota=1), a("🔥", x=-81.6, z=-0.4, t=12, tam=0.8, y=0.6), a("🗄️", x=-81.6, z=-0.4, t=12, tam=0.9, y=0.0)]),
 "E_Colador": dict(lugar=C, jager=J_C, pose0="piensa", atrezo=[a("🧠", x=1.2, z=1.6, t=0.5, tam=0.9, y=1.5, flota=1), a("🥣", x=1.2, z=1.6, t=2.5, tam=0.9, y=0.9)]),
 "E_Record": dict(lugar=C, jager=J_C, pose0="senala", atrezo=[a("🏆", x=1.4, z=1.4, t=1.5, tam=1.0, y=0.9, gira=0.8)]),
 "F_Randy": dict(lugar=F, jager=[1.8, 81.6, -0.4], pose0="explica", atrezo=[a(m="persona", x=-0.6, z=80.8, t=0, pelo=0xa06a30, camiseta=0xc0302a, expr="feliz"), a("📅", x=-2.6, z=79.6, t=4, tam=0.9, y=1.6, flota=1), a("🔬", x=-6, z=77.6, t=8, tam=0.9, y=1.0)]),
 "F_Turnos": dict(lugar=F, jager=[1.8, 81.6, -0.4], atrezo=[a(m="persona", x=-0.6, z=80.8, t=0, pelo=0xa06a30, camiseta=0xc0302a, expr="agotado"), a(m="persona", x=-2.2, z=80.0, t=1, pelo=0x1a1a1a, camiseta=0x2a7a4a), a(m="persona", x=0.9, z=79.6, t=4, pelo=0x6a6a6a, camiseta=0xf2f2f2, alto=1.05)]),
 "F_Final": dict(lugar=F, jager=[1.8, 81.6, -0.4], pose0="piensa", atrezo=[a(m="persona", x=-0.6, z=80.8, t=0, pelo=0xa06a30, camiseta=0xc0302a, expr="enfado", habla=1), a("⚽", x=-0.4, z=81.6, t=8, tam=0.8, y=1.7, flota=1), a("⭐", x=-1.4, z=81.4, t=8.4, tam=0.6, y=2.1, flota=1)]),
 "F_Duerme": dict(lugar=C, **CAMA, atrezo=[a("💤", x=2.6, z=-1.4, t=0.8, tam=0.8, y=1.6, flota=1), a(m="texto", txt="14 H", x=0.4, z=-2.0, t=0.4, s=0.8)]),
 "F_Guinness": dict(lugar=C, jager=J_C, pose0="piensa", atrezo=[a("📕", x=1.4, z=1.4, t=0.5, tam=0.9, y=1.1, flota=1), a("❌", x=1.4, z=1.45, t=2, tam=1.0, y=1.0)]),
 "G_Limpieza": dict(lugar=P, jager=J_P, atrezo=[a("🧠", x=1.4, z=-80.2, t=0.5, tam=1.3, y=0.8, gira=0.5), a("🫧", x=1.0, z=-79.4, t=5, tam=0.8, y=1.8, flota=1), a("🧹", x=-1.6, z=-79.8, t=8, tam=1.0, y=0.6)]),
 "G_Recuerdos": dict(lugar=C, jager=[-3.2, -2.2, 0.6], pose0="explica", atrezo=[a("📚", x=-3.4, z=-3.1, t=0.5, tam=0.6, y=1.1), a("🗂️", x=-1.6, z=-1.0, t=2, tam=0.8, y=1.6, flota=1), a("📝", x=-2.2, z=-0.6, t=6, tam=0.7, y=1.0, flota=1)]),
 "G_Delfin": dict(lugar=P, jager=J_P, pose0="feliz", atrezo=[a("🐬", x=1.6, z=-80.4, t=0.3, tam=1.6, y=0.6, flota=1), a("🐘", x=-2.0, z=-80.6, t=7, tam=1.2), a("🦇", x=-1.0, z=-79.0, t=8, tam=0.8, y=1.8, flota=1)]),
 "G_Rojo": dict(lugar=C, jager=J_C, pose0="agotado", atrezo=[a(m="bateria", x=1.6, z=1.0, t=0.3, s=1.0, de=0.30, a=0.20, dura=3)]),
 "H_Ratas": dict(lugar=P, jager=J_P, pose0="piensa", atrezo=[a("🐀", x=1.4, z=-80.0, t=2, tam=1.0), a("🧪", x=-1.6, z=-80.2, t=4, tam=0.9, y=0.8), a("🌡️", x=0.6, z=-79.0, t=9, tam=0.8, y=1.6, flota=1)]),
 "H_IFF": dict(lugar=P, jager=J_P, pose0="miedo", atrezo=[a("🧬", x=1.4, z=-80.2, t=1, tam=1.3, y=0.6, gira=0.8)]),
 "H_Trozos": dict(lugar=C, jager=J_C, pose0="agotado", atrezo=[a("😴", x=1.2, z=1.6, t=1, tam=0.8, y=1.6, flota=1), a("🧩", x=-1.6, z=1.6, t=7, tam=0.9, y=1.1, flota=1)]),
 "H_Dias": dict(lugar=C, jager=J_C, pose0="agotado", atrezo=[a(m="texto", txt="5", x=1.6, z=-1.6, t=0.3, s=0.8), a(m="texto", txt="6", x=0, z=-2.0, t=1.6, s=0.8), a(m="texto", txt="7", x=-1.6, z=-1.6, t=3.0, s=0.8, col="#ff5a4a")]),
 "I_Cama": dict(lugar=C, **CAMA, atrezo=[a(m="texto", txt="168 H", x=0.4, z=-2.0, t=0.4, s=0.9), a("💤", x=2.6, z=-1.4, t=2, tam=0.8, y=1.6, flota=1)]),
 "I_Deuda": dict(lugar=C, **CAMA, atrezo=[a("🏦", x=0.4, z=-1.2, t=0.5, tam=1.0, y=1.0, flota=1), a("❌", x=0.4, z=-1.15, t=2.5, tam=1.0, y=0.9)]),
 "I_REM": dict(lugar=P, jager=J_P, pose0="feliz", atrezo=[a("🌙", x=1.4, z=-80.2, t=0.5, tam=1.0, y=1.8, flota=1), a("🌈", x=-1.6, z=-80.4, t=6, tam=1.2, y=1.2, flota=1), a("🦄", x=-0.4, z=-79.0, t=8, tam=0.9, y=0.4)]),
 "I_Deuda2": dict(lugar=C, jager=J_C, pose0="explica", atrezo=[a("❤️", x=1.4, z=1.4, t=0.3, tam=0.7, y=1.6, flota=1), a("🧠", x=-1.6, z=1.4, t=1.2, tam=0.7, y=1.6, flota=1), a("⚖️", x=0, z=2.4, t=2.2, tam=0.8, y=0.4)]),
 "V_Cuentas": dict(lugar=C, jager=J_C, pose0="explica", atrezo=[a("🍺", x=-2.4, z=1.2, t=0.5, tam=0.6, y=1.2, flota=1), a("😴", x=-1.2, z=2.2, t=2, tam=0.6, y=1.6, flota=1), a("🍕", x=0.6, z=2.4, t=3.5, tam=0.6, y=1.2, flota=1), a("😭", x=1.8, z=1.6, t=5, tam=0.6, y=1.6, flota=1)]),
 "V_Respuesta": dict(lugar=C, jager=J_C, pose0="piensa", atrezo=[a("👎", x=1.4, z=1.4, t=2, tam=1.0, y=1.4, flota=1)]),
 "V_Remedio": dict(lugar=C, jager=J_C, pose0="feliz", atrezo=[a("🛌", x=2.6, z=-1.6, t=0.5, tam=1.1, y=0.9), a(m="texto", txt="7-9 H", x=0.6, z=-1.6, t=0.8, s=0.9, col="#7dff8a")]),
 "V_CTA": dict(lugar=C, jager=J_C, pose0="saluda", atrezo=[a("👍", x=1.4, z=1.6, t=0.5, tam=1.0, y=1.4, flota=1), a("🔔", x=-2.0, z=1.6, t=3, tam=0.9, y=1.5, flota=1)]),
}
json.dump({"mundo": "sindormir", "hud": "bateria", "miraJager": True, "escenas": D}, open("guiones/v9_dirige.json", "w"), ensure_ascii=False, indent=0)
print(len(D))
