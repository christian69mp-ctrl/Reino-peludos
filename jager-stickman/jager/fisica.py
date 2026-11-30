"""Física secundaria para que Jager se mueva de forma orgánica.

El Animador recibe en cada fotograma la pose "objetivo" (la que dicta la
escena) y devuelve la pose final con:
  - Muelles amortiguados por articulación: los segmentos distales (antebrazo,
    cabeza) llegan un poco tarde y rebotan levemente (follow-through).
  - Moño, mechón y bajo de la camiseta que reaccionan a la aceleración.
  - Estirar/aplastar (squash & stretch) en saltos y aterrizajes.
  - Micro-movimiento constante (nunca está congelado) y parpadeo natural con
    intervalos irregulares y dobles parpadeos.
  - Pequeños saltos de mirada (sacádicos) cuando está quieto.

Uso:
    anim = Animador()
    for cada fotograma:
        p = anim.step(pose_objetivo, dt=1/30)
        draw_jager(ctx, p)
    anim.reset()  # en un corte de plano
"""
from __future__ import annotations

import math
import random

from .rig import HEAD_R, Pose, world_joints

# (frecuencia Hz, amortiguamiento). Menos frecuencia = más retraso;
# menos amortiguamiento = más rebote.
SPRINGS = {
    "torso": (3.6, 0.75),
    "head": (2.8, 0.42),
    "arm_l_up": (4.6, 0.62),
    "arm_r_up": (4.6, 0.62),
    "arm_l_lo": (3.4, 0.48),
    "arm_r_lo": (3.4, 0.48),
    "look_x": (7.0, 0.9),
    "look_y": (7.0, 0.9),
}

SUBSTEPS = 8


class _Spring:
    __slots__ = ("x", "v")

    def __init__(self, x: float):
        self.x, self.v = x, 0.0

    def step(self, target: float, f: float, z: float, dt: float) -> float:
        w = 2 * math.pi * f
        h = dt / SUBSTEPS
        for _ in range(SUBSTEPS):
            a = w * w * (target - self.x) - 2 * z * w * self.v
            self.v += a * h
            self.x += self.v * h
        return self.x


