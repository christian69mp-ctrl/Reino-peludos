"""Biblioteca de poses y gestos de Jager.

Cada pose es un dict de cambios sobre la pose base, así se puede aplicar en
cualquier posición/escala. Las poses que tocan la cara, la cabeza o la cadera
se calculan con cinemática inversa (ik) para que la mano caiga exactamente en
su sitio.
"""
from __future__ import annotations

import math

from .rig import (HEAD_R, LOWER_ARM, NECK, SHOULDER_DROP, SHOULDER_W, TORSO, UPPER_ARM, Pose,
                  mix_pose)

# Puntos de referencia del cuerpo (pelvis en 0,0; Jager recto)
_SH_Y = -(TORSO - SHOULDER_DROP)
_HEAD_Y = -(TORSO + NECK + HEAD_R)
REF = {
    "cabeza": (0.0, _HEAD_Y),
    "frente": (0.0, _HEAD_Y - 22),
    "coronilla": (8.0, _HEAD_Y - 44),
    "ojos": (0.0, _HEAD_Y - 2),
    "boca": (0.0, _HEAD_Y + 18),
    "barbilla": (6.0, _HEAD_Y + 38),
    "oreja_l": (-40.0, _HEAD_Y + 2),
    "oreja_r": (40.0, _HEAD_Y + 2),
    "pecho": (0.0, -70.0),
    "cadera_l": (-27.0, -10.0),
    "cadera_r": (27.0, -10.0),
}


