"""MOTOR 3D: cámara 3D real sobre las capas de cada escena (como las capas 3D de After Effects).

Cada escena ya se dibuja por capas: fondo (bg), media (mid), Jager + delante (front), primer plano (fg) y rótulos (ui).
Aquí cada capa es un plano a su profundidad (Z) delante de una cámara estenopeica real (focal F, en píxeles).
La cámara se mueve en 3D dentro de cada toma: acercamiento (dolly), travelling lateral, órbita y grúa.
Cada plano se proyecta con su homografía exacta, así que el paralaje y la perspectiva salen solos.
Además: profundidad de campo (fondo y primer plano desenfocados), bruma en el fondo y la viñeta y el polvo del motor 2.
Los rótulos (ui) van planos encima, en pantalla, para que se lean siempre.
"""
import math

import cairo
import cv2
import numpy as np

W, H = 1920, 1080
F = 1600.0                      # focal en píxeles (~62° de campo horizontal)
D0 = 1600.0                     # distancia al plano de Jager
CAPAS = (("bg", 1.40, 2.2), ("mid", 1.10, 0.0), ("sub", 1.00, 0.0), ("fg", 0.72, 5.0))   # nombre, Z/D0, desenfoque
NIEBLA = (0.10, 0.09, 0.13)
# Técnica 3D nueva por pieza (D-ESTUDIO-047): None | "vertigo" | "rack_focus" | "mano" | "luz"
#   vertigo    = dolly zoom: la cámara retrocede mientras la focal crece; Jager igual, el fondo se viene encima.
#   rack_focus = cambio de foco dentro del plano: empieza enfocado el fondo y el foco viaja hasta Jager.
#   mano       = cámara en mano: temblor 3D suave (posición y giro sobre el eje óptico).
#   luz        = luz volumétrica: haces de luz en su propio plano 3D, entre el fondo y Jager (con paralaje).
#   oleaje     = cámara a bordo: balanceo lento de barco (cabeceo vertical + escora sobre el eje óptico).
#   diorama    = efecto maqueta (tilt-shift): franja nítida a la altura de Jager, arriba y abajo desenfoque creciente.
#   niebla     = niebla volumétrica: dos velos de niebla en planos 3D propios (detrás y delante de Jager) que derivan.
NOVEDAD = None
LUZ_COL = (1.0, 0.86, 0.55)
_FX = [1600.0, 0.0]             # focal y giro (roll) de la toma actual
_SURF = {}


def _surf(name):
    if name not in _SURF:
        _SURF[name] = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    s = _SURF[name]
    c = cairo.Context(s); c.set_operator(cairo.OPERATOR_CLEAR); c.paint()
    return s


def _np(s):
    s.flush()
    return np.ndarray((H, W, 4), np.uint8, s.get_data())


