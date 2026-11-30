"""Sincronía labial: convierte el audio de la voz en apertura de boca por
fotograma y detecta las pausas (para cambiar de gesto entre frases)."""
from __future__ import annotations

import subprocess

import numpy as np

SR = 16000


def load_mono(path: str) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR),
                          "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


def mouth_track(path: str, fps: int = 30) -> np.ndarray:
    """Apertura de boca 0..1 por fotograma, con ataque rápido y cierre suave."""
    a = load_mono(path)
    hop = SR // fps
    n = len(a) // hop + 1
    rms = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n)])
    db = 20 * np.log10(rms + 1e-6)
    lo, hi = np.percentile(db, 20), np.percentile(db, 97)
    v = np.clip((db - lo - 4) / max(1e-3, hi - lo - 4), 0, 1)
    out = np.zeros_like(v)
    cur = 0.0
    for i, x in enumerate(v):
        cur = cur + (x - cur) * (0.75 if x > cur else 0.35)
        out[i] = cur
    return out


def pauses(track: np.ndarray, fps: int = 30, min_len: float = 0.28, thr: float = 0.06):
    """Lista de (inicio, fin) en segundos donde la voz calla."""
    res, start = [], None
    for i, x in enumerate(track):
        if x < thr and start is None:
            start = i
        elif x >= thr and start is not None:
            if (i - start) / fps >= min_len:
                res.append((start / fps, i / fps))
            start = None
    return res


def split_sentences(text: str):
    import re
    parts = re.split(r'(?<=[.!?…])\s+|(?<=\.\.\.)\s+|(?<=:)\s+', text.replace("\n", " "))
    return [p.strip() for p in parts if p.strip()]


def align(text: str, track: np.ndarray, fps: int = 30):
    """Tiempo (inicio, fin, frase) de cada frase: reparte el habla según la
    longitud del texto y ajusta cada corte a la pausa real más cercana."""
    sents = split_sentences(text)
    ps = pauses(track, fps, min_len=0.15, thr=0.08)
    voiced_start = next((i for i, x in enumerate(track) if x > 0.08), 0) / fps
    end = len(track) / fps
    lens = np.array([len(s) + 6 for s in sents], dtype=float)
    cum = np.cumsum(lens) / lens.sum()
    out, t_prev = [], voiced_start
    used = set()
    for i, s in enumerate(sents):
        if i == len(sents) - 1:
            out.append((t_prev, end, s))
            break
        guess = voiced_start + cum[i] * (end - voiced_start)
        cands = [(abs((a + b) / 2 - guess), k, a, b) for k, (a, b) in enumerate(ps)
                 if k not in used and a > t_prev + 0.3]
        if cands and min(cands)[0] < 2.5:
            _, k, a, b = min(cands)
            used.add(k)
            out.append((t_prev, a, s))
            t_prev = b
        else:
            out.append((t_prev, guess, s))
            t_prev = guess
    return out