def ik(side: str, target: tuple[float, float], bend: int = 1) -> tuple[float, float]:
    """Ángulos (brazo, antebrazo) para que la mano llegue a target.
    bend = +1/-1 elige hacia qué lado se dobla el codo."""
    sx = -SHOULDER_W if side == "l" else SHOULDER_W
    dx, dy = target[0] - sx, target[1] - _SH_Y
    l1, l2 = UPPER_ARM, LOWER_ARM
    d = max(abs(l1 - l2) + 1e-3, min(l1 + l2 - 1e-3, math.hypot(dx, dy)))
    a_t = math.degrees(math.atan2(dx, dy))
    alpha = math.degrees(math.acos((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))
    beta = math.degrees(math.acos((l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2)))
    return a_t + bend * alpha, -bend * (180 - beta)


def _arm(side, target, bend=1, **extra):
    up, lo = ik(side, target if not isinstance(target, str) else REF[target], bend)
    return {f"arm_{side}_up": up, f"arm_{side}_lo": lo, **extra}


POSES: dict[str, dict] = {
    # --- básicas -----------------------------------------------------------
    "reposo": {},
    "saludo": dict(arm_r_up=118, arm_r_lo=48, hand_r="abierta", expr="feliz"),
    "saludo_doble": dict(arm_l_up=-118, arm_l_lo=-48, arm_r_up=118, arm_r_lo=48,
                         hand_l="abierta", hand_r="abierta", expr="feliz"),
    "presentar": dict(arm_r_up=70, arm_r_lo=-30, hand_r="abierta", look_x=0.6, expr="feliz"),
    "explicar": dict(arm_l_up=-38, arm_l_lo=-62, arm_r_up=38, arm_r_lo=62,
                     hand_l="abierta", hand_r="abierta", expr="hablando"),
    "explicar_uno": dict(arm_r_up=40, arm_r_lo=78, hand_r="abierta", expr="hablando"),
    "contar": dict(arm_r_up=35, arm_r_lo=118, hand_r="dedo", expr="hablando"),
    # --- señalar -----------------------------------------------------------
    "senalar": dict(arm_r_up=95, arm_r_lo=-4, hand_r="dedo", look_x=1.0),
    "senalar_izq": dict(arm_l_up=-95, arm_l_lo=4, hand_l="dedo", look_x=-1.0),
    "senalar_arriba": dict(arm_r_up=160, arm_r_lo=-5, hand_r="dedo", look_x=0.4, look_y=-1.0),
    "senalar_abajo": dict(arm_r_up=28, arm_r_lo=-10, hand_r="dedo", look_x=0.5, look_y=1.0),
    "senalarse": {**_arm("r", "pecho", -1), "hand_r": "dedo", "expr": "sonrisa"},
    # --- pensar / dudar -------------------------------------------------------
    "pensando": {**_arm("r", "barbilla", -1), "head": 8, "look_x": 0.5, "look_y": -0.8,
                 "expr": "pensativo"},
    "rascarse": {**_arm("r", "coronilla", 1), "head": -8, "look_y": -0.6, "expr": "nervioso"},
    "encogerse": dict(arm_l_up=-52, arm_l_lo=-78, arm_r_up=52, arm_r_lo=78,
                      hand_l="abierta", hand_r="abierta", head=-10, expr="picaro"),
    # --- emociones ------------------------------------------------------------
    "sorpresa": dict(arm_l_up=-125, arm_l_lo=-35, arm_r_up=125, arm_r_lo=35,
                     hand_l="abierta", hand_r="abierta", expr="sorprendido"),
    "flipando": {**_arm("l", "oreja_l", -1), **_arm("r", "oreja_r", 1),
                 "hand_l": "abierta", "hand_r": "abierta", "expr": "flipando"},
    "facepalm": {**_arm("r", "ojos", -1), "hand_r": "abierta", "head": 10, "expr": "aburrido",
                 "look_y": 0.6},
    "jarras": {**_arm("l", "cadera_l", -1), **_arm("r", "cadera_r", 1),
               "hand_l": "puno", "hand_r": "puno", "expr": "enfadado"},
    "chulo": {**_arm("l", "cadera_l", -1), "arm_r_up": 12, "arm_r_lo": -8,
              "torso": -4, "head": 6, "expr": "chulo"},
    "brazos_cruzados": {"arm_l_up": 4, "arm_l_lo": 84, "arm_r_up": -6, "arm_r_lo": -78,
                        "expr": "chulo", "head": 4},
    "miedo": dict(arm_l_up=-40, arm_l_lo=-115, arm_r_up=40, arm_r_lo=115,
                  hand_l="abierta", hand_r="abierta",
                  leg_l_up=-14, leg_l_lo=18, leg_r_up=14, leg_r_lo=-18,
                  torso=-4, expr="asustado"),
    "triste": dict(arm_l_up=-6, arm_l_lo=2, arm_r_up=6, arm_r_lo=-2,
                   look_y=0.8, head=-6, expr="triste"),
    "llorar": {**_arm("l", (-14, _HEAD_Y + 4), -1), **_arm("r", (14, _HEAD_Y + 4), 1),
               "hand_l": "puno", "hand_r": "puno", "head": 6, "expr": "llorando"},
    "enamorado": {**_arm("l", (-34, _HEAD_Y + 26), -1), **_arm("r", (-12, _HEAD_Y + 36), -1),
                  "hand_l": "abierta", "hand_r": "abierta", "head": -12, "expr": "enamorado"},
    "bostezar": {**_arm("r", "boca", -1), "arm_l_up": -150, "arm_l_lo": -20,
                 "hand_r": "abierta", "expr": "bostezo", "head": -6},
    # --- celebración / urbano -------------------------------------------------
    "celebrar": dict(arm_l_up=-125, arm_l_lo=-35, arm_r_up=125, arm_r_lo=35,
                     hand_l="puno", hand_r="puno",
                     hip_lift=40, leg_l_up=-20, leg_l_lo=30, leg_r_up=20,
                     leg_r_lo=-30, expr="feliz"),
    "victoria": dict(arm_r_up=150, arm_r_lo=10, hand_r="paz", expr="guino"),
    "pulgar_arriba": dict(arm_r_up=60, arm_r_lo=60, hand_r="pulgar", expr="sonrisa"),
    "doble_pulgar": dict(arm_l_up=-60, arm_l_lo=-60, arm_r_up=60, arm_r_lo=60,
                         hand_l="pulgar", hand_r="pulgar", expr="feliz"),
    "biceps": dict(arm_l_up=-95, arm_l_lo=-95, arm_r_up=95, arm_r_lo=95,
                   hand_l="puno", hand_r="puno", expr="chulo"),
    "dab": dict(arm_l_up=-130, arm_l_lo=-5, arm_r_up=-60, arm_r_lo=-115, head=-22, torso=-6,
                hand_l="abierta", expr="chulo"),
    "shh": {**_arm("r", "boca", -1), "hand_r": "dedo", "expr": "picaro", "look_x": 0.3},
    "llamar": {**_arm("r", (36, _HEAD_Y + 20), -1), "arm_l_up": -60, "arm_l_lo": -40,
               "hand_l": "abierta", "hand_r": "abierta", "look_x": -0.6, "expr": "gritando"},
    "mirar_lejos": {**_arm("r", (10, _HEAD_Y - 26), -1), "hand_r": "abierta",
                    "look_x": 0.9, "look_y": -0.2, "expr": "pensativo", "torso": 4},
    "stop": dict(arm_r_up=82, arm_r_lo=-80, hand_r="abierta", expr="enfadado"),
    "calma": dict(arm_l_up=-50, arm_l_lo=-40, arm_r_up=50, arm_r_lo=40,
                  hand_l="abierta", hand_r="abierta", expr="neutral"),
    "reverencia": dict(torso=32, head=14, arm_l_up=-36, arm_l_lo=0, arm_r_up=-28, arm_r_lo=0,
                       facing=1, expr="feliz"),
    "agachado": dict(leg_l_up=-60, leg_l_lo=110, leg_r_up=60, leg_r_lo=-110,
                     arm_l_up=-30, arm_l_lo=-60, arm_r_up=30, arm_r_lo=60, expr="asustado"),
    "mareado": dict(torso=8, head=14, arm_l_up=-30, arm_l_lo=10, arm_r_up=40, arm_r_lo=-20,
                    leg_l_up=-12, leg_r_up=16, expr="mareado"),
    "dormido": dict(head=18, torso=3, arm_l_up=-4, arm_r_up=4, expr="dormido"),
}

# Gestos que alterna al hablar (para que nunca narre quieto)
TALK_GESTURES = ["explicar", "explicar_uno", "presentar", "contar", "calma", "encogerse",
                 "senalarse"]


def pose(name: str, base: Pose | None = None, **kw) -> Pose:
    base = base or Pose()
    return base.copy(**{**POSES[name], **kw})


# ----------------------------------------------------------------------------
# Acciones procedurales
# ----------------------------------------------------------------------------
def _clear_swing(p: Pose, f: int, clearance: float = 2.0) -> Pose:
    """Dobla más la rodilla de la pierna en el aire si su pie bajaría del suelo."""
    from .rig import skeleton
    sw = "r" if p.plant == "l" else "l"
    for _ in range(45):
        j = skeleton(p)
        if j[f"ankle_{sw}"][1] <= j[f"ankle_{p.plant}"][1] - clearance:
            break
        p = p.copy(**{f"leg_{sw}_lo": getattr(p, f"leg_{sw}_lo") - f * 2.0})
    return p


def walk(base: Pose, phase: float, facing: int = 1) -> Pose:
    """Ciclo de andar. phase avanza 1.0 por cada dos pasos. Usar con
    walk_offset() para que el pie de apoyo no patine."""
    s = math.sin(2 * math.pi * phase)
    c = math.cos(2 * math.pi * phase)
    f = facing
    swing = 26 * s
    p = base.copy(
        facing=f,
        leg_l_up=f * swing, leg_l_lo=-f * 38 * max(0.0, c),
        leg_r_up=-f * swing, leg_r_lo=-f * 38 * max(0.0, -c),
        arm_l_up=-f * 22 * s, arm_l_lo=f * 18,
        arm_r_up=f * 22 * s, arm_r_lo=f * 18,
        torso=f * 4, hip_lift=3 * abs(c),
        plant="l" if c < 0 else "r",
    )
    return _clear_swing(p, f, clearance=0.5)


def run(base: Pose, phase: float, facing: int = 1) -> Pose:
    """Carrera: zancada larga, brazos doblados, cuerpo inclinado."""
    s = math.sin(2 * math.pi * phase)
    c = math.cos(2 * math.pi * phase)
    f = facing
    p = base.copy(
        facing=f,
        leg_l_up=f * 42 * s, leg_l_lo=-f * (20 + 60 * max(0.0, c)),
        leg_r_up=-f * 42 * s, leg_r_lo=-f * (20 + 60 * max(0.0, -c)),
        arm_l_up=-f * 45 * s, arm_l_lo=f * 85,
        arm_r_up=f * 45 * s, arm_r_lo=f * 85,
        hand_l="puno", hand_r="puno",
        torso=f * 12, hip_lift=10 * abs(c),
        plant="l" if c < 0 else "r",
    )
    return _clear_swing(p, f, clearance=1.0)


def jump(base: Pose, u: float) -> Pose:
    """Salto completo con u de 0 a 1 (agacharse, impulso, aire, aterrizaje)."""
    crouch = dict(leg_l_up=-35, leg_l_lo=60, leg_r_up=35, leg_r_lo=-60,
                  arm_l_up=-25, arm_l_lo=-20, arm_r_up=25, arm_r_lo=20)
    air = dict(leg_l_up=-15, leg_l_lo=25, leg_r_up=15, leg_r_lo=-25,
               arm_l_up=-140, arm_l_lo=-20, arm_r_up=140, arm_r_lo=20)
    if u < 0.2:
        return mix_pose(base, base.copy(**crouch), u / 0.2)
    if u < 0.8:
        k = (u - 0.2) / 0.6
        p = mix_pose(base.copy(**crouch), base.copy(**air), min(1, k * 3))
        return p.copy(hip_lift=110 * 4 * k * (1 - k))
    return mix_pose(base.copy(**crouch), base, (u - 0.8) / 0.2)


def clap(base: Pose, t: float, speed: float = 5.0) -> Pose:
    """Aplaudir: las manos se juntan delante del pecho."""
    k = 0.5 + 0.5 * math.cos(2 * math.pi * speed * t)
    gap = 4 + 30 * k
    l_up, l_lo = ik("l", (-gap, -66), -1)
    r_up, r_lo = ik("r", (gap, -66), 1)
    return base.copy(arm_l_up=l_up, arm_l_lo=l_lo, arm_r_up=r_up, arm_r_lo=r_lo,
                     hand_l="abierta", hand_r="abierta", expr="feliz")


def dance(base: Pose, t: float, bpm: float = 100) -> Pose:
    """Baile sencillo a ritmo: balanceo de cadera y brazos alternos."""
    b = t * bpm / 60
    s = math.sin(2 * math.pi * b / 2)
    hop = abs(math.sin(math.pi * b)) * 10
    return base.copy(
        torso=8 * s, head=-6 * s,
        arm_l_up=-90 - 40 * s, arm_l_lo=-60 + 30 * s,
        arm_r_up=90 - 40 * s, arm_r_lo=60 + 30 * s,
        leg_l_up=-10 + 8 * s, leg_l_lo=10 * max(0, s),
        leg_r_up=10 + 8 * s, leg_r_lo=-10 * max(0, -s),
        hip_lift=hop, hand_l="dedo", hand_r="dedo", expr="feliz",
    )


def laugh(base: Pose, t: float) -> Pose:
    """Risa: se dobla un poco y vibra."""
    shake = math.sin(t * 40) * 2.5
    return pose("reposo", base, torso=-3 + shake * 0.5, head=-8 + shake, hip_lift=abs(shake),
                arm_l_up=-20, arm_l_lo=-70, arm_r_up=20, arm_r_lo=70, expr="riendo")


def gesticulate(base: Pose, t: float, seed: int = 0, every: float = 1.6) -> Pose:
    """Mientras habla, alterna gestos de TALK_GESTURES con transiciones suaves."""
    k = int(t / every)
    u = (t % every) / every
    def g(i):
        idx = (i * 7 + seed * 3 + (i * i) % 5) % len(TALK_GESTURES)
        return pose(TALK_GESTURES[idx], base, expr="hablando")
    a, b = g(k), g(k + 1)
    w = 0.0 if u < 0.7 else (u - 0.7) / 0.3
    w = w * w * (3 - 2 * w)
    p = mix_pose(a, b, w)
    return breathe(p.copy(mouth_open=talk_open(t, seed), blink=blink_at(t)), t)


def blink_at(t: float, period: float = 3.7, dur: float = 0.14, offset: float = 0.6) -> float:
    """Parpadeo automático: devuelve 1 (abierto) .. 0 (cerrado)."""
    k = (t + offset) % period
    if k < dur:
        return abs(1 - 2 * k / dur)
    return 1.0


def talk_open(t: float, seed: int = 0) -> float:
    """Apertura de boca pseudo-aleatoria para hablar sin audio.
    (Con audio usaremos la envolvente de la voz de ElevenLabs.)"""
    x = t * 9.0 + seed
    v = 0.5 + 0.35 * math.sin(x) + 0.25 * math.sin(2.7 * x + 1.3) + 0.15 * math.sin(5.1 * x)
    return max(0.0, min(1.0, v))


def breathe(base: Pose, t: float) -> Pose:
    """Respiración sutil para que nunca esté rígido."""
    b = math.sin(t * 2 * math.pi / 3.2)
    return base.copy(hip_lift=base.hip_lift + 1.5 * b, head=base.head + 1.2 * b,
                     arm_l_up=base.arm_l_up - 1.5 * b, arm_r_up=base.arm_r_up + 1.5 * b)


# ----------------------------------------------------------------------------
# Pies plantados: distancia que avanza el cuerpo en un ciclo de andar/correr
# ----------------------------------------------------------------------------
_STRIDE: dict[str, list[float]] = {}


def walk_offset(phase: float, kind: str = "walk", scale: float = 1.0) -> float:
    """Avance horizontal (px) para una fase de walk()/run(), calculado para que
    el pie de apoyo no patine. Multiplica por -1 si camina hacia la izquierda."""
    from .rig import skeleton
    if kind not in _STRIDE:
        fn = walk if kind == "walk" else run
        n = 360
        xs, prev = [0.0], None
        for i in range(n + 1):
            j = skeleton(fn(Pose(), i / n, 1))
            if prev is not None:
                s = fn(Pose(), (i - 0.5) / n, 1).plant
                dx = -(j[f"ankle_{s}"][0] - prev[f"ankle_{s}"][0])
                xs.append(xs[-1] + max(0.0, dx))
            prev = j
        _STRIDE[kind] = xs
    xs = _STRIDE[kind]
    n = len(xs) - 1
    k = math.floor(phase)
    f = (phase - k) * n
    i0 = int(f)
    i1 = min(n, i0 + 1)
    return (k * xs[-1] + xs[i0] + (xs[i1] - xs[i0]) * (f - i0)) * scale


# ----------------------------------------------------------------------------
# Interacción con el mundo
# ----------------------------------------------------------------------------
def _ik_from(shoulder, target, bend=1):
    """IK de dos huesos desde un hombro cualquiera (coordenadas del esqueleto)."""
    dx, dy = target[0] - shoulder[0], target[1] - shoulder[1]
    l1, l2 = UPPER_ARM, LOWER_ARM
    d = max(abs(l1 - l2) + 1e-3, min(l1 + l2 - 1e-3, math.hypot(dx, dy)))
    a_t = math.degrees(math.atan2(dx, dy))
    alpha = math.degrees(math.acos((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))
    beta = math.degrees(math.acos((l1 * l1 + l2 * l2 - d * d) / (2 * l1 * l2)))
    return a_t + bend * alpha, -bend * (180 - beta)


def reach(p: Pose, side: str, target: tuple[float, float], bend: int | None = None,
          tool: float = 0.0) -> Pose:
    """Lleva la mano `side` ("l"/"r") al punto `target` de la PANTALLA.
    tool: longitud (unidades de esqueleto) de un objeto en la mano cuya punta
    debe tocar el objetivo (rotulador, palo…)."""
    from .rig import _origin, skeleton
    j = skeleton(p)
    oy = _origin(p, j)
    tx, ty = (target[0] - p.x) / p.scale, (target[1] - oy) / p.scale
    sh = j[f"shoulder_{side}"]
    if tool:
        d = math.hypot(tx - sh[0], ty - sh[1]) or 1
        tx, ty = tx - (tx - sh[0]) / d * tool, ty - (ty - sh[1]) / d * tool
    if bend is None:
        bend = 1 if side == "r" else -1
    up, lo = _ik_from(sh, (tx, ty), bend)
    return p.copy(**{f"arm_{side}_up": up - p.torso, f"arm_{side}_lo": lo})


def walk_phase_for(distance: float, kind: str = "walk", scale: float = 1.0) -> float:
    """Fase del ciclo de andar que corresponde a haber recorrido `distance` px
    (inversa de walk_offset): así los pies nunca patinan, vaya a la velocidad
    que vaya."""
    cycle = walk_offset(1.0, kind, scale)
    k = math.floor(distance / cycle)
    rem = distance - k * cycle
    lo, hi = 0.0, 1.0
    for _ in range(22):
        mid = (lo + hi) / 2
        if walk_offset(mid, kind, scale) < rem:
            lo = mid
        else:
            hi = mid
    return k + (lo + hi) / 2


class Trayecto:
    """Desplazamientos de un personaje: [(t, x), ...]. Entre dos claves con x
    distinta camina (con aceleración y frenada suaves y los pies plantados)."""

    def __init__(self, keys, kind: str = "walk"):
        self.keys = sorted(keys)
        self.kind = kind

    def at(self, t: float, scale: float):
        ks = self.keys
        dist = 0.0
        for (t0, x0), (t1, x1) in zip(ks, ks[1:]):
            if t < t0:
                break
            u = min(1.0, (t - t0) / max(1e-6, t1 - t0))
            k = u * u * (3 - 2 * u)
            dist += abs(x1 - x0) * k
            if t <= t1:
                moving = x0 != x1 and 0 < u < 1
                return (x0 + (x1 - x0) * k, moving, (1 if x1 > x0 else -1) if x0 != x1 else 0,
                        walk_phase_for(dist, self.kind, scale), u)
        return ks[-1][1] if t >= ks[-1][0] else ks[0][1], False, 0, \
            walk_phase_for(dist, self.kind, scale), 1.0

    def pose(self, t: float, stand: Pose) -> Pose:
        """Pose final: andando si se mueve, si no la pose de pie `stand`."""
        x, moving, f, ph, u = self.at(t, stand.scale)
        base = stand.copy(x=x)
        if not moving:
            return base
        fn = walk if self.kind == "walk" else run
        w = fn(base, ph, f).copy(expr=stand.expr, look_x=f * 0.6)
        if u > 0.82:                                    # frenada: vuelve a la pose de pie
            return mix_pose(w, base, (u - 0.82) / 0.18)
        return w