def _suave(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def pose_camara(tipo, prog, signo=1):
    """Posición C y punto al que mira T de la cámara, para una toma de tipo 0-3 y progreso 0..1."""
    e = _suave(prog)
    tx = ty = tz = 0.0
    if tipo == 0:                                   # acercamiento lento (dolly-in)
        tz = 280 * e
    elif tipo == 1:                                 # travelling lateral: el fondo se queda atrás
        tx = signo * (-160 + 320 * e); tz = 90
    elif tipo == 2:                                 # órbita alrededor de Jager
        a = math.radians(signo * (-7 + 14 * e))
        tx = D0 * math.sin(a); tz = 100 + D0 * (1 - math.cos(a))
    else:                                           # grúa: baja mirando a Jager
        ty = -140 + 280 * e; tz = 80
    C = np.array([tx, ty, tz])
    T = np.array([0.0, 0.0, D0])
    return C, T


def _base(C, T):
    zc = T - C; zc /= np.linalg.norm(zc)
    xc = np.cross([0.0, 1.0, 0.0], zc); xc /= np.linalg.norm(xc)
    yc = np.cross(zc, xc)
    r = _FX[1]
    if r:
        xc, yc = math.cos(r) * xc + math.sin(r) * yc, -math.sin(r) * xc + math.cos(r) * yc
    return xc, yc, zc


def _proyecta(P, C, base):
    xc, yc, zc = base
    d = P - C
    z = d @ zc
    return _FX[0] * (d @ xc) / z + W / 2, _FX[0] * (d @ yc) / z + H / 2


def _quad(k, C, base):
    D = D0 * k
    hw, hh = (W / 2) * D / F, (H / 2) * D / F
    pts = [np.array(p) for p in ((-hw, -hh, D), (hw, -hh, D), (hw, hh, D), (-hw, hh, D))]
    return np.float32([_proyecta(p, C, base) for p in pts])


def _cubre(q):
    """Agranda el cuadrilátero desde el centro hasta que tape toda la pantalla (solo para el fondo)."""
    esq = [(0, 0), (W, 0), (W, H), (0, H)]
    c = np.float32([W / 2, H / 2])
    for _ in range(40):
        if all(cv2.pointPolygonTest(q.reshape(-1, 1, 2), (float(x), float(y)), False) >= 0 for x, y in esq):
            return q
        q = c + (q - c) * 1.015
    return q


SRC = np.float32([[0, 0], [W, 0], [W, H], [0, H]])


def _haces(lt, C, base):
    """Haces de luz volumétrica dibujados en un plano a 1,05·D0 y proyectados con la cámara (suma de luz)."""
    s = _surf("luz"); ctx = cairo.Context(s)
    ox, oy = W * 0.28, -160
    for i in range(5):
        a = math.radians(58 + i * 11 + 4 * math.sin(lt * 0.5 + i * 1.7))
        ancho = math.radians(3.0 + 1.6 * math.sin(i * 2.1) ** 2)
        L = 2600
        ctx.move_to(ox, oy)
        ctx.line_to(ox + L * math.cos(a - ancho), oy + L * math.sin(a - ancho))
        ctx.line_to(ox + L * math.cos(a + ancho), oy + L * math.sin(a + ancho)); ctx.close_path()
        g = cairo.LinearGradient(ox, oy, ox + 1400 * math.cos(a), oy + 1400 * math.sin(a))
        al = 0.16 + 0.06 * math.sin(lt * 1.3 + i)
        g.add_color_stop_rgba(0, *LUZ_COL, al); g.add_color_stop_rgba(1, *LUZ_COL, 0)
        ctx.set_source(g); ctx.fill()
    a = cv2.GaussianBlur(_np(s), (0, 0), 9)
    M = cv2.getPerspectiveTransform(SRC, _quad(1.05, C, base))
    wb = cv2.warpPerspective(a, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)).astype(np.float32)
    return wb[..., :3]


def _velo(lt, C, base, k, al):
    """Velo de niebla en su propio plano a k·D0: manchas suaves que derivan; se proyecta con la cámara."""
    s = _surf("niebla%.2f" % k); ctx = cairo.Context(s)
    for i in range(7):
        x = (i * 430 + lt * (26 + 9 * i) * (1 if k > 1 else -1)) % (W + 900) - 450
        y = H * (0.45 + 0.35 * ((i * 37) % 10) / 10)
        g = cairo.RadialGradient(x, y, 0, x, y, 520)
        g.add_color_stop_rgba(0, 0.80, 0.84, 0.90, al); g.add_color_stop_rgba(1, 0.80, 0.84, 0.90, 0)
        ctx.save(); ctx.translate(x, y); ctx.scale(1.0, 0.42); ctx.translate(-x, -y)
        ctx.set_source(g); ctx.arc(x, y, 520, 0, 2 * math.pi); ctx.fill(); ctx.restore()
    M = cv2.getPerspectiveTransform(SRC, _quad(k, C, base))
    return cv2.warpPerspective(_np(s), M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)).astype(np.float32)


