"""Efectos de sonido y música sintetizados por código (sin muestras externas,
sin derechos de autor) y mezcla con la voz de ElevenLabs."""
from __future__ import annotations

import subprocess
import wave

import numpy as np

SR = 44100


def _t(d):
    return np.arange(int(SR * d)) / SR


def _env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    e = np.minimum(1.0, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))
    return e


def _lowpass(x, cutoff):
    """Filtro paso bajo de un polo; cutoff puede variar por muestra."""
    cutoff = np.broadcast_to(cutoff, x.shape)
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a[i]) * x[i] + a[i] * acc
        y[i] = acc
    return y


def whoosh(d=0.45, up=True):
    rng = np.random.default_rng(1)
    n = int(SR * d)
    noise = rng.standard_normal(n)
    sweep = np.linspace(400, 5000, n) if up else np.linspace(5000, 400, n)
    x = _lowpass(noise, sweep) - _lowpass(noise, sweep * 0.25)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return 0.6 * x * env / (np.abs(x).max() + 1e-9)


def pop(f0=500, f1=1300, d=0.09):
    t = _t(d)
    f = np.linspace(f0, f1, len(t))
    return 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(len(t), 0.002, 0.03)


def boom(d=1.4):
    t = _t(d)
    f = 70 * np.exp(-t * 2.5) + 38
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
    rng = np.random.default_rng(2)
    nz = _lowpass(rng.standard_normal(len(t)), 300.0) * np.exp(-t * 7)
    x = tone + 0.8 * nz
    return 0.9 * x / np.abs(x).max()


def clink(f=2600, d=0.35):
    t = _t(d)
    x = sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2.76, 5.4))
    return 0.25 * x * np.exp(-t * 14)


def coins(n=6, gap=0.07):
    out = np.zeros(int(SR * (n * gap + 0.4)))
    rng = np.random.default_rng(3)
    for i in range(n):
        c = clink(rng.uniform(2200, 3400))
        s = int(i * gap * SR)
        out[s:s + len(c)] += c
    return out


def stamp_hit():
    t = _t(0.25)
    rng = np.random.default_rng(4)
    x = _lowpass(rng.standard_normal(len(t)), 1200.0) * np.exp(-t * 30)
    x += 0.6 * np.sin(2 * np.pi * 110 * t) * np.exp(-t * 18)
    return 0.8 * x / np.abs(x).max()


def glitch_sfx(d=0.4):
    rng = np.random.default_rng(5)
    n = int(SR * d)
    x = rng.standard_normal(n)
    gate = np.repeat(rng.random(n // 800 + 1) > 0.4, 800)[:n]
    sq = np.sign(np.sin(2 * np.pi * np.repeat(rng.uniform(80, 900, n // 1200 + 1), 1200)[:n]
                        * np.arange(n) / SR))
    x = (0.5 * x + 0.5 * sq) * gate
    x = np.round(x * 4) / 4                    # «bitcrush»
    return 0.35 * x * np.sin(np.linspace(0, np.pi, n))


def tick():
    t = _t(0.04)
    return 0.4 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 120)


def riser(d=1.2):
    t = _t(d)
    f = np.linspace(200, 1400, len(t))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / d) ** 2
    rng = np.random.default_rng(6)
    x += 0.4 * _lowpass(rng.standard_normal(len(t)), np.linspace(500, 6000, len(t))) * (t / d) ** 2
    return 0.35 * x / np.abs(x).max()


def cat_growl(d=1.3):
    t = _t(d)
    f = 70 + 15 * np.sin(2 * np.pi * 9 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5
    x = _lowpass(x, 600.0)
    env = np.minimum(1, t / 0.15) * np.exp(-np.maximum(0, t - 0.7) * 5)
    return 0.6 * x * env / (np.abs(x).max() + 1e-9)


def drone(d, f=55):
    t = _t(d)
    x = sum(np.sin(2 * np.pi * f * k * t + k) / k for k in (1, 1.5, 2, 3))
    x *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * t)
    fade = np.minimum(1, np.minimum(t / 0.6, (d - t) / 0.6))
    return 0.12 * x * fade / np.abs(x).max()


def _bell(f, d=1.2):
    t = _t(d)
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.0 * t) + \
        0.18 * np.sin(2 * np.pi * f * 3.01 * t)
    return x * np.exp(-t * 3.2) * np.minimum(1, t / 0.003)


def music_box(d, bpm=104, seed=0):
    """Base musical original: caja de música en menor con un pad suave."""
    beat = 60 / bpm / 2
    notes = [57, 60, 64, 69, 67, 64, 60, 64,  57, 60, 65, 69, 67, 65, 60, 65,
             55, 59, 62, 67, 65, 62, 59, 62,  52, 56, 59, 64, 62, 59, 56, 59]
    out = np.zeros(int(SR * d) + SR * 2)
    i = 0
    while i * beat < d:
        midi = notes[i % len(notes)] + 12
        f = 440 * 2 ** ((midi - 69) / 12)
        b = _bell(f) * (0.9 if i % 8 == 0 else 0.6)
        s = int(i * beat * SR)
        out[s:s + len(b)] += b[: len(out) - s]
        i += 1
    t = np.arange(len(out)) / SR
    chords = [(45, 52, 57), (41, 48, 53), (43, 50, 55), (40, 47, 52)]
    bar = beat * 8
    pad = np.zeros_like(out)
    for k in range(int(d / bar) + 2):
        s, e = int(k * bar * SR), int((k + 1) * bar * SR)
        seg = t[s:e] - t[s] if s < len(t) else None
        if seg is None or len(seg) == 0:
            break
        for m in chords[k % 4]:
            f = 440 * 2 ** ((m - 69) / 12)
            pad[s:e] += np.sin(2 * np.pi * f * seg) * np.minimum(1, seg / 0.4) * \
                np.minimum(1, (bar - seg) / 0.4)
    out = 0.08 * out / np.abs(out).max() + 0.035 * pad / (np.abs(pad).max() + 1e-9)
    return out[: int(SR * d)]


def load(path: str) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR),
                          "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


SFX_LEVEL = 0.32      # bus de efectos respecto a la voz
MUSIC_LEVEL = 0.55    # bus de música
DUCK_SFX = 0.30       # mientras habla la voz, efectos al 30 %
DUCK_MUSIC = 0.35     # y música al 35 %
MUSIC_TARGET_DB = None  # si se fija (p. ej. -20): la música bajo la voz queda a ese nivel respecto a la voz (D-ESTUDIO-047)


