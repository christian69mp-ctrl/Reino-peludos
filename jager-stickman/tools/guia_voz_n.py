"""Pista GUÍA (sin coste) del piloto N: tiempos por palabra SINTÉTICOS a partir del guion v3.1,
calibrados con la voz real de M (0,046 s por carácter, pausas medidas). Sirve para animar los bloques
antes de tener la voz; cuando llegue la voz real, se sustituyen los .words.json y se reajusta.
Salida: motor3d_real/largo_n/voz_guia/<bloque>.words.json (mismo formato que ElevenLabs) + resumen."""
import re, json, os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = open(os.path.join(RAIZ, 'guiones/PILOTO_N03_guion.md')).read().split('---\n## ', 1)[1].split('\n---')[0]
NOMBRES = ['b00_gancho', 'b01_puck', 'b02_n10', 'b03_n09', 'b04_n08', 'b05_n07', 'b06_n06', 'b07_n05', 'b08_n04', 'b09_n03', 'b10_n02', 'b11_legal', 'b12_n01', 'b13_cierre']
def num_largo(w):  # los números se dicen con letras: se alargan
    d = re.sub(r'\D', '', w); return len(w) + (len(d) * 4 if d else 0)
out = {}; total = 0
bloques = ('## ' + G).split('\n## ')
assert len(bloques) == len(NOMBRES), len(bloques)
for nom, blk in zip(NOMBRES, bloques):
    txt = ' '.join(re.sub(r'\[[^\]]*\]', ' ', l) for l in blk.split('\n')[1:])
    txt = txt.replace('⟂', ' ⟂ ')
    t = 0.2; ws = []
    for tok in txt.split():
        if tok == '⟂': t += 0.6; continue
        d = max(0.12, 0.0457 * num_largo(tok) + 0.03)
        ws.append({'text': tok, 'type': 'word', 'start': round(t, 3), 'end': round(t + d, 3)}); t += d
        t += 0.42 if re.search(r'[.?!…]["»]?$', tok) else 0.16 if re.search(r'[,:;]["»]?$', tok) else 0.08
    json.dump(ws, open(os.path.join(RAIZ, f'motor3d_real/largo_n/voz_guia/{nom}.words.json'), 'w'), ensure_ascii=False)
    out[nom] = round(t, 1); total += t
for k, v in out.items(): print(f'{k:12s} {v:6.1f} s')
print(f'TOTAL voz guía: {total:.0f} s = {int(total//60)}:{int(total%60):02d} (+ tarjetas y stingers ~ {len(NOMBRES)*1.6:.0f} s)')
