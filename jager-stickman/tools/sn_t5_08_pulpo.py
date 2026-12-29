"""Reel T5-08 · «Hay un animal con tres corazones… y la sangre azul» (el pulpo: 3 corazones, hemocianina con cobre,
2/3 de las neuronas en los brazos, cambia de color en menos de un segundo). Formato publicado + estilo nuevo: Jager 2D
y todo lo demás 3D (Blender): el fondo marino, tres corazones que laten, la gota azul, los lingotes de cobre y hierro,
el cerebrito, un brazo que toca a Jager y el pulpo, que es una silueta hasta «El pulpo.»."""
import math
import os

import cairo

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from jager.rig import world_joints
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "vals_oscuro"
CLAVES = ["animal", "tres", "corazones", "sangre", "azul", "branquias", "tercero", "cuerpo", "cobre", "hierro", "neuronas",
          "cabeza", "brazos", "saborean", "color", "segundo", "pulpo", "superpoder"]
ES = os.path.join(F3D, "t4_escenarios")
MAR, OSCURO, LAB = f"{ES}/mar_a", f"{ES}/mar_b", f"{ES}/lab_a"
J = lambda **k: JR(**{**dict(x=810, ground=1975, scale=1.9), **k})
FIJO = lambda f: (lambda ctx, u: f(ctx, 1.0))
CORAZONES = ((300, 1230), (560, 1170), (430, 1450))


def corazones(ctx, lt, s=0.85, entra=None, alpha=1.0):
    for k, (x, y) in enumerate(CORAZONES):
        lat = 1 + 0.08 * max(0, math.sin(lt * 7 + k * 2.1)) ** 4
        e = 1.0 if entra is None else back(win(lt, entra + k * 0.3, entra + 0.4 + k * 0.3))
        if e > 0.02:
            sprite(ctx, "corazon_a", x, y, s * lat * e, alpha=alpha)


def flujo(ctx, lt, a=0.9):
    """Puntitos azules que van de los corazones a las branquias (los dos de arriba) y al cuerpo (el tercero)."""
    ctx.save()
    for k, ((x0, y0), (x1, y1)) in enumerate((((300, 1170), (170, 870)), ((560, 1110), (690, 860)), ((430, 1400), (430, 1750)))):
        for i in range(6):
            u = (lt * 0.8 + i / 6) % 1
            ctx.set_source_rgba(0.3, 0.55, 1.0, a * (1 - u))
            ctx.arc(lerp(x0, x1, u), lerp(y0, y1, u), 12, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def burbujas(ctx, x, y, lt, n=6):
    ctx.save(); ctx.set_line_width(3)
    for k in range(n):
        u = (lt * 0.7 + k / n) % 1.0
        ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - u)); ctx.arc(x + 18 * math.sin(lt * 3 + k * 2), y - u * 500, 6 + 6 * (k % 3), 0, 2 * math.pi); ctx.stroke()
    ctx.restore()


def _sombra_sprite():
    """Sombra desenfocada del pulpo (derivada de pulpo_a.png): lo que se intuye en la penumbra antes de desvelarlo."""
    import json
    from PIL import Image, ImageFilter
    d = os.path.join(F3D, "t4_sprites"); dst = os.path.join(d, "pulpo_sombra.png")
    if os.path.exists(dst):
        return
    a = Image.open(os.path.join(d, "pulpo_a.png")).convert("RGBA").split()[3]
    big = Image.new("L", (a.width + 200, a.height + 200), 0); big.paste(a, (100, 100))
    big = big.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * 0.9))
    out = Image.new("RGBA", big.size, (2, 6, 14, 0)); out.putalpha(big); out.save(dst)
    pj = os.path.join(d, "_puntos.json"); P = json.load(open(pj))
    P["pulpo_sombra"] = {k: [v[0] + 100, v[1] + 100] for k, v in P["pulpo_a"].items()}; json.dump(P, open(pj, "w"), ensure_ascii=False, indent=1)


_sombra_sprite()