def render3d(sc, lt, jp, surf, cx, cy, z, sh, tipo, prog, signo, draw_jager, shadow, world_joints, camera):
    """Dibuja la escena en surf con la cámara 3D. (cx, cy, z, sh) es el encuadre 2D de la toma."""
    def pinta(nombre):
        s = _surf(nombre)
        ctx = cairo.Context(s); ctx.set_antialias(cairo.ANTIALIAS_BEST)
        camera(ctx, W, H, cx, cy, z, 0, sh)
        if nombre == "bg":
            sc.bg(ctx, lt)
        elif nombre == "mid":
            sc.mid(ctx, lt, jp)
        elif nombre == "sub":
            if sc.show_jager:
                shadow(ctx, world_joints(jp)["hip"][0], jp.ground + 4, 120 * jp.scale / 1.9 / (1 + jp.hip_lift / 150))
                draw_jager(ctx, jp)
            sc.front(ctx, lt, jp)
        else:
            sc.fg(ctx, lt)
        return _np(s)

    C, T = pose_camara(tipo, prog, signo)
    _FX[0], _FX[1] = F, 0.0
    sig = {n: sg for n, _, sg in CAPAS}
    if NOVEDAD == "vertigo" and tipo == 0:
        e = _suave(prog); cz = -520 * e
        C = np.array([0.0, 0.0, cz]); _FX[0] = F * (D0 - cz) / D0
    elif NOVEDAD == "mano":
        t = lt
        C = C + np.array([10 * math.sin(1.3 * t) + 5 * math.sin(3.1 * t + 2), 7 * math.sin(1.7 * t + 1) + 4 * math.sin(2.9 * t), 0.0])
        _FX[1] = math.radians(0.9 * math.sin(0.9 * t) + 0.4 * math.sin(2.3 * t + 1))
    elif NOVEDAD == "oleaje":
        t = lt
        C = C + np.array([0.0, 22 * math.sin(0.75 * t), 0.0])
        _FX[1] = math.radians(2.4 * math.sin(0.5 * t))
    elif NOVEDAD == "rack_focus" and tipo in (0, 2):
        e = _suave(prog / 0.45)
        sig = {"bg": 2.2 * e, "mid": 3.5 * (1 - e), "sub": 6.0 * (1 - e), "fg": 5.0}
    base = _base(C, T)
    out = np.zeros((H, W, 4), np.float32)
    out[..., 0], out[..., 1], out[..., 2], out[..., 3] = NIEBLA[2] * 255, NIEBLA[1] * 255, NIEBLA[0] * 255, 255
    for nombre, k, _ in CAPAS:
        sigma = sig[nombre]
        a = pinta(nombre)
        if not a[..., 3].any():
            continue
        if sigma:
            a = cv2.GaussianBlur(a, (0, 0), sigma)
        q = _quad(k, C, base)
        if nombre == "bg":
            q = _cubre(q)
        M = cv2.getPerspectiveTransform(SRC, q)
        wb = cv2.warpPerspective(a, M, (W, H), flags=cv2.INTER_LINEAR,
                                 borderMode=cv2.BORDER_REPLICATE if nombre == "bg" else cv2.BORDER_CONSTANT,
                                 borderValue=(0, 0, 0, 0)).astype(np.float32)
        if nombre == "bg":                          # bruma: el fondo se aleja
            al = wb[..., 3:4] / 255.0
            niebla = np.array([NIEBLA[2], NIEBLA[1], NIEBLA[0], 1.0], np.float32) * 255 * al
            wb = wb * 0.9 + niebla * 0.1
        out = wb + out * (1 - wb[..., 3:4] / 255.0)
        if NOVEDAD == "luz" and nombre == "mid":
            out[..., :3] += _haces(lt, C, base)
        if NOVEDAD == "niebla" and nombre in ("bg", "sub"):
            v = _velo(lt, C, base, 1.25 if nombre == "bg" else 0.86, 0.22 if nombre == "bg" else 0.09)
            out = v + out * (1 - v[..., 3:4] / 255.0)
    if NOVEDAD == "diorama":
        bl = cv2.GaussianBlur(out, (0, 0), 7)
        y = np.abs(np.arange(H, dtype=np.float32) / H - 0.56)
        m = np.clip((y - 0.16) / 0.26, 0, 1)[:, None, None]
        out = out * (1 - m) + bl * m
    _np(surf)[:] = np.clip(out, 0, 255).astype(np.uint8)
    surf.mark_dirty()
