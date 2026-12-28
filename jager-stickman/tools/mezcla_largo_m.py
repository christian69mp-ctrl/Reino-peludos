"""Banda sonora y montaje final del piloto M («Los 10 tratamientos médicos más asquerosos de la historia»), motor 3D.

Para cada bloque bNN (metadatos en salida/largo_M/meta.json, volcados con tools/meta_largo_m.js):
  - VOZ grabada (salida/voz_M) con los mismos huecos de silencio que la imagen (remates);
  - MÚSICA: un tema por capítulo que se calla en cada hueco (remate) y en la tarjeta, con ducking bajo la voz;
  - EFECTOS ligados a la imagen: golpe en cada rótulo, aire en la mitad de los cortes, tarjeta, flash, congelados,
    foley por palabra clave. Regla de variedad: ningún sonido se repite (mismo id) antes de 90 s ni más de 3 veces en el vídeo;
    6 familias; regla anti-ruido (efectos ruidosos ≤ 0,8 s, filtrados y sin encadenar; sin cama de ruido continuo).
Después une los vídeos, añade el rótulo final de créditos (4 s), normaliza a −14 LUFS y comprueba el ruido.

Uso (desde jager-stickman/): python3 tools/mezcla_largo_m.py [mezcla|final|todo]
"""
import glob, json, os, subprocess, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from jager import audio as A
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SR = A.SR
DIR = os.environ.get("DIR_M", "salida/largo_M")   # DIR_M=salida/largo_M_ss → versión sin subtítulos grabados
KEN = "motor3d_real/assets/kenney"
META = json.load(open("salida/largo_M/meta.json"))
VOZ = {"00": "b00_gancho", "01": "b01_n10", "02": "b02_n09", "03": "b03_n08", "04": "b04_n07", "05": "b05_n06", "06": "b06_n05",
       "07": "b07_n04", "08": "b08_n03", "09": "b09_n02", "10": "b10_n01", "11": "b11_cierre"}
TEMA = {"00": "polka_limpia", "01": "saga_nordica", "02": "jiga_pirata", "03": "marcha_romana", "04": "arena_egipto", "05": "polka_asco",
        "06": "caja_musica", "07": "ragtime_inventos", "08": "feria_pifano", "09": "minueto_moda", "10": "vals_oscuro", "11": "polka_limpia"}
AIRE, AGUA, OBJ, IMP, UI, COM = "aire", "agua", "objetos/foley", "impactos", "interfaz", "cómicos"

_KCACHE = {}
def k(nombre):
    if nombre not in _KCACHE:
        p = glob.glob(f"{KEN}/**/{nombre}.ogg", recursive=True)[0]; _KCACHE[nombre] = A.load(p)
    return _KCACHE[nombre]


def lista(pat):
    return sorted(os.path.basename(p)[:-4] for p in glob.glob(f"{KEN}/**/{pat}.ogg", recursive=True))


