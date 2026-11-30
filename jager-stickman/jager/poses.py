"""Biblioteca de poses de Jager. Cada pose es un dict de cambios sobre la
pose base, así se pueden aplicar en cualquier posición/escala."""
from __future__ import annotations

import math

from .rig import Pose

POSES: dict[str, dict] = {
    "reposo": {},
    "saludo": dict(arm_r_up=115, arm_r_lo=50, expr="feliz"),
    "senalar": dict(arm_r_up=95, arm_r_lo=-4, look_x=1.0, expr="neutral"),
    "senalar_arriba": dict(arm_r_up=160, arm_r_lo=-5, look_x=0.4, look_y=-1.0),
    "pensando": dict(arm_r_up=55, arm_r_lo=157,
                     head=8, look_x=0.5, look_y=-0.8, expr="pensativo"),
    "sorpresa": dict(arm_l_up=-125, arm_l_lo=-35, arm_r_up=125, arm_r_lo=35,
                     expr="sorprendido"),
    "encogerse": dict(arm_l_up=-50, arm_l_lo=-80, arm_r_up=50, arm_r_lo=80,
                      head=-10, expr="picaro"),
    "presentar": dict(arm_r_up=70, arm_r_lo=-30, look_x=0.6, expr="feliz"),
    "jarras": dict(arm_l_up=-75, arm_l_lo=127, arm_r_up=75, arm_r_lo=-127,
                   expr="enfadado"),
    "miedo": dict(arm_l_up=-40, arm_l_lo=-115, arm_r_up=40, arm_r_lo=115,
                  leg_l_up=-14, leg_l_lo=18, leg_r_up=14, leg_r_lo=-18,
                  torso=-4, expr="asustado"),
    "triste": dict(arm_l_up=-6, arm_l_lo=2, arm_r_up=6, arm_r_lo=-2,
                   look_y=0.8, head=-6, expr="triste"),
    "celebrar": dict(arm_l_up=-125, arm_l_lo=-35, arm_r_up=125, arm_r_lo=35,
                     hip_lift=40, leg_l_up=-20, leg_l_lo=30, leg_r_up=20,
                     leg_r_lo=-30, expr="feliz"),
}


def pose(name: str, base: Pose | None = None, **kw) -> Pose:
    base = base or Pose()
    return base.copy(**{**POSES[name], **kw})


def walk(base: Pose, phase: float, facing: int = 1) -> Pose:
    """Ciclo de andar. phase avanza 1.0 por cada dos pasos."""
    s = math.sin(2 * math.pi * phase)
    c = math.cos(2 * math.pi * phase)
    f = facing
    swing = 26 * s
    knee_l = -f * 38 * max(0.0, -c)
    knee_r = -f * 38 * max(0.0, c)
    return base.copy(
        facing=f,
        leg_l_up=f * swing, leg_l_lo=knee_l,
        leg_r_up=-f * swing, leg_r_lo=knee_r,
        arm_l_up=-f * 22 * s, arm_l_lo=f * 18,
        arm_r_up=f * 22 * s, arm_r_lo=f * 18,
        torso=f * 4,
        hip_lift=4 * abs(c),
    )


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
