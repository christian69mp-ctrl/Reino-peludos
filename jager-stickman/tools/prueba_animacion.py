"""Clip de prueba (~27 s): ropa, capas, física secundaria y gestos."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import (Animador, Pose, VideoWriter, clap, dance, draw_jager,  # noqa: E402
                   gesticulate, jump, laugh, paper_background, pose, run, shadow, text, walk,
                   walk_offset, world_joints)
from jager.anim import ease_in_out  # noqa: E402
from jager.rig import mix_pose  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "salida", "jager_prueba.mp4")
FPS = 30
GY = 900
S = 2.0
B = Pose(x=960, ground=GY, scale=S)
WALK_RATE = 1.2                                   # ciclos por segundo (2,4 pasos/s)
X0 = 960 - walk_offset(3.0 * WALK_RATE, scale=S)  # entra y se para justo en el centro


def blend(a, b, u, dur=0.35):
    return mix_pose(a, b, ease_in_out(u / dur))


def entrada(u):
    ph = u * WALK_RATE
    p = walk(B.copy(x=X0 + walk_offset(ph, scale=S)), ph, 1)
    return p


def salida(u):
    ph = u * 1.3
    return run(B.copy(x=960 + walk_offset(ph, "run", scale=S), expr="feliz"), ph, 1)


# (inicio, duración, texto, función(t local) -> Pose objetivo)
SCENES = [
    (0.0, 3.0, "", entrada),
    (3.0, 2.0, "¡Ey! Soy Jager", lambda u: blend(walk(B, 3.0 * WALK_RATE, 1), pose("saludo", B), u)
     .copy(arm_r_lo=48 + 24 * math.sin(u * 13) * min(1, u / 0.35))),
    (5.0, 4.5, "y hoy te cuento algo que nadie te contó...",
     lambda u: gesticulate(B, u, seed=2, every=1.4)),
    (9.5, 0.9, "Mira mi camiseta", lambda u: pose("senalarse", B)),
    (10.4, 2.4, "NATOS Y WAOR · 69", lambda u: B.copy(facing=2, arm_l_up=-35, arm_r_up=35,
                                                     arm_l_lo=-40, arm_r_lo=40)),
    (12.8, 1.4, "", lambda u: pose("chulo", B)),
    (14.2, 1.5, "¿¡En serio!?", lambda u: pose("flipando", B)),
    (15.7, 1.4, "", lambda u: pose("facepalm", B)),
    (17.1, 1.6, "jajaja", lambda u: laugh(B, u)),
    (18.7, 1.4, "", lambda u: jump(B.copy(expr="feliz"), min(1, u / 1.2))),
    (20.1, 1.6, "", lambda u: clap(B, u)),
    (21.7, 2.6, "¡Dale a like!", lambda u: dance(B, u) if u < 1.7 else pose("pulgar_arriba", B)),
    (24.3, 2.2, "", salida),
]
DUR = SCENES[-1][0] + SCENES[-1][1]

anim = Animador()
vw = VideoWriter(OUT, fps=FPS)
for f in range(int(DUR * FPS)):
    t = f / FPS
    t0, d, cap, fn = [s for s in SCENES if s[0] <= t][-1]
    p = anim.step(fn(min(t - t0, d)), 1 / FPS)
    ctx = vw.context()
    paper_background(ctx, vw.w, vw.h, ground_y=GY + 2)
    j = world_joints(p)
    k = 1 / (1 + p.hip_lift / 120)               # la sombra encoge al saltar
    shadow(ctx, j["hip"][0], GY + 4, 120 * k, 0.16 * k)
    draw_jager(ctx, p)
    if cap:
        text(ctx, cap, 960, 1020, 56)
    vw.write()
vw.close()
print("ok", os.path.abspath(OUT))
