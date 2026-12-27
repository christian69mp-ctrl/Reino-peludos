"""Banda sonora de la escena de prueba del piloto M (prólogo + n.º 3), SIN VOZ: música por actos que se calla antes de cada
remate, efectos ligados a la imagen (Kenney CC0 + sintetizados) y ambiente. Tiempos = motor3d_real/medico.js.
Uso (desde jager-stickman/): python3 tools/mezcla_medico.py <salida.wav>
"""
import glob, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from jager import audio as A

SR = A.SR
DUR = 104.0
KEN = "motor3d_real/assets/kenney"
out = np.zeros(int(SR * DUR) + SR, dtype=np.float32)


def k(nombre):
    """Carga un efecto de Kenney por nombre exacto (sin extensión)."""
    p = glob.glob(f"{KEN}/**/{nombre}.ogg", recursive=True)[0]
    return A.load(p)


def pon(t, sig, g=1.0):
    i = int(t * SR); j = min(len(out), i + len(sig))
    if j > i: out[i:j] += sig[: j - i] * g


def ruido(d, corte):
    return A._lowpass(np.random.default_rng(int(d * 1000 + corte)).standard_normal(int(SR * d)).astype(np.float32), corte)


def soplido(d=0.45):          # fuelle: aire filtrado con envolvente de bombeo
    x = ruido(d, 900); n = len(x); e = np.sin(np.linspace(0, np.pi, n)) ** 1.5
    return 0.55 * x * e / (np.abs(x).max() + 1e-6)


def crepita(d=1.2, dens=60):  # tabaco que crepita
    n = int(SR * d); y = np.zeros(n, np.float32); rng = np.random.default_rng(7)
    for i in rng.integers(0, n - 400, int(dens * d)):
        L = rng.integers(60, 300); y[i:i + L] += rng.standard_normal(L) * np.exp(-np.arange(L) / (L / 4)) * 0.4
    return y


def gota(f=1800):
    return A.pop(f0=f, f1=f * 0.45, d=0.07) * 0.7


def boing():
    t = np.arange(int(SR * 0.5)) / SR; f = 140 + 90 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4)
    return 0.6 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5)


def grillo(d=2.5):
    t = np.arange(int(SR * d)) / SR; env = (np.sin(2 * np.pi * 3.2 * t) > 0.55).astype(np.float32)
    return 0.12 * np.sin(2 * np.pi * 4300 * t) * env * (0.5 + 0.5 * np.sin(2 * np.pi * 40 * t))


def bocina():                 # bocina de coche antiguo (dos tonos)
    t = np.arange(int(SR * 0.7)) / SR; f = np.where(t < 0.3, 420, 330)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.25
    return A._lowpass(s.astype(np.float32), 2200) * A._env(len(t), 0.01, 0.1)


def fanfarria():              # dos notas de trompeta
    y = np.zeros(int(SR * 0.9), np.float32)
    for i, (f, t0, d) in enumerate([(523, 0, 0.25), (784, 0.28, 0.6)]):
        t = np.arange(int(SR * d)) / SR; s = sum(np.sin(2 * np.pi * f * h * t) / h for h in range(1, 7)) * A._env(len(t), 0.02, 0.15)
        y[int(t0 * SR): int(t0 * SR) + len(s)] += 0.22 * s
    return y


def gaviota():
    t = np.arange(int(SR * 0.45)) / SR; f = 2200 - 900 * t / 0.45 + 300 * np.sin(2 * np.pi * 14 * t)
    return 0.25 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.45) ** 0.5


def pedorreta():              # el fuelle «por detrás» (comedia, sin nada explícito)
    t = np.arange(int(SR * 0.8)) / SR; f = 95 + 25 * np.sin(2 * np.pi * 23 * t)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t))
    return A._lowpass((s * 0.35).astype(np.float32), 900) * A._env(len(t), 0.01, 0.2)


def tetera(d=1.4):
    t = np.arange(int(SR * d)) / SR; f = 1500 + 900 * t / d
    return 0.16 * np.sin(2 * np.pi * np.cumsum(f) / SR) * A._env(len(t), 0.2, 0.3) * (0.7 + 0.3 * np.sin(2 * np.pi * 6 * t))


def rotulador(d=2.0):
    x = ruido(d, 5000); x = x - A._lowpass(x, 2500); env = (np.sin(np.linspace(0, 9 * np.pi, len(x))) > -0.2)
    return 0.6 * x * env / (np.abs(x).max() + 1e-6)


