"""Clip de prueba (~24 s) para validar el rig, la ropa y los gestos."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import (Pose, VideoWriter, blink_at, breathe, clap, dance, draw_jager,  # noqa: E402
                   gesticulate, jump, laugh, paper_background, pose, shadow, text, walk,
                   world_joints)
from jager.anim import ease_in_out  # noqa: E402
from jager.rig import mix_pose  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "salida", "jager_prueba.mp4")
FPS = 30
GY = 900
B = Pose(x=960, ground=GY, scale=2.0)


def blend(a, b, t0, t, dur=0.35):
    return mix_pose(a, b, ease_in_out((t - t0) / dur))


# (inicio, duración, texto, función(t local) -> Pose)
SCENES = [
    (0.0, 3.0, "", lambda u: walk(B.copy(x=-150 + 1110 * u / 3.0), u * 0.9, 1)),
    (3.0, 2.0, "¡Ey! Soy Jager", lambda u: blend(walk(B, 0, 1), pose("saludo", B), 0, u).copy(
        arm_r_lo=48 + 22 * math.sin(u * 14) * min(1, u / 0.35))),
    (5.0, 4.5, "y hoy te cuento algo que nadie te contó...",
     lambda u: gesticulate(B, u, seed=2, every=1.4)),
    (9.5, 2.0, "Mira mi camiseta", lambda u: blend(pose("senalarse", B), B.copy(facing=2), 0.6, u,
                                                   0.25) if u > 0.6 else pose("senalarse", B)),
    (11.5, 1.6, "NATOS Y WAOR · 69", lambda u: breathe(B.copy(facing=2, arm_l_up=-40, arm_r_up=40,
                                                             arm_l_lo=-30, arm_r_lo=30), u)),
    (13.1, 1.5, "", lambda u: blend(B.copy(facing=2), pose("chulo", B), 0, u, 0.25)),
    (14.6, 1.5, "¿¡En serio!?", lambda u: blend(pose("chulo", B), pose("flipando", B), 0, u, 0.2)),
    (16.1, 1.3, "", lambda u: blend(pose("flipando", B), pose("facepalm", B), 0, u, 0.3)),
    (17.4, 1.6, "jajaja", lambda u: laugh(B, u)),
    (19.0, 1.2, "", lambda u: jump(B.copy(expr="feliz"), u / 1.2)),
    (20.2, 1.5, "", lambda u: clap(B, u)),
    (21.7, 2.4, "¡Dale a like!", lambda u: dance(B, u) if u < 1.6 else
     blend(dance(B, 1.6), pose("pulgar_arriba", B), 1.6, u, 0.3)),
]
DUR = SCENES[-1][0] + SCENES[-1][1] + 0.6

vw = VideoWriter(OUT, fps=FPS)
for f in range(int(DUR * FPS)):
    t = f / FPS
    sc = [s for s in SCENES if s[0] <= t] or SCENES[:1]
    t0, d, cap, fn = sc[-1]
    p = fn(min(t - t0, d))
    p = p.copy(blink=min(p.blink, blink_at(t)))
    ctx = vw.context()
    paper_background(ctx, vw.w, vw.h, ground_y=GY + 2)
    shadow(ctx, world_joints(p)["hip"][0], GY + 4, 120, 0.15)
    draw_jager(ctx, p)
    if cap:
        text(ctx, cap, 960, 1020, 56)
    vw.write()
vw.close()
print("ok", os.path.abspath(OUT))