def mix(voice_path: str, events, out_wav: str, total: float, music=None, beds=()):
    """Mezcla con la VOZ SIEMPRE DELANTE.
    events: [(t, señal, ganancia)] efectos puntuales; beds: fondos largos (drones);
    music: base musical. Efectos, fondos y música se atenúan cuando habla la voz."""
    n = int(total * SR)
    voice = load(voice_path)[:n]
    vbuf = np.zeros(n)
    vbuf[: len(voice)] = voice
    # 1) voz normalizada a un nivel fijo (RMS de las partes habladas)
    active = np.abs(vbuf) > 0.02
    rms = np.sqrt(np.mean(vbuf[active] ** 2)) if active.any() else 0.1
    vbuf *= 0.16 / max(rms, 1e-4)
    # 2) envolvente de voz (ataque rápido, relajación lenta) para el ducking
    win = 1024
    env = np.array([np.abs(vbuf[i:i + win]).max() for i in range(0, n, win)])
    env = np.clip(env / 0.08, 0, 1)
    sm = np.zeros_like(env)
    cur = 0.0
    for i, x in enumerate(env):
        cur = x if x > cur else cur * 0.93            # ~0.3 s de relajación
        sm[i] = cur
    talk = np.repeat(sm, win)[:n]
    duck_sfx = 1 - (1 - DUCK_SFX) * talk
    duck_music = 1 - (1 - DUCK_MUSIC) * talk
    # 3) buses
    sfx_bus = np.zeros(n)
    for t0, sig, g in list(events) + list(beds):
        st = int(t0 * SR)
        if st >= n:
            continue
        e = min(n, st + len(sig))
        sfx_bus[st:e] += sig[: e - st] * g
    music_bus = np.zeros(n)
    if music is not None:
        music_bus[: min(n, len(music))] = music[:n]
    if MUSIC_TARGET_DB is not None and music_bus.any():
        mr = np.sqrt(np.mean(music_bus[music_bus != 0] ** 2))
        music_bus *= 0.16 * 10 ** (MUSIC_TARGET_DB / 20) / max(mr * MUSIC_LEVEL * DUCK_MUSIC, 1e-6)
    out = vbuf + sfx_bus * SFX_LEVEL * duck_sfx + music_bus * MUSIC_LEVEL * duck_music
    # 4) limitador suave (no baja la voz entera por un pico de efecto)
    out = np.tanh(out * 1.1) / np.tanh(1.1)
    out *= 0.95 / max(0.95, np.abs(out).max())
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((out * 32767).astype(np.int16).tobytes())
    return out_wav


# ----------------------------------------------------------------------------
# Músicas de fondo por estilo (una distinta para cada vídeo)
# ----------------------------------------------------------------------------
def _midi(m):
    return 440 * 2 ** ((m - 69) / 12)


def _pluck(f, d=0.6, bright=0.5):
    t = _t(d)
    x = sum((bright ** (k - 1)) * np.sin(2 * np.pi * f * k * t) / k for k in range(1, 6))
    return x * np.exp(-t * (6 + f / 200)) * np.minimum(1, t / 0.002)


def _place(out, sig, t0):
    s = int(t0 * SR)
    if s < len(out):
        e = min(len(out), s + len(sig))
        out[s:e] += sig[: e - s]