# reservas de sonidos de Kenney por uso (cada archivo se gasta como mucho una vez: así nunca se repite)
POOL = {
    "rot_am": lista("confirmation_*") + lista("select_*") + lista("pluck_*") + lista("maximize_*") + lista("question_*") + lista("open_*") + lista("switch_*"),
    "rot_rojo": lista("impactPunch_heavy_*") + lista("impactBell_heavy_*") + lista("impactMetal_heavy_*") + lista("impactPlate_heavy_*") + lista("impactWood_heavy_*"),
    "rot": lista("impactSoft_medium_*") + lista("impactPunch_medium_*") + lista("impactPlate_light_*") + lista("impactWood_light_*") + lista("impactGeneric_light_*")
           + lista("impactTin_medium_*") + lista("impactPlank_medium_*") + lista("impactPlate_medium_*") + lista("impactMetal_light_*") + lista("impactSoft_heavy_*")
           + lista("impactWood_medium_*") + lista("impactMetal_medium_*") + lista("impactGlass_light_*") + lista("impactMining_*"),
    "corte_ui": lista("minimize_*") + lista("back_*") + lista("close_*") + lista("click_*") + lista("drop_*") + lista("tick_*") + lista("scroll_*"),
    "glitch": lista("glitch_*") + lista("error_*"),
    "scratch": lista("scratch_*"),
    "monedas": ["handleCoins", "handleCoins2"] + lista("chips-handle-*") + lista("chips-stack-*") + lista("chips-collide-*") + lista("chip-lay-*"),
    "papel": ["bookOpen", "bookClose", "bookFlip1", "bookFlip2", "bookFlip3", "bookPlace1", "bookPlace2", "bookPlace3"] + lista("card-slide-*") + lista("card-place-*") + lista("cards-pack-*") + lista("card-fan-*") + lista("card-shove-*"),
    "tela": ["cloth1", "cloth2", "cloth3", "cloth4", "clothBelt", "clothBelt2", "beltHandle1", "beltHandle2", "handleSmallLeather", "handleSmallLeather2", "dropLeather"],
    "metal": ["metalClick", "metalLatch", "metalPot1", "metalPot2", "metalPot3", "drawKnife1", "drawKnife2", "drawKnife3"] + lista("impactGlass_medium_*") + lista("glass_*"),
    "madera": ["creak1", "creak2", "creak3", "doorOpen_1", "doorOpen_2", "doorClose_1", "doorClose_2", "doorClose_3", "doorClose_4"] + lista("dice-*") + lista("die-throw-*"),
    "pasos": lista("footstep_wood_*") + lista("footstep_concrete_*") + lista("footstep_carpet_*") + lista("footstep_grass_*") + lista("footstep_snow_*") + lista("footstep0*"),
    "cristal": lista("impactGlass_heavy_*"),
}
FAM_POOL = {"rot_am": UI, "rot_rojo": IMP, "rot": IMP, "corte_ui": UI, "glitch": UI, "scratch": UI, "monedas": OBJ, "papel": OBJ, "tela": OBJ, "metal": OBJ,
            "madera": OBJ, "pasos": OBJ, "cristal": IMP}
USADO = defaultdict(list)   # id → [t global]


def libre(ident, tg):
    ts = USADO[ident]; return len(ts) < 3 and all(abs(tg - x) >= 90 for x in ts)


def coge(pool, tg):
    for n in POOL[pool]:
        if libre(n, tg): return n
    return None


# ---------- síntesis con parámetros propios (cada combinación es un id distinto)
def whoosh_v(i):
    rng = np.random.default_rng(500 + i); d = 0.22 + rng.random() * 0.3; up = bool(i % 2); n = int(SR * d)
    x = rng.standard_normal(n).astype(np.float32); lo, hi = 300 + rng.random() * 500, 2500 + rng.random() * 3000
    sw = np.linspace(lo, hi, n) if up else np.linspace(hi, lo, n); y = A._lowpass(x, sw) - A._lowpass(x, sw * 0.25)
    return (0.6 * y * np.sin(np.linspace(0, np.pi, n)) ** 2 / (np.abs(y).max() + 1e-9)).astype(np.float32)


def boing_v(i):
    t = np.arange(int(SR * (0.35 + 0.05 * (i % 4)))) / SR; f0 = 110 + 25 * (i % 7); f = f0 + (60 + 10 * (i % 5)) * np.sin(2 * np.pi * (7 + i % 6) * t) * np.exp(-t * 4)
    return (0.55 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5)).astype(np.float32)


def pop_v(i):
    f0 = 300 + 70 * (i % 9); return A.pop(f0=f0, f1=f0 * (2.2 + 0.2 * (i % 4)), d=0.07 + 0.01 * (i % 5)).astype(np.float32)


def gota_v(i):
    f = 1300 + 97 * (i % 11); return (A.pop(f0=f, f1=f * 0.45, d=0.07) * 0.7).astype(np.float32)