class Animador:
    def __init__(self, seed: int = 7, vivo: bool = True):
        self.rng = random.Random(seed)
        self.vivo = vivo
        self.reset()

    def reset(self):
        self.t = 0.0
        self.springs: dict[str, _Spring] = {}
        self.prev_head = None
        self.prev_hip = None
        self.prev_vel = (0.0, 0.0)
        self.prev_vy = 0.0
        self.bun = [_Spring(0.0), _Spring(0.0)]
        self.hem = _Spring(0.0)
        self.squash = _Spring(1.0)
        self.next_blink = self.rng.uniform(1.0, 3.0)
        self.blink_t = -1.0
        self.double = False
        self.saccade = 0.0
        self.next_saccade = self.rng.uniform(1.2, 2.5)

    def cut(self):
        """Corte de plano: Jager cambia de sitio sin que la física lo note
        como un tirón (se conservan muelles, parpadeo y respiración)."""
        self.prev_head = None
        self.prev_hip = None
        self.prev_vel = (0.0, 0.0)
        self.prev_vy = 0.0

    # -- parpadeo ---------------------------------------------------------------
    def _blink(self) -> float:
        if self.t >= self.next_blink and self.blink_t < 0:
            self.blink_t = self.t
            self.double = self.rng.random() < 0.18
        if self.blink_t >= 0:
            k = self.t - self.blink_t
            dur = 0.15
            if k < dur:
                return abs(1 - 2 * k / dur)
            if self.double and k < dur * 2 + 0.06:
                k2 = k - dur - 0.06
                return abs(1 - 2 * k2 / dur) if k2 > 0 else 1.0
            self.blink_t = -1.0
            self.next_blink = self.t + self.rng.uniform(2.2, 5.5)
        return 1.0

    # -- micro-movimiento -----------------------------------------------------
    def _alive(self, p: Pose) -> Pose:
        t = self.t
        n = lambda f, ph, a: a * (0.6 * math.sin(f * t + ph) + 0.4 * math.sin(1.7 * f * t + ph * 2.3))
        return p.copy(
            torso=p.torso + n(0.9, 0.3, 0.9),
            head=p.head + n(0.7, 1.1, 2.0),
            arm_l_up=p.arm_l_up + n(1.1, 2.0, 1.6),
            arm_r_up=p.arm_r_up + n(1.0, 0.7, 1.6),
            arm_l_lo=p.arm_l_lo + n(1.3, 1.5, 2.0),
            arm_r_lo=p.arm_r_lo + n(1.2, 2.9, 2.0),
            hip_lift=p.hip_lift + 1.2 * math.sin(t * 2 * math.pi / 3.4),   # respiración
        )

    # -- paso principal ---------------------------------------------------------
    def step(self, target: Pose, dt: float = 1 / 30, exact=()) -> Pose:
        """exact: articulaciones que deben llegar sin retraso (mano que toca
        algo concreto: una palanca, la mano de otro personaje…)."""
        self.t += dt
        p = self._alive(target) if self.vivo else target

        # sacádicos: la mirada da pequeños saltos cuando no se ordena otra cosa
        if self.vivo and self.t >= self.next_saccade:
            self.saccade = self.rng.uniform(-0.18, 0.18)
            self.next_saccade = self.t + self.rng.uniform(0.8, 2.6)
        p = p.copy(look_x=p.look_x + self.saccade)

        # muelles por articulación
        kw = {}
        for name, (f, z) in SPRINGS.items():
            goal = getattr(p, name)
            sp = self.springs.get(name)
            if sp is None:
                sp = self.springs[name] = _Spring(goal)
            kw[name] = sp.step(goal, f, z, dt)
        for name in exact:
            kw[name] = getattr(target, name)
            if name in self.springs:
                self.springs[name].x, self.springs[name].v = kw[name], 0.0
        p = p.copy(**kw)

        # aceleración de la cabeza -> moño y mechón
        j = world_joints(p)
        head, hip = j["head"], j["hip"]
        unit = HEAD_R * p.scale
        if self.prev_head is None:
            self.prev_head, self.prev_hip = head, hip
        vx = (head[0] - self.prev_head[0]) / dt
        vy = (head[1] - self.prev_head[1]) / dt
        ax = (vx - self.prev_vel[0]) / dt
        ay = (vy - self.prev_vel[1]) / dt
        self.prev_vel = (vx, vy)
        self.prev_head = head
        clamp = lambda v, m: max(-m, min(m, v))
        bx = self.bun[0].step(clamp(-ax / unit * 0.0022, 0.14), 2.6, 0.38, dt)
        by = self.bun[1].step(clamp(-ay / unit * 0.0018, 0.10), 3.0, 0.40, dt)
        bx, by = clamp(bx, 0.16), clamp(by, 0.12)
        mirror = -1 if p.facing == -1 else 1
        rot = math.radians(p.torso + p.head)        # pasar a ejes de la cabeza
        lbx = bx * math.cos(rot) + by * math.sin(rot)
        lby = -bx * math.sin(rot) + by * math.cos(rot)

        # velocidad de la cadera -> bajo de la camiseta
        hvx = (hip[0] - self.prev_hip[0]) / dt
        hvy = (hip[1] - self.prev_hip[1]) / dt
        self.prev_hip = hip
        hem = self.hem.step(clamp(-hvx / p.scale * 0.012, 5.0), 2.2, 0.35, dt)

        # estirar en el aire, aplastar al aterrizar
        air = p.hip_lift > 25
        goal = 1.0 + (clamp(abs(hvy) / p.scale * 0.00045, 0.10) if air else 0.0)
        if self.prev_vy > 220 * p.scale and hvy < 60 * p.scale:      # impacto
            self.squash.v -= min(3.5, self.prev_vy / p.scale * 0.006)
        self.prev_vy = hvy
        sq = self.squash.step(goal, 5.5, 0.35, dt)

        blink = min(p.blink, self._blink()) if self.vivo else p.blink
        return p.copy(bun_x=lbx * mirror, bun_y=lby, hem=hem, squash=max(0.75, min(1.18, sq)),
                      blink=blink)