def tecleo(d=3.0):
    y = np.zeros(int(SR * d), np.float32); rng = np.random.default_rng(3)
    t = 0.0
    while t < d - 0.1:
        c = k(f"click_00{rng.integers(1, 6)}") * 0.35; pon_local(y, t, c); t += 0.07 + rng.random() * 0.12
    return y


def pon_local(y, t, s):
    i = int(t * SR); j = min(len(y), i + len(s)); y[i:j] += s[: j - i]


def ambiente_rio(d, sem=0):
    # chapoteos de agua contra el muro: golpes graves sueltos (no un lecho de ruido), con fundido de entrada y salida
    y = np.zeros(int(SR * d), np.float32); rng = np.random.default_rng(40 + sem); t = 0.3
    while t < d - 0.8:
        L = int(SR * (0.35 + rng.random() * 0.3)); tt = np.arange(L) / SR
        f0 = 90 + rng.random() * 50; g = np.sin(2 * np.pi * f0 * tt * (1 - 0.4 * tt)) * np.exp(-tt * 9)
        z = A._lowpass(rng.standard_normal(L).astype(np.float32), 350) * np.exp(-tt * 14) * 0.35
        pon_local(y, t, (g + z / (np.abs(z).max() + 1e-6) * 0.25) * (0.5 + rng.random() * 0.5)); t += 1.4 + rng.random() * 1.6
    f = int(0.8 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    return y / (np.abs(y).max() + 1e-6) * 0.035


# ---------- MÚSICA por actos (se calla antes de cada remate)
def tramo(estilo, t0, t1, g, silencios=()):
    m = A.music(estilo, t1 - t0 + 0.5).astype(np.float32); m = m[: int((t1 - t0) * SR)]
    m /= (np.abs(m).max() + 1e-6)
    env = np.ones(len(m), np.float32)
    f = int(0.03 * SR); env[:f] = np.linspace(0, 1, f); env[-int(0.08 * SR):] = np.linspace(1, 0, int(0.08 * SR))
    for a, b in silencios:   # hueco de silencio (corte seco, vuelve con golpe)
        i, j = int((a - t0) * SR), int((b - t0) * SR); env[max(0, i - int(0.02 * SR)):j] = 0
    pon(t0, m * env, g)


tramo("polka_limpia", 0.0, 31.0, 0.33, silencios=[(4.9, 5.6), (15.9, 16.5), (19.7, 20.0), (23.9, 24.2), (27.9, 28.4)])
tramo("feria_pifano", 35.0, 104.0, 0.30, silencios=[(45.1, 46.5), (61.8, 62.3), (71.8, 72.6), (76.8, 77.2), (87.9, 88.5), (92.9, 93.4)])

# ---------- AMBIENTE
pon(0.0, ambiente_rio(5.0, 1), 1.0); pon(50.0, ambiente_rio(8.0, 2), 1.0); pon(66.0, ambiente_rio(6.0, 3), 1.0); pon(100.0, ambiente_rio(4.0, 4), 1.0)   # solo cuando el río está en cuadro, con fundidos

# ---------- EFECTOS · REGLA DE VARIEDAD SONORA: cada sonido tiene un id único (archivo de Kenney o síntesis con
# parámetros propios); ningún id se repite antes de 90 s ni más de 3 veces; 6 familias; foley ligado a la acción.
REG = []   # (t, id, familia)


def paso_bajo(x, fc):                   # paso bajo empinado (FFT, caída suave de una octava, ~-60 dB arriba)
    n = len(x); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    h = np.clip(1 - np.log2(np.maximum(f, 1) / fc), 0, 1) ** 2 * (f > fc) + (f <= fc); h = np.maximum(h, 1e-3)
    return np.fft.irfft(X * h, n).astype(np.float32)


_FQ = np.fft.rfftfreq(4096, 1 / SR); _B = (_FQ >= 50) & (_FQ <= 16000); _ULT = [-9.0]


def planitud(x):                        # planitud espectral (magnitud, 50 Hz-16 kHz), el método de Operaciones
    x = np.asarray(x, np.float32); w = np.zeros(4096, np.float32); seg = x[:4096] if len(x) >= 4096 else x; w[:len(seg)] = seg
    m = np.abs(np.fft.rfft(w * np.hanning(4096)))[_B] + 1e-9
    return float(np.exp(np.mean(np.log(m))) / np.mean(m))


def S(t, ident, fam, sig, g=1.0):
    # regla anti-ruido: un efecto ruidoso (paper, aire, fuelle) dura como mucho 0,8 s, se filtra por encima de 3,5 kHz (deja sitio a las sibilantes de la voz), va 8 dB más bajo
    # y no se encadena con otro ruidoso a menos de 0,6 s (la lista sigue igual de variada, pero no hay «cama»)
    sig = np.asarray(sig, np.float32)
    if planitud(sig) > 0.3:
        if t - _ULT[0] < 0.6:
            return
        _ULT[0] = t; L = int(0.8 * SR)
        if len(sig) > L:
            sig = sig[:L].copy(); f = int(0.08 * SR); sig[-f:] *= np.linspace(1, 0, f)
        pk = np.abs(sig).max() + 1e-9; sig = paso_bajo(sig, 3500.0); sig *= pk / (np.abs(sig).max() + 1e-9)
        g *= 0.4
    REG.append((t, ident, fam)); pon(t, sig, g)


def K(t, nombre, fam, g=1.0):
    S(t, nombre, fam, k(nombre), g)


def soplo(sem, d, corte, tono=1.0):     # bombeo de fuelle: cada uno con duración, filtro y tono propios
    x = A._lowpass(np.random.default_rng(sem).standard_normal(int(SR * d)).astype(np.float32), corte); n = len(x)
    e = np.sin(np.linspace(0, np.pi, n)) ** (1.2 + (sem % 3) * 0.4)
    chirr = np.sin(2 * np.pi * np.cumsum(np.full(n, 180 * tono) + 60 * tono * np.linspace(0, 1, n)) / SR) * 0.08 * (sem % 2)
    return (0.55 * x / (np.abs(x).max() + 1e-6) + chirr) * e


def hoja(sem):                           # hoja de calendario que se arranca
    rng = np.random.default_rng(100 + sem); d = 0.18 + rng.random() * 0.12; x = rng.standard_normal(int(SR * d)).astype(np.float32)
    x = x - A._lowpass(x, 1200 + sem * 260); return 0.5 * x * A._env(len(x), 0.004, d * 0.6) / (np.abs(x).max() + 1e-6)


def casco(sem):                          # casco de caballo sobre adoquín
    rng = np.random.default_rng(200 + sem); f = 600 + rng.random() * 700; t = np.arange(int(SR * 0.09)) / SR
    tok = np.sin(2 * np.pi * f * t) * np.exp(-t * 70) + 0.5 * A._lowpass(rng.standard_normal(len(t)).astype(np.float32), 2500) * np.exp(-t * 90)
    return 0.55 * tok


def silbido():                           # silbido de caída (corona)
    t = np.arange(int(SR * 1.1)) / SR; f = 1800 - 1300 * t / 1.1
    return 0.22 * np.sin(2 * np.pi * np.cumsum(f) / SR) * A._env(len(t), 0.05, 0.1)


def puf():                               # nube que estalla
    x = A._lowpass(np.random.default_rng(31).standard_normal(int(SR * 0.9)).astype(np.float32), 400)
    return 0.9 * x / (np.abs(x).max() + 1e-6) * np.exp(-np.arange(len(x)) / SR * 5)


def gavi(f0, sem):
    t = np.arange(int(SR * (0.35 + (sem % 3) * 0.08))) / SR; D = t[-1]; f = f0 - f0 * 0.4 * t / D + f0 * 0.12 * np.sin(2 * np.pi * (11 + sem) * t)
    return 0.25 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / D) ** 0.5