def pulpo(ctx, x, y, s, lt, sil=0.0, color="a", alpha=1.0):
    """sil=1: solo la sombra borrosa; 0<sil<1: la sombra se funde con el pulpo iluminado."""
    yy = y + 12 * math.sin(lt * 2)
    if sil > 0:
        for _ in range(2):
            sprite(ctx, "pulpo_sombra", x, yy, s, alpha=alpha * min(1.0, sil * 1.5))
    if sil < 1:
        fr = color if color == "c" else "ab"[int(lt * 3) % 2]
        sprite(ctx, f"pulpo_{fr}", x, yy, s, alpha=alpha * (1 - sil))


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · gancho: en la penumbra, tres corazones latiendo y una sombra detrás
        S(0.0, "Dos", OSCURO,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 3.9)), lerp(1250, 1150, ease(lt / 3.9)), lerp(1.25, 1.12, ease(lt / 3.9))),
          jager=lambda self, lt: (pose("sorpresa" if lt < 2.4 else "flipando", J(), expr="sorprendido" if lt < 2.4 else "flipando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (pulpo(ctx, 360, 1700, 1.3, lt, sil=1.0, alpha=0.85), corazones(ctx, lt, 1.05, entra=0.9)),
          front=lambda self, ctx, lt, jp: burbujas(ctx, world_joints(jp)["head"][0] - 20, world_joints(jp)["head"][1] - 60, lt)),
        # 1 · «Dos corazones mandan la sangre a las branquias, y el tercero, al resto del cuerpo.» — flujo
        S("Dos", "Es azul", MAR,
          barrido=1,
          cam=lambda self, lt: (lerp(500, 540, ease(lt / 4.8)), lerp(1250, 1200, ease(lt / 4.8)), lerp(1.2, 1.12, ease(lt / 4.8))),
          jager=lambda self, lt: (pose("explicar" if lt < 2.6 else "explicar_uno", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (corazones(ctx, lt, 1.2), flujo(ctx, lt))),
        # 2 · «Es azul porque lleva cobre en vez de hierro.» — gota azul; cobre sí, hierro tachado
        S("Es azul", "Y la mayoría", LAB,
          barrido=-1,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 2.7)), 1250, lerp(1.2, 1.28, ease(lt / 2.7))),
          jager=lambda self, lt: (pose("contar", JR(x=820, ground=1950, scale=2.0), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "gota_a", 300, 1180, max(0.02, 1.1 * back(win(lt, 0.0, 0.4)))),
                                         sprite(ctx, "cobre_a", 300, 1600, max(0.02, 1.5 * back(win(lt, 1.2, 1.6)))),
                                         sprite(ctx, "hierro_a", 580, 1600, max(0.02, 1.5 * back(win(lt, 1.9, 2.3))), alpha=1 - 0.5 * ease(win(lt, 2.3, 2.6))))),
        # 3 · «Y la mayoría de sus neuronas no están en la cabeza: están en los brazos, que tocan y saborean por su cuenta.»
        S("Y la mayoría", "Encima,", MAR,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 600, ease(lt / 7)), lerp(1200, 1300, ease(lt / 7)), lerp(1.12, 1.25, ease(lt / 7))),
          jager=lambda self, lt: (pose("senalarse" if lt < 2.3 else ("miedo" if lt < 4.6 else "rascarse"), J(), expr="hablando" if lt < 2.3 else ("asustado" if lt < 4.6 else "confundido"), look_x=-1)
                                  .copy(hip_lift=hop(lt, 4.3, 50)), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "cerebro_a", 400, 1250, max(0.02, 1.4 * back(win(lt, 0.4, 0.8))), alpha=1 - 0.6 * ease(win(lt, 2.0, 2.6))),
                                         sprite(ctx, "pulpo_d", lerp(-600, -80, ease(win(lt, 2.5, 4.2))) + 30 * math.sin(lt * 4), 1640 + 20 * math.sin(lt * 3), 1.6,
                                                sil=1.0, rot=-0.15 + 0.08 * math.sin(lt * 5)))),
        # 4 · «Encima, cambia de color en menos de un segundo.» — destellos de color sobre la silueta
        S("Encima,", "¿El animal?", OSCURO,
          barrido=-1,
          cam=lambda self, lt: (540, lerp(1200, 1250, lt / 3.1), lerp(1.12, 1.2, lt / 3.1)),
          jager=lambda self, lt: (pose("mareado" if lt > 1.6 else "sorpresa", J(), expr="mareado" if lt > 1.6 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: pulpo(ctx, 360, 1720, 1.3, lt, sil=1.0),
          fg=lambda self, ctx, lt: [flash(ctx, lt, 1.0 + k * 0.22, 0.12, 0.25) for k in range(5)]),
        # 5 · «¿El animal?» — la silueta se acerca
        S("¿El animal?", "El pulpo.", OSCURO,
          cam=lambda self, lt: (lerp(540, 430, ease(lt / 1.0)), lerp(1250, 1400, ease(lt / 1.0)), lerp(1.2, 1.4, ease(lt / 1.0))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: pulpo(ctx, 360, 1720, 1.4, lt, sil=1.0)),
        # 6 · REVELACIÓN «El pulpo.» — se ilumina el agua
        S("El pulpo.", "¿Qué", MAR,
          cam=lambda self, lt: (lerp(430, 540, ease_out(min(1, lt))), lerp(1400, 1220, ease_out(min(1, lt))), lerp(1.4, 1.15, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("flipando", J(), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.02, 55)), ()),
          mid=lambda self, ctx, lt, jp: pulpo(ctx, 360, 1720, 1.4, lt, sil=1 - ease(win(lt, 0.0, 0.3))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 7 · tarjeta «¿Qué superpoder suyo querrías?» — el pulpo cambia de color
        S("¿Qué", "Así", MAR,
          cam=lambda self, lt: (540, 1220, lerp(1.15, 1.2, lt / 2.8)),
          jager=lambda self, lt: (pose("pensando", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: pulpo(ctx, 360, 1720, 1.4, lt, color="c" if int(lt * 1.5) % 2 else "a")),
        # 8 · bucle «Así que, la próxima vez que veas uno, piensa:» — vuelven la penumbra y los tres corazones
        S("Así", tm.end + 1, OSCURO,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 3)), lerp(1150, 1250, ease(lt / 3)), lerp(1.12, 1.25, ease(lt / 3))),
          jager=lambda self, lt: (pose("senalar_izq" if lt < 1.6 else "sorpresa", J(), expr="picaro" if lt < 1.6 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (pulpo(ctx, 360, 1700, 1.3, lt, sil=ease(win(lt, 0.0, 1.0)), alpha=0.85),
                                         corazones(ctx, lt, 1.05, entra=1.4))),
    ]


def golpes(tm):
    return [tm.at("tres"), tm.at("El pulpo.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Dos"), portada_st("TRES CORAZONES", 300, 120)),
        (0.0, T("Dos"), portada_st("Y SANGRE AZUL", 450, 130, YEL, 3, None)),
        (T("branquias,"), T("y el"), st("2 → BRANQUIAS", size=110)),
        (T("tercero,"), T("Es azul"), st("1 → CUERPO", size=110, col=WHITE, rot=3, bg=RED)),
        (T("cobre"), T("hierro."), st("COBRE: SÍ", size=130)),
        (T("hierro."), T("Y la mayoría"), st("HIERRO: NO", size=130, col=WHITE, rot=3, bg=RED)),
        (T("cabeza:"), T("están", 1), st("NO EN LA CABEZA", size=100)),
        (T("brazos,"), T("Encima,"), st("¡EN LOS BRAZOS!", size=115, col=WHITE, rot=-3, bg=RED)),
        (T("segundo."), T("¿El animal?"), st("< 1 SEGUNDO", size=140)),
        (T("pulpo."), T("¿Qué"), st("¡EL PULPO!", size=160, col=WHITE, rot=-4, bg=RED)),
        (T("¿Qué"), T("Así"), lambda ctx, u: comment_card(ctx, ["¿QUÉ SUPERPODER", "SUYO QUERRÍAS?"], u)),
        (T("piensa:"), end, st("3 CORAZONES", size=120, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.5, False), 0.25)]
            + [(0.9 + k * 0.3, A_.pop(200, 420, 0.12), 0.35) for k in range(3)]
            + [(T("Dos") + 0.05, A_.whoosh(0.3), 0.3),
               (T("Es azul") + 0.05, A_.whoosh(0.3, False), 0.3),
               (T("Es azul") + 0.05, A_.pop(500, 900, 0.12), 0.35),
               (T("Es azul") + 1.2, A_.tick(), 0.4),
               (T("Es azul") + 1.9, A_.tick(), 0.4),
               (T("Y la mayoría") + 0.05, A_.whoosh(0.3), 0.3),
               (T("Y la mayoría") + 2.6, A_.whoosh(0.8), 0.3),
               (T("Y la mayoría") + 4.3, A_.boom(0.2), 0.3),
               (T("Encima,") + 0.05, A_.whoosh(0.3, False), 0.3)]
            + [(T("Encima,") + 1.0 + k * 0.22, A_.tick(), 0.3) for k in range(5)]
            + [(T("¿El animal?"), A_.whoosh(0.4, False), 0.3),
               (T("El pulpo.") - 0.05, A_.boom(0.4), 0.4),
               (T("¿Qué") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Así") + 0.05, A_.whoosh(0.25, False), 0.3)])
