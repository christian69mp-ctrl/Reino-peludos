# Banda sonora sintetizada (sin samples ni música con derechos) para «Gira la ruleta».
import numpy as np, wave, sys
import os
SR = 44100; DUR = float(os.environ.get('DUR','12'))
N = int(SR * DUR)
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(3)

def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i >= N: return
    s = sig[: j - i] * gain
    L[i:j] += s * (1 - max(0, pan)); R[i:j] += s * (1 + min(0, pan))

def env(n, a=0.002, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def kick(d=0.35):
    n = int(SR * d); t = np.arange(n) / SR
    f = 50 + 110 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .14)

def snare():
    n = int(SR * .22); return (rng.uniform(-1, 1, n) * .7 + np.sin(2*np.pi*190*np.arange(n)/SR) * .3) * env(n, .001, .06)

def hat():
    n = int(SR * .06); x = rng.uniform(-1, 1, n); x = np.diff(np.r_[0, x]); return x * env(n, .0005, .015)

def tone(f, d, a=.003, dec=.3, kind='sin'):
    n = int(SR * d); t = np.arange(n) / SR
    ph = 2 * np.pi * f * t
    w = np.sin(ph) if kind == 'sin' else (2 * (t * f % 1) - 1)  # saw
    return w * env(n, a, dec)

def boom():
    n = int(SR * 1.2); t = np.arange(n) / SR
    f = 35 + 80 * np.exp(-t * 6)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .45)
    return s + rng.uniform(-1, 1, n) * env(n, .001, .05) * .4

def whoosh(d=.45, up=True):
    n = int(SR * d); t = np.arange(n) / SR
    x = rng.uniform(-1, 1, n)
    # filtro paso banda barrido (aprox.: media móvil de ventana variable)
    out = np.zeros(n); acc = 0.0
    for k in range(n):
        p = t[k] / d; a = (0.02 + 0.5 * (p if up else 1 - p))
        acc += a * (x[k] - acc); out[k] = acc
    shape = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    return (out - np.convolve(out, np.ones(30) / 30, 'same')) * shape * 3

def pop():
    n = int(SR * .12); t = np.arange(n) / SR
    f = 400 + 900 * np.exp(-t * 60)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .04)

def tick():
    n = int(SR * .03); return np.sin(2*np.pi*2600*np.arange(n)/SR) * env(n, .0005, .006)

def ding(f=1318.5):
    return tone(f, 1.2, .002, .35) * .6 + tone(f * 2, 1.2, .002, .2) * .25 + tone(f * 1.5, 1.2, .002, .25) * .2

def sparkle(t0, d=1.0, cnt=26):
    for k in range(cnt):
        add(tone(rng.uniform(1800, 4200), .15, .001, .05), t0 + rng.uniform(0, d), .12, rng.uniform(-.8, .8))

def boing():
    n = int(SR * .45); t = np.arange(n) / SR
    f = 220 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4) + 200 * np.exp(-t * 8)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .25)

# ---- Música: 124 BPM, Do menor
BPM = 124; beat = 60 / BPM
bass_notes = [65.41, 65.41, 77.78, 87.31]  # C2 C2 Eb2 F2 por compás
chords = [[261.63, 311.13, 392.0], [261.63, 311.13, 392.0], [311.13, 392.0, 466.16], [349.23, 415.3, 523.25]]
def music(t0, t1, full):
    t = t0; i = 0
    while t < t1 - 1e-6:
        bar = int(i / 4) % 4
        add(kick(), t, .9 if full else .55)
        if i % 2 == 1: add(snare(), t, .35 if full else .18)
        add(hat(), t + beat / 2, .25, .3);
        if full: add(hat(), t + beat / 4, .12, -.3); add(hat(), t + 3 * beat / 4, .12, -.3)
        add(tone(bass_notes[bar], beat * .95, .005, .25, 'saw') * .5, t, .5 if full else .3)
        if full or i % 2 == 0:
            for f in chords[bar]:
                add(tone(f * (2 if full else 1), beat * .5, .004, .12, 'saw'), t + (beat / 2 if i % 2 else 0), .06, (f % 3 - 1) * .4)
        t += beat; i += 1

music(0.0, 2.6, False)
music(2.6, 8.0, False)
music(8.0, DUR-0.4, True)

# ---- Efectos: lista de (tiempo, tipo, volumen) en el fichero JSON del 2.º argumento
import json
EV=json.load(open(sys.argv[2]))
for tt,kind,g in EV:
    if kind=='boom': add(boom(),tt,g)
    elif kind=='pop': add(pop(),tt,g)
    elif kind=='whoosh': add(whoosh(.45),tt,g)
    elif kind=='ding': add(ding(),tt,g)
    elif kind=='ding2': add(ding(987.77),tt,g)
    elif kind=='sparkle': sparkle(tt,1.0,30)
    elif kind=='tick': add(tick(),tt,g,.2)
    elif kind=='boing': add(boing(),tt,g)
    elif kind=='ting': add(tone(2093,.5,.001,.12)*.7,tt,g)
    elif kind=='stamp': add(kick(.4),tt,g); add(snare(),tt,g*.8)
# fundido final y normalizado
fade = np.ones(N); fn = int(SR * .5); fade[-fn:] = np.linspace(1, 0, fn)
L *= fade; R *= fade
peak = max(np.abs(L).max(), np.abs(R).max()); L /= peak / .9; R /= peak / .9
pcm = (np.stack([L, R], 1) * 32767).astype('<i2')
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok')