def teclas(d=3.0):                       # máquina de oficina: teclas sintetizadas, todas distintas
    y = np.zeros(int(SR * d), np.float32); rng = np.random.default_rng(9); t = 0.0
    while t < d - 0.1:
        tt = np.arange(int(SR * 0.04)) / SR; c = np.sin(2 * np.pi * (1800 + rng.random() * 1500) * tt) * np.exp(-tt * 160) * 0.3
        pon_local(y, t, c); t += 0.07 + rng.random() * 0.12
    return y


def fuelle_cuero(d=1.9):        # A: bombeo largo y grave con crujido de cuero
    x = A._lowpass(np.random.default_rng(1).standard_normal(int(SR * d)).astype(np.float32), 600); n = len(x)
    e = np.sin(np.linspace(0, np.pi, n)) ** 1.3; cr = crepita(d, 25) * 0.5
    return (0.6 * x / (np.abs(x).max() + 1e-6) + cr[:n]) * e


def fuelle_silbido(d=0.5):       # C: aire fino con silbido de boquilla
    t = np.arange(int(SR * d)) / SR; x = np.random.default_rng(2).standard_normal(len(t)).astype(np.float32); x = x - A._lowpass(x, 2500)
    w = np.sin(2 * np.pi * (1900 + 400 * t / d) * t) * 0.25
    return (0.35 * x / (np.abs(x).max() + 1e-6) + w) * np.sin(np.pi * t / d) ** 1.5


