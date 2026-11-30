"""Clip de prueba (~12 s) para validar el rig en movimiento."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import (Pose, VideoWriter, blink_at, breathe, draw_jager, paper_background,  # noqa: E402
                   pose, shadow, talk_open, text, walk, world_joints)
from jager.anim import ease_in_out  # noqa: E402
from jager.rig import mix_pose  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "salida", "jager_prueba.mp4")
FPS, DUR = 30, 13.0
GY = 880
base = Pose(x=960, ground=GY, scale=1.8)

# Escenas: (inicio, fin, función que devuelve pose y texto)
def at(t):
    if t < 3.0:                                   # entra andando
        u = t / 3.0
        x = -150 + (960 + 150) * u
        p = walk(base.copy(x=x), t * 0.96, facing=1)
        return p.copy(blink=blink_at(t)), ""
    if t < 3.4:                                   # se gira de frente
        u = (t - 3.0) / 0.4
        return mix_pose(walk(base, 3.3, 1), base, ease_in_out(u)), ""
    if t < 5.2:                                   # saluda
        u = ease_in_out(min(1, (t - 3.4) / 0.35))
        p = mix_pose(base, pose("saludo", base), u)
        p = p.copy(arm_r_lo=p.arm_r_lo + 22 * u * math.sin((t - 3.4) * 14))
        return p.copy(blink=blink_at(t)), "¡Hola! Soy Jager"
    if t < 7.8:                                   # habla
        u = ease_in_out(min(1, (t - 5.2) / 0.4))
        p = mix_pose(pose("saludo", base), pose("presentar", base, expr="hablando"), u)
        p = breathe(p, t)
        return p.copy(mouth_open=talk_open(t), blink=blink_at(t)), "y te voy a contar la historia..."
    if t < 9.6:                                   # piensa
        u = ease_in_out(min(1, (t - 7.8) / 0.45))
        p = mix_pose(pose("presentar", base), pose("pensando", base), u)
        return breathe(p, t).copy(blink=blink_at(t)), "...que nadie te contó"
    if t < 11.3:                                  # sorpresa con rebote
        u = min(1, (t - 9.6) / 0.25)
        p = mix_pose(pose("pensando", base), pose("sorpresa", base), ease_in_out(u))
        hop = max(0.0, 30 * (1 - abs((t - 9.75) / 0.15))) if t < 9.9 else 0
        return p.copy(hip_lift=hop, blink=blink_at(t)), "¿¡Qué!?"
    u = ease_in_out(min(1, (t - 11.3) / 0.4))      # se encoge de hombros
    p = mix_pose(pose("sorpresa", base), pose("encogerse", base), u)
    return breathe(p, t).copy(blink=blink_at(t)), ""


vw = VideoWriter(OUT, fps=FPS)
for f in range(int(DUR * FPS)):
    t = f / FPS
    ctx = vw.context()
    paper_background(ctx, vw.w, vw.h, ground_y=GY + 2)
    p, caption = at(t)
    j = world_joints(p)
    shadow(ctx, j["hip"][0], GY + 4, 110, 0.15)
    draw_jager(ctx, p)
    if caption:
        text(ctx, caption, 960, 1010, 54)
    vw.write()
vw.close()
print("ok", os.path.abspath(OUT))