def crepita_v(i, d=0.7):
    n = int(SR * d); y = np.zeros(n, np.float32); rng = np.random.default_rng(70 + i)
    for j in rng.integers(0, n - 400, int(45 * d)):
        L = rng.integers(60, 300); y[j:j + L] += rng.standard_normal(L) * np.exp(-np.arange(L) / (L / 4)) * 0.4
    return y


def fanfarria_v(i):
    y = np.zeros(int(SR * 0.9), np.float32); base = [523, 587, 659, 698][i % 4]
    for f, t0, d in [(base, 0, 0.22), (base * 1.5, 0.25, 0.6)]:
        t = np.arange(int(SR * d)) / SR; s = sum(np.sin(2 * np.pi * f * h * t) / h for h in range(1, 7)) * A._env(len(t), 0.02, 0.15)
        y[int(t0 * SR): int(t0 * SR) + len(s)] += 0.22 * s
    return y


def grillo_v(i, d=1.6):
    t = np.arange(int(SR * d)) / SR; env = (np.sin(2 * np.pi * (3.0 + 0.3 * i) * t) > 0.55).astype(np.float32)
    return (0.11 * np.sin(2 * np.pi * (4100 + 150 * i) * t) * env * (0.5 + 0.5 * np.sin(2 * np.pi * 40 * t))).astype(np.float32)


def latido_v(i):
    y = np.zeros(int(SR * 0.9), np.float32)
    for t0, a in [(0, 1.0), (0.22, 0.7)]:
        t = np.arange(int(SR * 0.16)) / SR; s = np.sin(2 * np.pi * (52 + 4 * i) * t) * np.exp(-t * 26); y[int(t0 * SR): int(t0 * SR) + len(s)] += a * s
    return 0.9 * y


def riser_v(i, d=1.0):
    return (A.riser(d) * (0.9 - 0.05 * (i % 3))).astype(np.float32)


def boom_v(i):
    t = np.arange(int(SR * 1.3)) / SR; f = (62 + 5 * (i % 6)) * np.exp(-t * 2.5) + 36; x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
    return (0.9 * x).astype(np.float32)


def cascabel_v(i):
    y = np.zeros(int(SR * 0.6), np.float32)
    for j in range(5):
        t = np.arange(int(SR * 0.25)) / SR; f = 2400 + 180 * ((i + j) % 6); s = np.sin(2 * np.pi * f * t) * np.exp(-t * 18) * 0.25
        a = int(j * 0.07 * SR); y[a:a + len(s)] += s
    return y


def sorbo_v(i):
    t = np.arange(int(SR * 0.35)) / SR; f = 500 + 900 * t / 0.35 + 40 * np.sin(2 * np.pi * 30 * t)
    return (0.3 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.35)).astype(np.float32)


def rallador_v(i, d=0.7):
    n = int(SR * d); x = np.random.default_rng(90 + i).standard_normal(n).astype(np.float32); x = x - A._lowpass(x, 1800)
    am = (np.sin(2 * np.pi * (14 + i) * np.arange(n) / SR) > 0).astype(np.float32)
    return 0.4 * x * am / (np.abs(x).max() + 1e-6)


