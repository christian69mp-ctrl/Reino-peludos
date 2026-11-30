"""Utilidades compartidas por los bloques del vídeo 3."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import Pose, pose, reach, world_joints  # noqa: E402,F401
from jager import audio as S  # noqa: E402
from jager import montaje as M  # noqa: E402
from jager.extras import draw_extra  # noqa: E402
from jager.fx import GOLD, back, ease_out, lerp, pop_text, shake_offset, win  # noqa: E402
from jager.montaje import Scene, montar, stills  # noqa: E402

M.MUSIC = "swing_jugueteria"

ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")
ARMS = ARM_R + ARM_L


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def hold(p, side, x, y):
    return reach(p, side, (x, y))


def titulo(num, nombre, bg, t1, B=Pose(x=560, ground=900, scale=2.0), expr="feliz", name="saludo", col=(1, 1, 1)):
    class T(Scene):
        t0, trans = 0.0, "open"

        def jager(self, lt):
            return pose(name, B, expr=expr), ()

        def bg(self, ctx, lt):
            bg(ctx, lt)

        def cam(self, lt):
            return 960, 540, lerp(1.2, 1.0, ease_out(win(lt, 0, 0.5))), shake_offset(lt, 8 * (1 - win(lt, 0, 0.35)))

        def ui(self, ctx, lt, jp):
            pop_text(ctx, f"Nº {num}", 1300, 230, win(lt, 0.05, 0.5), 170, GOLD, 14, -5)
            lines = nombre.split("\n")
            for i, s in enumerate(lines):
                pop_text(ctx, s, 1300, 430 + i * 110, win(lt, 1.0 + i * 0.15, 1.4 + i * 0.15), 96, col, 12, -3)

        def sfx(self):
            return [(0.05, S.boom(), 0.9), (1.0, S.pop(), 0.6)]
    T.t1 = t1
    return T()


def kid(ctx, x, ground, lt, s=1.1, facing=1, expr="feliz", name=None, kind="basico", bob=0.0, **kw):
    p = Pose(x=x, ground=ground, scale=s, facing=facing, expr=expr, **kw)
    if name:
        p = pose(name, p, expr=expr)
    if bob:
        p = p.copy(hip_lift=abs(math.sin(lt * bob)) * 12)
    draw_extra(ctx, p, kind)
    return p


def main(BLOQUES):
    name = sys.argv[1]
    voice, out, scenes = BLOQUES[name]
    if "--stills" in sys.argv:
        i = sys.argv.index("--stills")
        stills(scenes, voice, [float(x) for x in sys.argv[i + 1].split(",")], sys.argv[i + 2])
    else:
        print(montar(scenes, voice, out))