def fuelle_ronco(d=0.6):         # D: ronquido grave con vibración
    t = np.arange(int(SR * d)) / SR; x = A._lowpass(np.random.default_rng(3).standard_normal(len(t)).astype(np.float32), 300)
    am = 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 38 * t))
    return 0.9 * x / (np.abs(x).max() + 1e-6) * am * np.sin(np.pi * t / d)


def fuelle_rapido():             # E: doble soplo corto
    y = np.zeros(int(SR * 0.42), np.float32)
    for i, c in enumerate([1400, 1000]):
        z = A._lowpass(np.random.default_rng(10 + i).standard_normal(int(SR * 0.14)).astype(np.float32), c)
        pon_local(y, i * 0.2, 0.6 * z / (np.abs(z).max() + 1e-6) * np.sin(np.linspace(0, np.pi, len(z))))
    return y


def fuelle_chirrido(d=0.55):     # F: bisagra del fuelle que chirría + aire medio
    t = np.arange(int(SR * d)) / SR; ch = np.sin(2 * np.pi * np.cumsum(700 + 500 * np.sin(2 * np.pi * 3 * t)) / SR) * 0.18
    x = A._lowpass(np.random.default_rng(5).standard_normal(len(t)).astype(np.float32), 1100)
    return (ch + 0.4 * x / (np.abs(x).max() + 1e-6)) * np.sin(np.pi * t / d)


def fuelle_largo(d=2.6):         # oficina: un único soplido largo y suave
    x = A._lowpass(np.random.default_rng(7).standard_normal(int(SR * d)).astype(np.float32), 800)
    return 0.45 * x / (np.abs(x).max() + 1e-6) * np.sin(np.linspace(0, np.pi, len(x))) ** 0.8