# ---------- foley por palabra clave (la palabra dispara el sonido justo en su inicio)
CLAVES = [
    (("sangre", "sangria", "sangrias", "hemorragias", "gotas", "agua", "pis", "orina", "liquido", "litros", "gota"), "gota"),
    (("oro", "fortuna", "marcos", "dinero", "dolares", "monedas", "caro", "precio", "precios", "compro", "comprar", "vendia", "vender"), "monedas"),
    (("libro", "libros", "lista", "receta", "papiro", "testamento", "informe", "diccionario", "traduccion", "periodico", "fuente", "archivo"), "papel"),
    (("fuego", "quemado", "tabaco", "pipa", "chimenea"), "crepita"),
    (("rey", "real", "reyes", "corona", "carlos", "faraon", "emperador"), "fanfarria"),
    (("murio", "muerte", "muerto", "muertos", "mato", "tumba", "cadaveres", "craneo"), "bong"),
    (("momia", "momias", "vendas", "toga", "ropa", "guantes"), "tela"),
    (("hospital", "medico", "medicos", "doctor", "cirujano", "cirugia", "frasco", "botella", "mercurio", "termometro", "alambique"), "metal"),
    (("caja", "barril", "tarro", "tarros", "puerta", "silla", "mesa"), "madera"),
    (("cocodrilo", "cocodrilos", "rana", "sanguijuela", "sanguijuelas", "bicho", "gato"), "boing"),
    (("corazon", "latido", "vida", "salvaba"), "latido"),
    (("chocolate", "vino", "bebiendo", "beber", "bebida", "tomaba", "tragar", "comias", "comiendo"), "sorbo"),
    (("molida", "rallar", "polvo", "destilado"), "rallador"),
    (("radio", "radiactivo", "radio-226", "brilla", "brillaba", "radiacion"), "glitch"),
]


class Bloque:
    def __init__(self, nn, t0g):
        self.nn, self.m, self.t0g = nn, META[nn], t0g
        self.d = self.m["d"]; self.n = int(self.d * SR) + 1
        self.sfx = np.zeros(self.n, np.float32); self.mus = np.zeros(self.n, np.float32); self.voz = np.zeros(self.n, np.float32)
        self.reg = []; self.ult_ruido = -9.0

    def pon(self, buf, t, sig, g=1.0):
        i = int(t * SR); j = min(self.n, i + len(sig))
        if j > i >= 0: buf[i:j] += sig[: j - i] * g

    def S(self, t, ident, fam, sig, g=1.0):
        if t < 0 or t >= self.d - 0.05: return False
        tg = self.t0g + t
        if not libre(ident, tg): return False
        sig = np.asarray(sig, np.float32)
        if planitud(sig) > 0.3:   # regla anti-ruido
            if t - self.ult_ruido < 0.6: return False
            self.ult_ruido = t; L = int(0.8 * SR)
            if len(sig) > L: sig = sig[:L].copy(); f = int(0.08 * SR); sig[-f:] *= np.linspace(1, 0, f)
            pk = np.abs(sig).max() + 1e-9; sig = paso_bajo(sig, 3500.0); sig *= pk / (np.abs(sig).max() + 1e-9); g *= 0.4
        USADO[ident].append(tg); self.reg.append((tg, t, ident, fam)); self.pon(self.sfx, t, sig, g); return True

    def K(self, t, pool, g=1.0):
        n = coge(pool, self.t0g + t)
        if n: self.S(t, n, FAM_POOL[pool], k(n), g)


_FQ = np.fft.rfftfreq(4096, 1 / SR); _B = (_FQ >= 50) & (_FQ <= 16000)
def planitud(x):
    x = np.asarray(x, np.float32); w = np.zeros(4096, np.float32); seg = x[:4096]; w[:len(seg)] = seg
    m = np.abs(np.fft.rfft(w * np.hanning(4096)))[_B] + 1e-9
    return float(np.exp(np.mean(np.log(m))) / np.mean(m))


def paso_bajo(x, fc):
    n = len(x); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    h = np.clip(1 - np.log2(np.maximum(f, 1) / fc), 0, 1) ** 2 * (f > fc) + (f <= fc); h = np.maximum(h, 1e-3)
    return np.fft.irfft(X * h, n).astype(np.float32)


CONT = defaultdict(int)
def uid(base):
    CONT[base] += 1; return CONT[base]