def vals_oscuro(d, bpm=156):
    """Vals 3/4 en re menor armónico: pizzicato, celesta y cascabeles (vídeo 2)."""
    beat = 60 / bpm
    bar = beat * 3
    prog = [(50, (62, 65, 69)), (55, (62, 67, 70)), (57, (61, 64, 69)), (50, (62, 65, 69)),
            (46, (62, 65, 70)), (55, (62, 67, 70)), (57, (61, 64, 67)), (50, (62, 65, 69))]
    melody = [74, 73, 74, 77, 76, 74, 73, 69, 70, 69, 67, 65, 64, 65, 67, 69,
              70, 72, 74, 77, 76, 73, 69, 64, 65, 67, 69, 70, 69, 67, 65, 62]
    n = int(SR * d) + SR * 2
    bass, chords, mel, bells = (np.zeros(n) for _ in range(4))
    k = 0
    while k * bar < d:
        root, ch = prog[k % len(prog)]
        t0 = k * bar
        _place(bass, _pluck(_midi(root - 12), 0.9, 0.35), t0)
        for b in (1, 2):
            for m in ch:
                _place(chords, _pluck(_midi(m), 0.35, 0.6) * 0.5, t0 + b * beat)
        for i in range(4):                                   # melodía en negras/corcheas
            m = melody[(k * 4 + i) % len(melody)]
            if (k // 8) % 2 == 1 or i % 2 == 0:
                _place(mel, _bell(_midi(m + 12), 0.9) * 0.6, t0 + i * bar / 4)
        rng = np.random.default_rng(k)
        for b in range(3):                                   # cascabeles suaves
            nz = rng.standard_normal(int(SR * 0.08)) * np.exp(-np.arange(int(SR * 0.08)) / SR * 50)
            _place(bells, _lowpass(nz, 6000.0) - _lowpass(nz, 2500.0), t0 + b * beat)
        k += 1
    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.09 * norm(bass) + 0.05 * norm(chords) + 0.06 * norm(mel) + 0.03 * norm(bells)
    return out[: int(SR * d)]


def swing_jugueteria(d, bpm=132):
    """Swing retro de juguetería años 50 (marimba, contrabajo, escobillas) con giros
    cromáticos inquietantes: inocente... pero algo no cuadra (vídeo 3)."""
    beat = 60 / bpm
    bar = beat * 4
    sw = beat * 0.62                                   # corchea con swing
    prog = [(48, (64, 67, 70)), (45, (64, 67, 72)), (50, (65, 69, 72)), (43, (65, 71, 74)),
            (48, (64, 67, 70)), (44, (63, 68, 72)), (43, (62, 65, 71)), (48, (64, 67, 72))]
    walk = [0, 4, 7, 6]
    riff = [72, 76, 79, 78, 76, 72, 70, 71, 74, 77, 81, 80, 79, 75, 74, 72]
    n = int(SR * d) + SR * 2
    bass, comp, mel, br = (np.zeros(n) for _ in range(4))
    k = 0
    while k * bar < d:
        root, ch = prog[k % len(prog)]
        t0 = k * bar
        for b in range(4):
            _place(bass, _pluck(_midi(root - 12 + walk[b]), 0.5, 0.3), t0 + b * beat)
        for b in (1, 3):
            for m in ch:
                _place(comp, _pluck(_midi(m), 0.18, 0.7) * 0.5, t0 + b * beat)
        if (k // 4) % 2 == 0:
            for i in range(8):
                if i in (3, 7) and k % 2:
                    continue
                m = riff[(k * 8 + i) % len(riff)]
                _place(mel, _pluck(_midi(m), 0.35, 0.8) + 0.4 * _pluck(_midi(m + 12), 0.35, 0.5),
                       t0 + (i // 2) * beat + (i % 2) * sw)
        else:
            for i, m in enumerate((ch[2] + 12, ch[1] + 12)):
                _place(mel, _bell(_midi(m), 1.4) * 0.7, t0 + i * 2 * beat)
        rng = np.random.default_rng(k + 99)
        for i in range(8):
            ln = int(SR * 0.06)
            nz = rng.standard_normal(ln) * np.exp(-np.arange(ln) / SR * 70) * (1.0 if i % 2 else 0.5)
            _place(br, nz - _lowpass(nz, 3000.0), t0 + (i // 2) * beat + (i % 2) * sw)
        k += 1

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.10 * norm(bass) + 0.04 * norm(comp) + 0.06 * norm(mel) + 0.025 * norm(br)
    return out[: int(SR * d)]


def danza_medieval(d, bpm=118):
    """Danza medieval en re dórico: bordón de gaita, flauta con vibrato, laúd y pandero (serie Edad Media)."""
    beat = 60 / bpm
    bar = beat * 3                                         # compás ternario (saltarello lento)
    mel = [74, 76, 77, 79, 77, 76, 74, 72, 74, 76, 74, 72, 69, 71, 72, 74,
           77, 79, 81, 79, 77, 76, 77, 79, 76, 74, 72, 71, 72, 74, 74, 74]
    lute_roots = [50, 50, 48, 50, 53, 48, 50, 50]
    n = int(SR * d) + SR * 2
    drone, flute, lute, perc = (np.zeros(n) for _ in range(4))
    t = np.arange(n) / SR
    for f, a in ((_midi(38), 1.0), (_midi(45), 0.7), (_midi(50), 0.5)):    # bordón continuo
        drone += a * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) + 0.15 * np.sin(6 * np.pi * f * t))
    drone *= 0.85 + 0.15 * np.sin(2 * np.pi * 0.2 * t)
    k = 0
    while k * bar < d:
        t0 = k * bar
        r = lute_roots[k % len(lute_roots)]
        for b in range(3):
            for m in ((r, r + 7) if b == 0 else (r + 12, r + 15 if b == 1 else r + 19)):
                _place(lute, _pluck(_midi(m), 0.5, 0.55) * (0.8 if b else 1.0), t0 + b * beat)
        if (k // 8) % 2 == 0 or k % 2 == 0:
            for i in range(3):
                m = mel[(k * 3 + i) % len(mel)]
                ln = beat * (1.0 if i < 2 else 0.95)
                tt = np.arange(int(SR * ln)) / SR
                f = _midi(m) * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * tt) * np.minimum(1, tt * 4))
                ph = 2 * np.pi * np.cumsum(f) / SR
                sig = (np.sin(ph) + 0.08 * np.sin(2 * ph)) * np.minimum(1, tt / 0.04) * np.minimum(1, (ln - tt) / 0.05)
                rng = np.random.default_rng(k * 3 + i)
                sig += 0.03 * rng.standard_normal(len(sig)) * np.minimum(1, tt / 0.04)
                _place(flute, sig, t0 + i * beat)
        rng = np.random.default_rng(k + 7)
        for b, g in ((0, 1.0), (1, 0.45), (2, 0.6)):         # pandero: golpe grave + sonajas
            ln = int(SR * 0.12)
            tt = np.arange(ln) / SR
            hit = np.sin(2 * np.pi * 90 * tt) * np.exp(-tt * 30) * (1.0 if b == 0 else 0.3)
            jing = rng.standard_normal(ln) * np.exp(-tt * 35)
            _place(perc, g * (hit + 0.5 * (jing - _lowpass(jing, 4000.0))), t0 + b * beat)
        k += 1

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.035 * norm(drone) + 0.065 * norm(flute) + 0.07 * norm(lute) + 0.05 * norm(perc)
    return out[: int(SR * d)]


def marcha_romana(d, bpm=100):
    """Marcha romana: lira arpegiada, fanfarria de bucinas y gran tambor (serie, cap. Roma)."""
    beat = 60 / bpm
    bar = beat * 4
    prog = [(43, (55, 59, 62)), (41, (53, 57, 60)), (43, (55, 59, 62)), (38, (50, 54, 57)),
            (43, (55, 59, 62)), (36, (48, 52, 55)), (38, (50, 54, 57)), (43, (55, 59, 62))]
    fanfare = [(0, 67, 1.0), (1, 67, 0.5), (1.5, 71, 0.5), (2, 74, 1.5), (3.5, 72, 0.5),
               (0, 71, 1.0), (1, 69, 1.0), (2, 67, 2.0)]
    n = int(SR * d) + SR * 2
    lyre, brass, drum, bass = (np.zeros(n) for _ in range(4))
    k = 0
    while k * bar < d:
        root, ch = prog[k % len(prog)]
        t0 = k * bar
        _place(bass, _pluck(_midi(root), 1.2, 0.3), t0)
        _place(bass, _pluck(_midi(root), 0.8, 0.3) * 0.7, t0 + 2 * beat)
        arp = [ch[0], ch[1], ch[2], ch[1] + 12, ch[2], ch[1], ch[0] + 12, ch[2]]
        for i, m in enumerate(arp):
            _place(lyre, _pluck(_midi(m + 12), 0.7, 0.45) * (1.0 if i % 2 == 0 else 0.7), t0 + i * beat / 2)
        if (k // 2) % 2 == 0:
            half = (k % 2) * 5
            for (b, m, ln) in fanfare[half:half + 5] if half == 0 else fanfare[5:]:
                dur = ln * beat
                tt = np.arange(int(SR * dur)) / SR
                f = _midi(m)
                ph = 2 * np.pi * f * tt
                sig = sum(np.sin(ph * h) / h ** 1.2 for h in range(1, 8))
                env = np.minimum(1, tt / 0.05) * np.minimum(1, (dur - tt) / 0.08) * (0.9 + 0.1 * np.sin(2 * np.pi * 5 * tt))
                _place(brass, _lowpass(sig * env, 2200.0), t0 + b * beat)
        for b in range(4):                                      # gran tambor
            ln = int(SR * 0.4)
            tt = np.arange(ln) / SR
            g = 1.0 if b in (0, 2) else 0.45
            hit = np.sin(2 * np.pi * (70 - 30 * tt) * tt) * np.exp(-tt * 9) * g
            _place(drum, hit, t0 + b * beat)
        k += 1

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.07 * norm(lyre) + 0.05 * norm(brass) + 0.07 * norm(drum) + 0.06 * norm(bass)
    return out[: int(SR * d)]


def saga_nordica(d, bpm=84):
    """Saga nórdica: tambor de marco, bordón grave, coro de pads y fídula con arco (cap. vikingos)."""
    beat = 60 / bpm
    bar = beat * 4
    mel = [62, 65, 67, 69, 67, 65, 64, 62, 60, 62, 65, 64, 62, 60, 57, 62]
    roots = [38, 38, 36, 41, 38, 43, 41, 38]
    n = int(SR * d) + SR * 2
    drum, drone, pad, fid = (np.zeros(n) for _ in range(4))
    t = np.arange(n) / SR
    drone += np.sin(2 * np.pi * _midi(38) * t) + 0.5 * np.sin(2 * np.pi * _midi(45) * t) + 0.2 * np.sin(4 * np.pi * _midi(38) * t)
    k = 0
    while k * bar < d:
        t0 = k * bar
        r = roots[k % len(roots)]
        ln = int(SR * bar)
        tt = np.arange(ln) / SR
        ch = sum(np.sin(2 * np.pi * _midi(m) * tt * (1 + 0.003 * j)) for j, m in enumerate((r + 12, r + 15, r + 19, r + 24)))
        env = np.minimum(1, tt / 0.6) * np.minimum(1, (bar - tt) / 0.6)
        _place(pad, ch * env, t0)
        for b, g in ((0, 1.0), (1.5, 0.5), (2, 0.8), (3.5, 0.4)):
            l2 = int(SR * 0.5)
            t2 = np.arange(l2) / SR
            hit = np.sin(2 * np.pi * (60 - 20 * t2) * t2) * np.exp(-t2 * 7) * g
            _place(drum, hit, t0 + b * beat)
        if (k // 4) % 2 == 1 or k % 4 >= 2:
            for i in range(2):
                m = mel[(k * 2 + i) % len(mel)]
                dur = beat * 2
                t3 = np.arange(int(SR * dur)) / SR
                f = _midi(m) * (1 + 0.008 * np.sin(2 * np.pi * 5 * t3) * np.minimum(1, t3 * 2))
                ph = 2 * np.pi * np.cumsum(f) / SR
                saw = sum(np.sin(ph * h) / h for h in range(1, 10))
                env3 = np.minimum(1, t3 / 0.15) * np.minimum(1, (dur - t3) / 0.2)
                _place(fid, _lowpass(saw * env3, 1800.0), t0 + i * dur)
        k += 1

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.09 * norm(drum) + 0.03 * norm(drone) + 0.035 * norm(pad) + 0.055 * norm(fid)
    return out[: int(SR * d)]


def jiga_pirata(d, bpm=126):
    """Jiga marinera en 6/8 (re menor): violín, acordeón, contrabajo y bombo (cap. piratas)."""
    beat = 60 / bpm / 2                                     # corchea
    bar = beat * 6
    mel = [62, 65, 69, 67, 65, 64, 62, 64, 65, 64, 62, 61, 62, 65, 69, 74, 72, 70, 69, 67, 65, 64, 62, 62]
    prog = [(50, (62, 65, 69)), (48, (60, 64, 67)), (46, (58, 62, 65)), (45, (57, 61, 64))]
    n = int(SR * d) + SR * 2
    fid, acc, bass, drum = (np.zeros(n) for _ in range(4))
    k = 0
    while k * bar < d:
        t0 = k * bar
        root, ch = prog[k % len(prog)]
        _place(bass, _pluck(_midi(root - 12), 0.6, 0.3), t0)
        _place(bass, _pluck(_midi(root - 5), 0.5, 0.3) * 0.7, t0 + 3 * beat)
        ln = int(SR * bar * 0.95)
        tt = np.arange(ln) / SR
        a = sum(np.sign(np.sin(2 * np.pi * _midi(m) * tt * (1 + 0.004 * j))) for j, m in enumerate(ch))
        env = np.minimum(1, tt / 0.05) * (0.7 + 0.3 * np.abs(np.sin(np.pi * tt / (beat * 3))))
        _place(acc, _lowpass(a * env, 1600.0), t0)
        if (k // 4) % 2 == 0 or k % 2 == 0:
            for i in range(6):
                m = mel[(k * 6 + i) % len(mel)]
                dur = beat * 0.95
                t3 = np.arange(int(SR * dur)) / SR
                f = _midi(m + 12) * (1 + 0.006 * np.sin(2 * np.pi * 6 * t3))
                ph = 2 * np.pi * np.cumsum(f) / SR
                saw = sum(np.sin(ph * h) / h for h in range(1, 8))
                e3 = np.minimum(1, t3 / 0.02) * np.minimum(1, (dur - t3) / 0.03)
                _place(fid, _lowpass(saw * e3, 3000.0), t0 + i * beat)
        for b, g in ((0, 1.0), (3, 0.7)):
            l2 = int(SR * 0.35)
            t2 = np.arange(l2) / SR
            _place(drum, np.sin(2 * np.pi * (65 - 25 * t2) * t2) * np.exp(-t2 * 10) * g, t0 + b * beat)
        k += 1

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.06 * norm(fid) + 0.035 * norm(acc) + 0.07 * norm(bass) + 0.07 * norm(drum)
    return out[: int(SR * d)]


def tribal_hielo(d, bpm=104):
    """Tambores tribales, maraca de semillas, bordón grave y flauta de hueso pentatónica (cap. prehistoria)."""
    beat = 60 / bpm
    bar = beat * 4
    mel = [69, 72, 74, 76, 74, 72, 69, None, 76, 79, 76, 74, 72, 74, 69, None,
           64, 67, 69, 72, 69, 67, 64, None, 69, 72, 74, 72, 69, 67, 69, None]
    n = int(SR * d) + SR * 2
    flute, drone, toms, shak = (np.zeros(n) for _ in range(4))
    rng = np.random.default_rng(8)
    k = 0
    while k * bar < d:
        t0 = k * bar
        if k % 2 == 0:                                          # bordón (quinta grave)
            ln = int(SR * bar * 2)
            tt = np.arange(ln) / SR
            dr = sum(np.sin(2 * np.pi * _midi(m) * tt * (1 + 0.003 * j)) for j, m in enumerate((45, 52)))
            env = np.minimum(1, tt / 0.6) * np.minimum(1, (bar * 2 - tt) / 0.6)
            _place(drone, dr * env, t0)
        for b, g, f0 in ((0, 1.0, 90), (1.5, 0.6, 130), (2, 0.85, 90), (3, 0.5, 160), (3.5, 0.55, 130)):
            l2 = int(SR * 0.4)
            t2 = np.arange(l2) / SR
            _place(toms, np.sin(2 * np.pi * (f0 - 40 * t2) * t2) * np.exp(-t2 * 9) * g, t0 + b * beat)
        for i in range(8):                                      # maraca de semillas
            l3 = int(SR * 0.06)
            nz = rng.standard_normal(l3) * np.exp(-np.arange(l3) / SR * 60) * (1.0 if i % 2 else 0.5)
            _place(shak, _lowpass(nz, 6000.0) - _lowpass(nz, 2500.0), t0 + i * beat / 2)
        if (k // 4) % 2 == 1 or k % 4 < 2:                      # flauta de hueso (con aire)
            for i in range(8):
                m = mel[(k * 8 + i) % len(mel)]
                if m is None:
                    continue
                dur = beat * 0.48
                t4 = np.arange(int(SR * dur)) / SR
                f = _midi(m + 12) * (1 + 0.008 * np.sin(2 * np.pi * 5 * t4))
                ph = 2 * np.pi * np.cumsum(f) / SR
                tone = np.sin(ph) + 0.15 * np.sin(2 * ph)
                air = _lowpass(rng.standard_normal(len(t4)), 3000.0) * 0.25
                e4 = np.minimum(1, t4 / 0.03) * np.minimum(1, (dur - t4) / 0.05)
                _place(flute, (tone + air) * e4, t0 + i * beat / 2)
        k += 1

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.055 * norm(flute) + 0.03 * norm(drone) + 0.08 * norm(toms) + 0.025 * norm(shak)
    return out[: int(SR * d)]


def lofi_insomnio(d, bpm=82):
    """Lo-fi nocturno: piano eléctrico con acordes de séptima, bombo y caja suaves, crujido de vinilo y
    una campanita de despertador lejana (serie «¿Qué pasaría si…?»)."""
    beat = 60 / bpm
    bar = beat * 4
    prog = [(57, (60, 64, 67, 71)), (53, (57, 60, 64, 67)), (55, (59, 62, 65, 69)), (52, (55, 59, 62, 66))]
    mel = [76, None, 74, 72, None, 71, 72, None, 74, None, 76, 79, None, 76, 74, None]
    n = int(SR * d) + SR * 2
    keys, bass, drums, vinyl, mel_t = (np.zeros(n) for _ in range(5))
    rng = np.random.default_rng(3)
    k = 0
    while k * bar < d:
        t0 = k * bar
        root, ch = prog[k % len(prog)]
        for hit in (0, 2.5):
            ln = int(SR * beat * 1.4)
            tt = np.arange(ln) / SR
            a = sum(np.sin(2 * np.pi * _midi(m) * tt) * (1 + 0.3 * np.sin(2 * np.pi * 4.5 * tt)) for m in ch)
            env = np.minimum(1, tt / 0.01) * np.exp(-tt * 1.6)
            _place(keys, _lowpass(a * env, 2200.0), t0 + hit * beat + 0.02 * (k % 2))
        _place(bass, _pluck(_midi(root - 12), 1.2, 0.2), t0)
        _place(bass, _pluck(_midi(root - 12), 0.8, 0.2) * 0.7, t0 + 2.5 * beat)
        for b in (0, 2.5):                                    # bombo
            l2 = int(SR * 0.3); t2 = np.arange(l2) / SR
            _place(drums, np.sin(2 * np.pi * (70 - 30 * t2) * t2) * np.exp(-t2 * 12), t0 + b * beat)
        for b in (1, 3):                                      # caja suave
            l3 = int(SR * 0.2)
            nz = rng.standard_normal(l3) * np.exp(-np.arange(l3) / SR * 25) * 0.5
            _place(drums, _lowpass(nz, 3500.0), t0 + b * beat + 0.015)
        for i in range(8):                                    # charles con swing
            l4 = int(SR * 0.04)
            nz = rng.standard_normal(l4) * np.exp(-np.arange(l4) / SR * 90) * (0.18 if i % 2 else 0.28)
            _place(drums, nz - _lowpass(nz, 6000.0), t0 + (i * 0.5 + (0.08 if i % 2 else 0)) * beat)
        if (k // 4) % 2 == 1:                                 # melodía de campanita
            for i in range(16):
                m = mel[(k * 16 + i) % len(mel)]
                if m is None or i % 2:
                    continue
                _place(mel_t, _bell(_midi(m + 12), 0.9), t0 + i * beat / 4)
        k += 1
    crack = rng.standard_normal(n) * 0.02
    for _ in range(int(d * 6)):
        p0 = rng.integers(0, n - 200)
        crack[p0:p0 + 30] += rng.standard_normal(30) * 0.6
    vinyl += _lowpass(crack, 5000.0)

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.05 * norm(keys) + 0.06 * norm(bass) + 0.06 * norm(drums) + 0.012 * norm(vinyl) + 0.025 * norm(mel_t)
    return out[: int(SR * d)]


def polka_asco(d, bpm=120, limpia=False):
    """Polka cómica: tuba oom-pah, clarinete pícaro, caja y un «plof» de trombón de vez en cuando
    (serie «Los trabajos más asquerosos de la historia»)."""
    beat = 60 / bpm
    bar = beat * 2
    prog = [(43, (59, 62, 67)), (38, (57, 60, 66)), (38, (57, 60, 66)), (43, (59, 62, 67)),
            (48, (60, 64, 67)), (43, (59, 62, 67)), (38, (57, 60, 66)), (43, (55, 59, 62))]
    mel = [67, 71, 74, 71, 72, 69, 66, 69, 67, 69, 71, 72, 74, None, 74, 76,
           76, 74, 72, 71, 72, 69, 66, 62, 67, 66, 67, 69, 67, None, None, None]
    n = int(SR * d) + SR * 2
    tuba, chords, clar, drums, trom = (np.zeros(n) for _ in range(5))
    rng = np.random.default_rng(5)
    k = 0
    while k * bar < d:
        t0 = k * bar
        root, ch = prog[k % len(prog)]
        for b, m in ((0, root - 12), (1, root - 5)):           # oom… pah
            ln = int(SR * beat * 0.8); tt = np.arange(ln) / SR
            f = _midi(m)
            x = sum(np.sin(2 * np.pi * f * h * tt) / h ** 1.3 for h in range(1, 6))
            _place(tuba, x * np.minimum(1, tt / 0.02) * np.exp(-tt * 3.5), t0 + b * beat)
        for b in (0.5, 1.5):                                  # acordes «pah»
            ln = int(SR * beat * 0.35); tt = np.arange(ln) / SR
            x = sum(np.sign(np.sin(2 * np.pi * _midi(m) * tt)) for m in ch)
            _place(chords, _lowpass(x * np.exp(-tt * 12), 2500.0), t0 + b * beat)
            l3 = int(SR * 0.12)
            nz = rng.standard_normal(l3) * np.exp(-np.arange(l3) / SR * 30)
            if limpia:                                    # caja tonal (sin ruido blanco), para mezclas con voz
                tq = np.arange(l3) / SR; nz = (np.sin(2 * np.pi * 380 * tq) + 0.4 * np.sin(2 * np.pi * 620 * tq)) * np.exp(-tq * 45)
            _place(drums, (nz if limpia else _lowpass(nz, 4000.0)) * 0.6, t0 + b * beat)
        l2 = int(SR * 0.25); t2 = np.arange(l2) / SR
        _place(drums, np.sin(2 * np.pi * (80 - 30 * t2) * t2) * np.exp(-t2 * 14), t0)
        if (k // 8) % 2 == 0:                                 # clarinete
            for i in range(4):
                m = mel[(k * 4 + i) % len(mel)]
                if m is None:
                    continue
                dur = beat * 0.45
                t4 = np.arange(int(SR * dur)) / SR
                f = _midi(m) * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t4))
                ph = 2 * np.pi * np.cumsum(f) / SR
                x = np.sin(ph) + 0.45 * np.sin(3 * ph) + 0.2 * np.sin(5 * ph)
                e4 = np.minimum(1, t4 / 0.015) * np.minimum(1, (dur - t4) / 0.03)
                _place(clar, _lowpass(x * e4, 3500.0), t0 + i * beat / 2)
        if k % 16 == 15:                                      # «plof» de trombón descendente
            ln = int(SR * 0.9); tt = np.arange(ln) / SR
            f = _midi(50) * (1 - 0.35 * tt / 0.9)
            ph = 2 * np.pi * np.cumsum(f) / SR
            x = sum(np.sin(ph * h) / h for h in range(1, 7))
            _place(trom, x * np.minimum(1, tt / 0.03) * np.minimum(1, (0.9 - tt) / 0.2), t0)
        k += 1

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.065 * norm(tuba) + 0.025 * norm(chords) + 0.05 * norm(clar) + 0.05 * norm(drums) + 0.05 * norm(trom)
    return out[: int(SR * d)]


def vals_titanic(d, bpm=138):
    """Vals eduardiano de orquesta de barco: violín, piano en «um-pa-pa» y contrabajo; agridulce (cap. Titanic)."""
    beat = 60 / bpm
    bar = beat * 3
    prog = [(50, (62, 66, 69)), (45, (61, 64, 69)), (47, (62, 66, 71)), (43, (62, 67, 71)),
            (50, (62, 66, 69)), (42, (61, 66, 69)), (43, (59, 62, 67)), (45, (61, 64, 67))]
    mel = [74, 76, 78, 76, 74, 73, 71, 73, 74, 69, None, 69, 71, 73, 74, 76, 78, 81,
           79, 78, 76, 74, 73, 71, 74, 73, 71, 69, None, None]
    n = int(SR * d) + SR * 2
    vio, piano, bass = (np.zeros(n) for _ in range(3))
    k = 0
    while k * bar < d:
        t0 = k * bar
        root, ch = prog[k % len(prog)]
        _place(bass, _pluck(_midi(root - 12), 0.9, 0.35), t0)
        for b in (1, 2):
            for m in ch:
                _place(piano, _pluck(_midi(m), 0.5, 0.6) * 0.5, t0 + b * beat)
        for i in range(3):
            m = mel[(k * 3 + i) % len(mel)]
            if m is None:
                continue
            dur = beat * 0.98
            tt = np.arange(int(SR * dur)) / SR
            f = _midi(m) * (1 + 0.007 * np.sin(2 * np.pi * 5.5 * tt) * np.minimum(1, tt / 0.15))
            ph = 2 * np.pi * np.cumsum(f) / SR
            saw = sum(np.sin(ph * h) / h for h in range(1, 9))
            env = np.minimum(1, tt / 0.06) * np.minimum(1, (dur - tt) / 0.05)
            _place(vio, _lowpass(saw * env, 3200.0), t0 + i * beat)
        k += 1

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.055 * norm(vio) + 0.04 * norm(piano) + 0.06 * norm(bass)
    return out[: int(SR * d)]


def minueto_moda(d, bpm=126):
    """Minueto barroco de pasarela: clavecín punteado, fagot pícaro y pandereta suave (rankings de modas)."""
    beat = 60 / bpm
    bar = beat * 3
    prog = [(43, (67, 71, 74)), (48, (64, 67, 72)), (50, (66, 69, 74)), (43, (67, 71, 74)),
            (40, (64, 67, 71)), (45, (64, 69, 72)), (50, (66, 69, 72)), (43, (62, 67, 71))]
    mel = [79, 78, 79, 76, 74, 72, 74, 76, 78, 79, 81, 79, 83, 81, 79, 78, 76, 78, 79, 74, 71, 72, 74, 76]
    n = int(SR * d) + SR * 2
    harp, fag, tamb = (np.zeros(n) for _ in range(3))
    rng = np.random.default_rng(12)
    k = 0
    while k * bar < d:
        t0 = k * bar
        root, ch = prog[k % len(prog)]
        for i in range(3):
            m = mel[(k * 3 + i) % len(mel)]
            _place(harp, _pluck(_midi(m), 0.4, 0.9), t0 + i * beat)
            _place(harp, _pluck(_midi(ch[i % 3]), 0.3, 0.8) * 0.45, t0 + i * beat + beat / 2)
        ln = int(SR * bar * 0.9); tt = np.arange(ln) / SR
        f = _midi(root - 12) * (1 + 0.003 * np.sin(2 * np.pi * 5 * tt))
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = sum(np.sin(ph * h) * (0.8 ** h) for h in range(1, 7))
        _place(fag, _lowpass(x * np.minimum(1, tt / 0.05) * np.exp(-tt * 1.2), 1500.0), t0)
        l3 = int(SR * 0.08)
        nz = rng.standard_normal(l3) * np.exp(-np.arange(l3) / SR * 40)
        _place(tamb, nz - _lowpass(nz, 5000.0), t0)
        k += 1

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.07 * norm(harp) + 0.05 * norm(fag) + 0.025 * norm(tamb)
    return out[: int(SR * d)]


def arena_egipto(d, bpm=100):
    """Ambiente egipcio: laúd (oud) en escala hijaz, darbuka «dum-tek» y dron grave del Nilo."""
    beat = 60 / bpm
    bar = beat * 4
    # escala hijaz sobre Re: Re Mib Fa# Sol La Sib Do Re
    sc = [62, 63, 66, 67, 69, 70, 72, 74]
    mel = [0, 1, 2, 1, 3, 2, 1, 0, 4, 5, 4, 3, 2, 3, 1, 0, 2, 3, 4, 6, 7, 6, 4, 3, 2, 1, 2, 0]
    n = int(SR * d) + SR * 2
    oud, drum, dron = (np.zeros(n) for _ in range(3))
    rng = np.random.default_rng(21)
    i = 0
    t = 0.0
    while t < d:
        m = sc[mel[i % len(mel)]]
        dur = beat / 2 if i % 4 in (1, 2) else beat
        _place(oud, _pluck(_midi(m), 0.5, 0.75), t)
        if i % 8 == 0:
            _place(oud, _pluck(_midi(m - 12), 0.7, 0.6) * 0.5, t)
        t += dur
        i += 1
    k = 0
    pat = [("dum", 0), ("tek", 1), ("tek", 1.5), ("dum", 2), ("tek", 3), ("ka", 3.5)]
    while k * bar < d:
        for kind, pos in pat:
            t0 = k * bar + pos * beat
            if kind == "dum":
                ln = int(SR * 0.3); tt = np.arange(ln) / SR
                f = 70 + 60 * np.exp(-tt * 30)
                _place(drum, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9), t0)
            else:
                ln = int(SR * 0.07); tt = np.arange(ln) / SR
                nz = rng.standard_normal(ln)
                x = (nz - _lowpass(nz, 2500.0)) * np.exp(-tt * 55) * (0.7 if kind == "tek" else 0.45)
                x += 0.4 * np.sin(2 * np.pi * 900 * tt) * np.exp(-tt * 60)
                _place(drum, x, t0)
        k += 1
    tt = np.arange(n) / SR
    dron = (np.sin(2 * np.pi * _midi(38) * tt) + 0.5 * np.sin(2 * np.pi * _midi(45) * tt)) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.1 * tt))

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.07 * norm(oud) + 0.05 * norm(drum) + 0.025 * norm(dron)
    return out[: int(SR * d)]


def ragtime_inventos(d, bpm=112):
    """Ragtime de inventor chiflado: piano «stride» (bajo-acorde), melodía sincopada y bloque de madera."""
    beat = 60 / bpm
    bar = beat * 4
    prog = [(48, (64, 67, 72)), (53, (65, 69, 72)), (55, (62, 67, 71)), (48, (64, 67, 72)),
            (45, (64, 69, 72)), (50, (65, 69, 74)), (55, (65, 67, 71)), (48, (64, 67, 72))]
    mel = [(0, 76), (0.75, 79), (1.5, 81), (2, 79), (2.75, 76), (3.5, 74),
           (4, 72), (4.75, 74), (5.5, 76), (6, 79), (6.75, 84), (7.5, 81)]
    n = int(SR * d) + SR * 2
    pno, blk = np.zeros(n), np.zeros(n)
    rng = np.random.default_rng(14)
    k = 0
    while k * bar < d:
        t0 = k * bar
        root, ch = prog[k % len(prog)]
        for b in range(4):
            if b % 2 == 0:
                _place(pno, _pluck(_midi(root - (0 if b == 0 else 5)), 0.5, 0.55) * 0.9, t0 + b * beat)
            else:
                for m in ch:
                    _place(pno, _pluck(_midi(m - 12), 0.3, 0.7) * 0.35, t0 + b * beat)
        if k % 2 == 0:
            for pos, m in mel:
                tt = t0 + pos * beat / 2 + (0 if k % 4 == 0 else bar * 0)
                _place(pno, _pluck(_midi(m + (0 if k % 4 == 0 else -2)), 0.35, 0.9) * 0.55, tt)
        else:
            for i, pos in enumerate((0, 0.75, 1.5, 2.5, 3.0)):
                _place(pno, _pluck(_midi(ch[i % 3] + 12), 0.3, 0.9) * 0.4, t0 + pos * beat)
        for b in (1, 3):
            ln = int(SR * 0.05); tt = np.arange(ln) / SR
            _place(blk, np.sin(2 * np.pi * 1300 * tt) * np.exp(-tt * 70) + 0.2 * rng.standard_normal(ln) * np.exp(-tt * 90), t0 + b * beat)
        k += 1

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.09 * norm(pno) + 0.025 * norm(blk)
    return out[: int(SR * d)]


def western_banjo(d, bpm=104):
    """Western de caravana: banjo punteado, armónica, contrabajo «um-pa» y trote de cascos (clip-clop)."""
    beat = 60 / bpm
    bar = beat * 4
    prog = [(43, (67, 71, 74)), (43, (67, 71, 74)), (48, (64, 67, 72)), (43, (67, 71, 74)),
            (50, (66, 69, 74)), (48, (64, 67, 72)), (50, (66, 69, 74)), (43, (67, 71, 74))]
    mel = [74, 76, 79, 76, 74, 71, 74, None, 72, 71, 69, 67, 69, 71, 67, None]
    n = int(SR * d) + SR * 2
    bjo, harm, bass, hoof = (np.zeros(n) for _ in range(4))
    rng = np.random.default_rng(31)
    k = 0
    while k * bar < d:
        t0 = k * bar
        root, ch = prog[k % len(prog)]
        for i in range(8):                                   # banjo: arpegio en corcheas
            m = ch[(i * 2 + (i // 3)) % 3] + (12 if i % 4 == 3 else 0)
            _place(bjo, _pluck(_midi(m), 0.25, 0.95) * (0.9 if i % 2 == 0 else 0.6), t0 + i * beat / 2)
        for b in range(4):
            _place(bass, _pluck(_midi(root - 12 + (7 if b % 2 else 0)), 0.4, 0.4), t0 + b * beat)
        if k % 2 == 1:                                       # armónica: notas largas con vibrato
            for i in range(4):
                m = mel[(k * 4 + i) % len(mel)]
                if m is None:
                    continue
                ln = int(SR * beat * 0.95); tt = np.arange(ln) / SR
                f = _midi(m) * (1 + 0.012 * np.sin(2 * np.pi * 5.5 * tt))
                ph = 2 * np.pi * np.cumsum(f) / SR
                x = np.sign(np.sin(ph)) * 0.4 + np.sin(ph * 2) * 0.3
                x = _lowpass(x, 2200.0) * np.minimum(1, tt / 0.04) * np.exp(-tt * 1.5)
                _place(harm, x, t0 + i * beat)
        for b in range(8):                                   # cascos
            ln = int(SR * 0.05); tt = np.arange(ln) / SR
            c = np.sin(2 * np.pi * (700 if b % 2 else 500) * tt) * np.exp(-tt * 80) + 0.3 * rng.standard_normal(ln) * np.exp(-tt * 120)
            _place(hoof, c, t0 + b * beat / 2 + (0.04 if b % 2 else 0))
        k += 1

    def norm(x):
        return x / (np.abs(x).max() + 1e-9)
    out = 0.07 * norm(bjo) + 0.045 * norm(harm) + 0.05 * norm(bass) + 0.02 * norm(hoof)
    return out[: int(SR * d)]


def feria_pifano(d, bpm=112):
    """Pífano y tambor de feria del s. XVIII (2/4, re mayor): pífano con aire, caja con redobles, bombo y bajo de zanfona."""
    beat = 60 / bpm
    mel = [74, 76, 78, 79, 81, 79, 78, 76, 74, 78, 81, 86, 85, 83, 81, 79, 78, 79, 81, 78, 76, 74, 73, 74,
           81, 83, 81, 79, 78, 76, 78, 74]
    n = int(SR * d) + SR * 2
    fif, cj, bo, zf = (np.zeros(n) for _ in range(4))
    rng = np.random.default_rng(4)
    k = 0
    while k * beat / 2 < d:                                   # corcheas
        t0 = k * beat / 2
        m = mel[k % len(mel)]; dur = beat / 2 * (0.9 if k % 4 != 3 else 0.6)
        tt = np.arange(int(SR * dur)) / SR
        f = _midi(m) * (1 + 0.005 * np.sin(2 * np.pi * 5.5 * tt))
        ph = 2 * np.pi * np.cumsum(f) / SR
        tono = np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.06 * np.sin(3 * ph)
        env = np.minimum(1, tt / 0.015) * np.minimum(1, (dur - tt) / 0.03)
        _place(fif, tono * env * 0.5, t0)
        if k % 2 == 0:                                        # caja en cada negra
            L = int(SR * 0.09); tc = np.arange(L) / SR
            _place(cj, (np.sin(2 * np.pi * 410 * tc) + 0.5 * np.sin(2 * np.pi * 690 * tc)) * np.exp(-tc * 45) * 0.45, t0)
        if k % 8 == 6:                                        # redoble antes del compás
            for r in range(6):
                L = int(SR * 0.05); tc = np.arange(L) / SR
                _place(cj, np.sin(2 * np.pi * (430 + r * 12) * tc) * np.exp(-tc * 70) * (0.2 + r * 0.04), t0 + r * beat / 12)
        if k % 4 == 0:                                        # bombo
            L = int(SR * 0.3); tb = np.arange(L) / SR
            _place(bo, np.sin(2 * np.pi * (70 - 30 * tb) * tb) * np.exp(-tb * 9), t0)
        if k % 8 == 0:                                        # bordón de zanfona
            L = int(SR * beat * 4); tz = np.arange(L) / SR
            zz = np.sign(np.sin(2 * np.pi * _midi(50) * tz)) + 0.5 * np.sign(np.sin(2 * np.pi * _midi(57) * tz))
            _place(zf, _lowpass(zz, 900.0) * 0.12 * np.minimum(1, tz / 0.1), t0)
        k += 1
    out = fif * 0.5 + cj * 0.35 + bo * 0.5 + zf
    return (out / (np.abs(out).max() + 1e-9))[: int(SR * d)] * 0.8


MUSICAS = {"caja_musica": music_box, "vals_oscuro": vals_oscuro, "swing_jugueteria": swing_jugueteria,
           "danza_medieval": danza_medieval, "marcha_romana": marcha_romana, "saga_nordica": saga_nordica,
           "jiga_pirata": jiga_pirata, "tribal_hielo": tribal_hielo, "lofi_insomnio": lofi_insomnio, "polka_asco": polka_asco, "vals_titanic": vals_titanic, "minueto_moda": minueto_moda, "arena_egipto": arena_egipto, "ragtime_inventos": ragtime_inventos, "western_banjo": western_banjo, "feria_pifano": feria_pifano, "polka_limpia": lambda d: polka_asco(d, limpia=True)}


def music(style, d):
    return MUSICAS.get(style, music_box)(d)
