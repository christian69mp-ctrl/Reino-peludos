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


def ambiente_rio(d):
    x = ruido(d, 500) * 0.25; ola = A._lowpass(np.random.default_rng(5).standard_normal(int(SR * d)).astype(np.float32), 180)
    return x / (np.abs(x).max() + 1e-6) * 0.06 + ola / (np.abs(ola).max() + 1e-6) * 0.05


# ---------- MÚSICA por actos (se calla antes de cada remate)
def tramo(estilo, t0, t1, g, silencios=()):
    m = A.music(estilo, t1 - t0 + 0.5).astype(np.float32); m = m[: int((t1 - t0) * SR)]
    m /= (np.abs(m).max() + 1e-6)
    env = np.ones(len(m), np.float32)
    f = int(0.03 * SR); env[:f] = np.linspace(0, 1, f); env[-int(0.08 * SR):] = np.linspace(1, 0, int(0.08 * SR))
    for a, b in silencios:   # hueco de silencio (corte seco, vuelve con golpe)
        i, j = int((a - t0) * SR), int((b - t0) * SR); env[max(0, i - int(0.02 * SR)):j] = 0
    pon(t0, m * env, g)


tramo("polka_asco", 0.0, 31.0, 0.33, silencios=[(4.9, 5.6), (15.9, 16.5), (19.7, 20.0), (23.9, 24.2), (27.9, 28.4)])
tramo("minueto_moda", 35.0, 104.0, 0.30, silencios=[(45.1, 46.5), (61.8, 62.3), (71.8, 72.6), (76.8, 77.2), (87.9, 88.5), (92.9, 93.4)])

# ---------- AMBIENTE
pon(0.0, ambiente_rio(8.0), 1.0); pon(35.0, ambiente_rio(4.0), 1.0); pon(50.0, ambiente_rio(31.0), 1.0); pon(100.0, ambiente_rio(4.0), 1.0)

# ---------- EFECTOS (ligados a la imagen)
for i in range(3): pon(0.05 + i * 0.9, soplido(0.5), 0.9)                       # P1 fuelle que se infla
pon(0.1, crepita(1.8), 0.5)
for i in range(6): pon(2.1 + i * 0.47 + (i % 2) * 0.1, gota(1600 + i * 120), 0.6)  # P2 gotas
pon(2.0, k("impactGlass_light_001") * 0.15, 1.0)
pon(5.6, boing(), 1.0)                                                          # P3 congelado
pon(5.6, A.glitch_sfx(0.25) * 0.4, 1.0)
for i in range(10): pon(8.3 + i * 0.22, k(f"card-slide-{1 + i % 8}"), 0.8)      # P4 cartas en cascada
for i, n in enumerate(["bookOpen", "bookFlip1", "bookFlip2", "bookFlip3"]): pon(12.4 + i * 0.72, k(n), 0.9)  # P5 libros
pon(16.6, k("metalClick"), 1.0); pon(16.5, A.whoosh(0.35, True), 0.6); pon(17.0, A.boom(1.6), 0.7)   # P6 cuchara + gong
pon(19.2, k("impactPunch_medium_001") * 0.5, 1.0)                               # la mano de la momia asoma
for i in range(8): pon(20.1 + i * 0.32, k(f"bookFlip{1 + i % 3}"), 0.55)         # P7 hojas del calendario
pon(22.9, bocina(), 0.9)
pon(24.3, A.pop(f0=300, f1=120, d=0.18), 0.7)                                   # P8 «gulp»
pon(25.4, k("drawKnife1"), 1.0); pon(27.0, k("drawKnife2"), 0.7)                 # sierra que sale y se guarda
pon(28.3, grillo(2.6), 1.0)                                                     # P9 grillos
pon(30.0, A.riser(1.0), 0.6)                                                    # P10 tarjeta: silencio y golpe
pon(31.5, k("impactPunch_heavy_002"), 1.0); pon(31.5, A.boom(1.4), 0.6); pon(31.6, A.whoosh(0.8, False), 0.5)
pon(35.1, soplido(0.9), 0.55)                                                   # Q1 eco del fuelle del principio
for i in range(10): pon(39.2 + i * 0.28, k(f"footstep_concrete_00{i % 5}"), 0.5) # Q2 caballos sobre adoquines
pon(45.3, A.whoosh(1.0, False), 0.7); pon(46.5, k("impactMetal_heavy_001"), 1.0); pon(46.6, fanfarria(), 1.0)  # Q3 corona
pon(50.5, gaviota(), 0.8); pon(53.2, gaviota(), 0.6)                            # Q4 orilla
for i, n in enumerate(["metalLatch", "metalClick", "metalLatch"]): pon(56.35 + i * 0.3, k(n), 0.9)  # Q5 cierres y tapa
pon(56.6, k("creak1"), 0.8)
for i in range(3): pon(58.3 + i * 0.84, k(f"select_00{i + 2}"), 0.9)
for i in range(8): pon(62.1 + i * 0.4, gota(1500 + i * 90), 0.5)               # Q6 chorreando
pon(63.2, A.whoosh(0.3, True), 0.6); pon(63.4, A.pop(f0=280, f1=110, d=0.2), 0.8)
pon(66.2, crepita(3.0, 80), 0.7)                                                # Q7 pipa
for i in range(4): pon(68.75 + i * 0.785, soplido(0.4), 0.8)
pon(72.6, pedorreta(), 1.0)                                                     # Q8 nube tras el barril
for i in range(5): pon(73.0 + i * 0.3, gaviota(), 0.7)
pon(77.2, tetera(1.5), 1.0)                                                     # Q9 ojos como platos
pon(81.2, k("cloth2"), 0.9); pon(81.5, k("bookFlip2"), 0.6)                     # Q10 panfleto
pon(84.15, A.stamp_hit(), 1.0)
pon(88.5, rotulador(2.4), 0.5)                                                  # Q11 tachón
pon(93.2, tecleo(3.0), 1.0)                                                     # Q12 oficina
for i in range(5): pon(94.0 + i * 1.26, soplido(0.5), 0.6)
pon(100.3, k("confirmation_002"), 0.9)                                          # Q13 votación

# ---------- normaliza y escribe (el ajuste final a −14 LUFS lo hace largo3d.ajusta)
out *= 0.8 / (np.abs(out).max() + 1e-6)
st = np.stack([out, out], 1)
pcm = (np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes()
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", "-t", str(DUR), sys.argv[1]], input=pcm, check=True)
print("ok", sys.argv[1])