def mezcla_bloque(nn, t0g):
    B = Bloque(nn, t0g); m = B.m; off = m["off"]
    # --- huecos (tiempos de bloque)
    huecos = []; acc = 0.0
    for c, s in m["cortes"]:
        a = c + acc; huecos.append((a, a + s)); acc += s
    # --- voz con los huecos
    v = A.load(f"salida/voz_M/{VOZ[nn]}.mp3"); prev = 0.0; acc = 0.0
    for c, s in m["cortes"] + [[1e9, 0]]:
        craw = c - off; i0, i1 = int(prev * SR), int(min(len(v) / SR, craw) * SR)
        B.pon(B.voz, prev + off + acc, v[i0:i1]); prev = craw; acc += s
        if craw * SR >= len(v): break
    act = np.abs(B.voz) > 0.02; rms = np.sqrt(np.mean(B.voz[act] ** 2)) if act.any() else 0.1; B.voz *= 0.16 / max(rms, 1e-4)
    # --- música del capítulo: se calla en la tarjeta y en cada hueco (remate) y vuelve con golpe
    planos = m["planos"]; tarj = planos[0]["set"] == "__tarj"; t_ini = planos[0]["t1"] if tarj else 0.0
    mu = A.music(TEMA[nn], B.d - t_ini + 0.5).astype(np.float32)[: int((B.d - t_ini) * SR)]; mu /= (np.abs(mu).max() + 1e-6)
    env = np.ones(len(mu), np.float32); f = int(0.05 * SR); env[:f] = np.linspace(0, 1, f); env[-int(0.6 * SR):] *= np.linspace(1, 0, int(0.6 * SR))
    for a, b in huecos:
        i, j = int((a - t_ini - 0.03) * SR), int((b - t_ini) * SR)
        if j > 0: env[max(0, i):max(0, j)] = 0
    B.pon(B.mus, t_ini, mu * env)
    # --- tarjeta: golpe + subida
    if tarj:
        B.S(0.0, f"boom_tarjeta_{nn}", IMP, boom_v(int(nn)), 0.7); B.K(0.02, "rot_rojo", 0.8)
        B.S(0.05, f"whoosh_tarjeta_{nn}", AIRE, whoosh_v(100 + int(nn)), 0.6)
        B.S(max(0.0, t_ini - 1.0), f"riser_entrada_{nn}", AIRE, riser_v(int(nn), 0.9), 0.35)
    # --- cortes: aire en la mitad de los cortes secos; flash = glitch; congelado = scratch
    for i, p in enumerate(planos[1:], 1):
        if p["flash"]: B.K(p["t0"], "glitch", 0.6)
        elif i % 2 == 0: B.S(p["t0"] - 0.08, f"whoosh_{uid('w')}", AIRE, whoosh_v(uid('wv')), 0.45)
        elif i % 4 == 1: B.K(p["t0"], "corte_ui", 0.5)
        if p["congela"]: B.K(p["congela"][0], "scratch", 0.7)
    # --- rótulos: golpe según estilo
    for p in planos:
        r = p["rot"]
        if not r: continue
        pool = "rot_am" if r[3] == "am" else "rot_rojo" if r[3] == "rojo" else "rot"
        B.K(r[1], pool, 0.75 if pool != "rot_am" else 0.55)
    # --- remates: boing o pop al empezar cada hueco
    for j, (a, b) in enumerate(huecos):
        if j % 2 == 0: B.S(a + 0.05, f"boing_{uid('b')}", COM, boing_v(uid('bv')), 0.6)
        else: B.S(a + 0.05, f"pop_{uid('p')}", COM, pop_v(uid('pv')), 0.7)
    # --- foley por palabra clave (máx. 4 por bloque y sonido)
    usos = defaultdict(int)
    norm = lambda s: s.lower().translate(str.maketrans("áéíóúüñ", "aeiouun")).strip("¿?¡!.,:;«»…\"'()")
    for w, a, b in m["palabras"]:
        x = norm(w)
        for pals, tipo in CLAVES:
            if x in pals and usos[tipo] < 4:
                usos[tipo] += 1; u = uid(tipo)
                if tipo == "gota":
                    for q in range(3): B.S(a + q * 0.14, f"gota_{uid('g')}", AGUA, gota_v(uid('gv')), 0.5)
                elif tipo in ("monedas", "papel", "tela", "metal", "madera"): B.K(a, tipo, 0.6)
                elif tipo == "crepita": B.S(a, f"crepita_{u}", OBJ, crepita_v(u), 0.5)
                elif tipo == "fanfarria": B.S(a, f"fanfarria_{u}", COM, fanfarria_v(u), 0.7)
                elif tipo == "bong": B.K(a, "cristal", 0.5)
                elif tipo == "boing": B.S(a, f"cascabel_{u}", COM, cascabel_v(u), 0.6)
                elif tipo == "latido": B.S(a, f"latido_{u}", COM, latido_v(u), 0.8)
                elif tipo == "sorbo": B.S(a, f"sorbo_{u}", COM, sorbo_v(u), 0.7)
                elif tipo == "rallador": B.S(a, f"rallador_{u}", OBJ, rallador_v(u), 0.6)
                elif tipo == "glitch": B.K(a, "glitch", 0.5)
                break
    # --- ambiente puntual: grillos tras el «…suave» del gancho y pasos en algunos planos andando
    if nn == "00": B.S(B.d - 3.2, "grillos_suave", COM, grillo_v(0), 1.0)
    for p in planos:
        if p["set"] in ("callejon",) or (nn == "11" and p["set"] == "tam"):
            for q in range(3): B.K(p["t0"] + 0.4 + q * 0.42, "pasos", 0.45)
    # --- buses: ducking de música y efectos bajo la voz (música a −20 dB bajo la voz al hablar, +8 dB en los huecos)
    n = B.n; win = 1024; envv = np.array([np.abs(B.voz[i:i + win]).max() for i in range(0, n, win)]); envv = np.clip(envv / 0.08, 0, 1)
    sm = np.zeros_like(envv); cur = 0.0
    for i, x in enumerate(envv): cur = x if x > cur else cur * 0.93; sm[i] = cur
    talk = np.repeat(sm, win)[:n]
    if B.mus.any():
        mr = np.sqrt(np.mean(B.mus[B.mus != 0] ** 2)); B.mus *= 0.16 * 10 ** (-20 / 20) / max(mr * 0.40, 1e-6)
    cama = B.sfx * 0.32 * (1 - 0.70 * talk) + B.mus * (1 - 0.60 * talk)
    out = B.voz + cama
    out = np.tanh(out * 1.1) / np.tanh(1.1); out *= 0.95 / max(0.95, np.abs(out).max())
    return out.astype(np.float32), B.reg, cama.astype(np.float32)