AIRE, AGUA, OBJ, IMP, UI, COM = "aire", "agua", "objetos/foley", "impactos", "interfaz", "cómicos/animales"
# prólogo
S(0.05, "soplo_fuelle_A_cuero", AIRE, fuelle_cuero(), 0.9)
S(0.1, "tabaco_crepita_1", OBJ, crepita(1.8), 0.5)
for i, f in enumerate([1500, 1720, 1610, 1880, 1450, 1790]): S(2.1 + i * 0.47 + (i % 2) * 0.1, f"gota_{f}", AGUA, gota(f), 0.6)
K(2.0, "impactGlass_light_001", IMP, 0.15)
S(5.6, "boing", COM, boing()); K(5.6, "glitch_001", UI, 0.6)
for i, n in enumerate([f"card-slide-{j}" for j in range(1, 9)] + ["card-place-1", "card-place-2"]): K(8.3 + i * 0.22, n, OBJ, 0.8)
for i, n in enumerate(["bookOpen", "bookFlip1", "bookFlip2", "bookFlip3"]): K(12.4 + i * 0.72, n, OBJ, 0.9)
S(16.5, "whoosh_corto_sube", AIRE, A.whoosh(0.35, True), 0.6); K(16.6, "metalClick", OBJ); K(17.0, "impactBell_heavy_000", IMP, 0.9)
K(19.2, "impactSoft_medium_001", IMP, 0.6)
for i in range(8): S(20.1 + i * 0.32, f"hoja_calendario_{i + 1}", OBJ, hoja(i), 0.6)
S(22.9, "bocina", COM, bocina(), 0.9)
S(24.3, "gulp", COM, A.pop(f0=300, f1=120, d=0.18), 0.7)
K(25.4, "drawKnife1", OBJ); K(25.55, "cloth1", OBJ, 0.8); K(27.0, "drawKnife3", OBJ, 0.7)
S(28.3, "grillos", COM, grillo(2.6))
S(30.0, "riser_tarjeta", AIRE, A.riser(1.0), 0.6)
K(31.5, "impactPunch_heavy_002", IMP); S(31.5, "boom_tarjeta", IMP, A.boom(1.4), 0.6); S(31.6, "whoosh_largo_baja", AIRE, A.whoosh(0.8, False), 0.5)
# n.º 3
S(35.1, "soplo_eco", AIRE, soplo(4, 0.9, 500, 0.7), 0.55)
for i in range(10): S(39.2 + i * 0.28, f"casco_{i + 1}", OBJ, casco(i), 0.5)
K(40.0, "creak2", OBJ, 0.5)
S(45.3, "silbido_caida", COM, silbido(), 0.8); K(46.5, "impactMetal_heavy_001", IMP); S(46.6, "fanfarria", COM, fanfarria()); K(46.8, "handleCoins", OBJ, 0.7)
S(50.5, "gaviota_a", COM, gavi(2200, 0), 0.8); S(53.2, "gaviota_b", COM, gavi(2600, 1), 0.6)
K(56.35, "metalLatch", OBJ, 0.9); K(56.65, "beltHandle1", OBJ, 0.9); K(56.95, "creak1", OBJ, 0.8)
K(58.3, "select_002", UI, 0.9); K(59.14, "pluck_001", UI, 0.9); K(59.98, "select_005", UI, 0.9)
for i, f in enumerate([1350, 1980, 1550, 1420, 1690, 2050, 1580, 1260]): S(62.1 + i * 0.4, f"gota_{f}", AGUA, gota(f), 0.5)
K(63.25, "cloth3", OBJ, 0.9)
K(66.3, "scratch_001", OBJ, 0.8); S(66.4, "tabaco_crepita_2", OBJ, crepita(3.0, 80), 0.7)
for i, (nm, f) in enumerate([("C_silbido", fuelle_silbido()), ("D_ronco", fuelle_ronco()), ("E_rapido", fuelle_rapido()), ("F_chirrido", fuelle_chirrido())]): S(68.75 + i * 0.785, f"soplo_fuelle_{nm}", AIRE, f, 0.8)
K(68.6, "clothBelt", OBJ, 0.8)
S(72.5, "puf_nube", AIRE, puf(), 0.8); S(72.6, "pedorreta", COM, pedorreta())
for i, f in enumerate([2400, 2000, 2800, 2300, 1900]): S(73.0 + i * 0.3, f"gaviota_{i + 3}", COM, gavi(f, i + 2), 0.7)
S(77.2, "tetera", COM, tetera(1.5)); K(77.2, "cloth4", OBJ, 0.8)
K(81.2, "cloth2", OBJ, 0.9); K(81.5, "bookPlace1", OBJ, 0.7)
S(84.15, "sello", IMP, A.stamp_hit())
S(88.5, "rotulador", OBJ, rotulador(2.4), 0.5)
S(93.2, "teclas_oficina", UI, teclas(3.0))
S(94.2, "soplo_oficina_largo", AIRE, fuelle_largo(), 0.6)
K(98.5, "clothBelt2", OBJ, 0.8)
K(100.3, "confirmation_002", UI, 0.9); K(101.65, "bong_001", UI, 0.8)

# ---------- auditoría (se entrega con el vídeo)
from collections import defaultdict
por = defaultdict(list)
for t, i_, f in REG: por[(i_, f)].append(t)
fallos = [(i_, ts) for (i_, f), ts in por.items() if len(ts) > 3 or any(b - a < 90 for a, b in zip(ts, ts[1:]))]
fams = defaultdict(set)
for (i_, f) in por: fams[f].add(i_)
lin = ["# Auditoría de SFX · escena de prueba del piloto M (prólogo + n.º 3)", "",
       f"- Sonidos distintos: **{len(por)}** (mínimo 40) · familias: **{len(fams)}** (mínimo 6) · eventos: {len(REG)}",
       f"- Repeticiones que incumplen la regla (mismo sonido antes de 90 s o más de 3 veces): **{len(fallos)}**", ""]
for f, ids in fams.items(): lin.append(f"- **{f}** ({len(ids)}): " + ", ".join(sorted(ids)))
lin += ["", "| t (s) | sonido | familia |", "|---|---|---|"] + [f"| {t:.2f} | {i_} | {f} |" for t, i_, f in sorted(REG)]
open(os.environ.get("AUDIT", "/dev/null"), "w").write("\n".join(lin) + "\n")
print("distintos", len(por), "familias", len(fams), "fallos", fallos)

# ---------- normaliza y escribe (el ajuste final a −14 LUFS lo hace largo3d.ajusta)
out *= 0.8 / (np.abs(out).max() + 1e-6)
st = np.stack([out, out], 1)
pcm = (np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes()
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "volume=8.2dB,aresample=176400,alimiter=limit=0.76:attack=5:release=250:level=false,aresample=44100", "-t", str(DUR), sys.argv[1]], input=pcm, check=True)
print("ok", sys.argv[1])