def dur_video(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def escribe_wav(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", path], input=pcm, check=True)


CRED = 4.5
# Norma de marca (Christian, vía Operaciones): logo animado tras el gancho, stinger de logo (mismo diseño, SFX distinto) antes de
# cada tarjeta «N.º X» y tarjeta final con el logo grande. Sin marca de agua (la pone él en YouTube Studio).
LOGO_V, LOGO_A = "salida/r3d/logo_sting.mp4", "salida/r3d/logo_sting.wav"   # motor3d_real/logo.js, 1,4 s
LOGO_D, STG_D = 1.4, 0.7
CORTE = {"00": META["00"]["planos"][-1]["t0"]}    # el gancho termina donde empezaba su rótulo de texto: entra el logo 3D
CON_STG = [f"{i:02d}" for i in range(1, 11)]     # bloques que abren con tarjeta «N.º X»


def dur_bloque(nn):
    dv = dur_video(f"{DIR}/b{nn}.mp4") if os.path.exists(f"{DIR}/b{nn}.mp4") else META[nn]["d"]
    return min(dv, CORTE.get(nn, 1e9))


def stinger_audio(i, tg):
    """0,7 s: mismo logo, sonido distinto cada vez (whoosh propio + golpe de interfaz sin repetir + pop)."""
    n = int(STG_D * SR); y = np.zeros(n, np.float32); reg = []
    w = whoosh_v(300 + i); y[: min(n, len(w))] += 0.5 * w[:n]; reg.append((tg, 0, f"whoosh_stinger_{i}", AIRE))
    kn = coge("rot_am", tg + 0.18)
    if kn:
        s = k(kn)[: n - int(0.18 * SR)]; y[int(0.18 * SR): int(0.18 * SR) + len(s)] += 0.55 * s; USADO[kn].append(tg + 0.18); reg.append((tg + 0.18, 0.18, kn, UI))
    pp = pop_v(40 + i)[: n - int(0.35 * SR)]; y[int(0.35 * SR): int(0.35 * SR) + len(pp)] += 0.5 * pp; reg.append((tg + 0.35, 0.35, f"pop_stinger_{i}", COM))
    return y * 0.32, reg


def mezcla():
    tg = 0.0; total = []; REG = []; camas = []
    def mete(x, cama):
        total.append(x); camas.append(cama)
    for nn in sorted(META):
        if nn in CON_STG:
            y, reg = stinger_audio(int(nn), tg); mete(y, y); REG += reg; tg += STG_D
        x, reg, cama = mezcla_bloque(nn, tg); dv = dur_bloque(nn)
        L = int(round(dv * SR)); x = np.pad(x, (0, max(0, L - len(x))))[:L]; cama = np.pad(cama, (0, max(0, L - len(cama))))[:L]
        if nn in CORTE:
            f = int(0.12 * SR); x[-f:] *= np.linspace(1, 0, f); cama[-f:] *= np.linspace(1, 0, f)
        mete(x, cama); REG += reg; tg += dv
        print(nn, f"{dv:.2f}s", len(reg), "efectos", flush=True)
        if nn == "00":
            la = A.load(LOGO_A)[: int(LOGO_D * SR)]; la = np.pad(la, (0, int(LOGO_D * SR) - len(la))) * 0.5; mete(la, la)
            REG.append((tg, 0, "logo_sting_canal", COM)); tg += LOGO_D
    # tarjeta final: cola del tema del cierre con fundido
    c = A.music("polka_limpia", CRED + 0.5).astype(np.float32)[: int(CRED * SR)]; c /= (np.abs(c).max() + 1e-6); c *= 0.12 * np.linspace(1, 0, len(c)) ** 0.7
    total.append(c); full = np.concatenate(total); escribe_wav(f"{DIR}/banda_completa.wav", full)
    print(f"duración total {len(full) / SR:.2f} s")
    auditoria(REG); print('cama (música + efectos, sin voz):'); ruido(np.concatenate(camas)); print('mezcla completa (con voz):'); ruido(full)


def auditoria(REG):
    por = defaultdict(list); fams = defaultdict(set)
    for tg, t, i_, f in REG: por[(i_, f)].append(tg); fams[f].add(i_)
    fallos = [(i_, ts) for (i_, f), ts in por.items() if len(ts) > 3 or any(b - a < 90 for a, b in zip(sorted(ts), sorted(ts)[1:]))]
    lin = ["# Auditoría de SFX · piloto M (vídeo largo, motor 3D)", "",
           f"- Sonidos distintos: **{len(por)}** (mínimo 40) · familias: **{len(fams)}** (mínimo 6) · eventos: {len(REG)}",
           f"- Repeticiones que incumplen la regla (mismo sonido antes de 90 s o más de 3 veces): **{len(fallos)}**", ""]
    for f, ids in fams.items(): lin.append(f"- **{f}** ({len(ids)})")
    lin += ["", "| t vídeo (s) | sonido | familia |", "|---|---|---|"] + [f"| {tg:.2f} | {i_} | {f} |" for tg, t, i_, f in sorted(REG)]
    open(f"guiones/PILOTO_M_auditoria_sfx.md", "w").write("\n".join(lin) + "\n")
    print("distintos", len(por), "familias", len(fams), "fallos", len(fallos))


def ruido(x):
    hop = SR // 2; fl = [planitud(x[i:i + 4096]) for i in range(0, len(x) - 4096, hop) if np.abs(x[i:i + 4096]).max() > 0.01]
    fl = np.array(fl); med = float(np.median(fl)); ruidosos = float((fl > 0.3).sum() * 0.5); por105 = ruidosos / (len(x) / SR) * 105
    print(f"ruido: planitud mediana {med:.3f} (objetivo < 0,05) · {por105:.1f} s ruidosos por cada 105 s (objetivo < 15)")
    return med, por105


def tarjeta_creditos(png):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1920, 1080; im = Image.new("RGB", (W, H), (14, 12, 10)); d = ImageDraw.Draw(im)
    logo = Image.open("canal/logo_jager_800.png").convert("RGBA").resize((560, 560), Image.LANCZOS)
    im.paste(logo, (W // 2 - 280, 70), logo)
    fb = ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-Black.otf", 70); fr = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 30)
    d.text((W // 2, 700), "JAGER STICKMAN", font=fb, fill=(255, 210, 26), anchor="mm")
    lin = ["Modelos, texturas y HDRI: Poly Haven (CC0)  ·  Efectos: Kenney (CC0) y síntesis propia  ·  Música: síntesis propia",
           "Fuentes de cada dato: en la descripción del vídeo"]
    y = 830
    for l in lin:
        d.text((W // 2, y), l, font=fr, fill=(225, 220, 212), anchor="mm"); y += 52
    im.save(png)


def final():
    import largo3d
    lst = f"{DIR}/_lista.txt"; png = f"{DIR}/creditos.png"; cred = f"{DIR}/creditos.mp4"
    tarjeta_creditos(png)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-t", str(CRED), "-r", "30", "-vf", "fade=in:0:12,fade=out:st=" + str(CRED - 0.5) + ":d=0.5",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-video_track_timescale", "15360", cred], check=True)
    logo, stg = f"{DIR}/logo.mp4", f"{DIR}/stinger.mp4"
    enc = ["-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-r", "30", "-video_track_timescale", "15360"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", LOGO_V, "-t", str(LOGO_D)] + enc + [logo], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", LOGO_V, "-vf", f"setpts=PTS*{STG_D / LOGO_D}", "-t", str(STG_D)] + enc + [stg], check=True)
    with open(lst, "w") as f:
        for nn in sorted(META):
            if nn in CON_STG: f.write(f"file '{os.path.abspath(stg)}'\n")
            f.write(f"file '{os.path.abspath(f'{DIR}/b{nn}.mp4')}'\n")
            if nn in CORTE: f.write(f"outpoint {CORTE[nn]:.3f}\n")
            if nn == "00": f.write(f"file '{os.path.abspath(logo)}'\n")
        f.write(f"file '{os.path.abspath(cred)}'\n")
    unido = f"{DIR}/_unido.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30", "-an", unido], check=True)
    out = os.environ.get("OUT_M", "salida/PILOTO_M_tratamientos_asquerosos.mp4"); obj = "I=-14:TP=-1.5:LRA=11"; pre = "alimiter=limit=0.5:attack=3:release=60:level=false,"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f"{DIR}/banda_completa.wav", "-af", pre + f"loudnorm={obj}:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
    mm = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    af = (pre + f"loudnorm={obj}:linear=true:measured_I={mm['input_i']}:measured_TP={mm['input_tp']}:measured_LRA={mm['input_lra']}:measured_thresh={mm['input_thresh']}:offset={mm['target_offset']}"
          ",aresample=48000,alimiter=limit=0.70:attack=1:release=40:level=false")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", unido, "-i", f"{DIR}/banda_completa.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-af", af, "-shortest", "-movflags", "+faststart", out], check=True)
    largo3d.ajusta(out); os.remove(lst); os.remove(unido)
    print("ok", out, largo3d.mide(out))


if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "todo"
    if q in ("mezcla", "todo"): mezcla()
    if q in ("final", "todo"): final()
