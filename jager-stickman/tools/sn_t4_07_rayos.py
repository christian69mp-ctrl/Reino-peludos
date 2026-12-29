"""Reel T4-07 · «A este hombre le pasó siete veces algo que a ti no te va a pasar nunca» (Roy Sullivan, 7 rayos).
Formato publicado + estilo nuevo: Jager 2D (de guardabosques) y todo lo demás 3D (Blender): pinar de Virginia con
tormenta, torre de vigilancia, nubarrones, rayos, llamas, bota agujereada, sombrero y copa.
Sin stock ni tarjeta «?»: hasta «siete rayos» solo se ven los fogonazos y lo que deja cada uno (cejas humeando, pelo
ardiendo, bota agujereada); en el remate caen los siete rayos 3D seguidos con el contador."""
import math
import os

import cairo

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from jager.poses import run, walk
from jager.rig import HEAD_R, world_joints
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, en_cabeza, en_mano, escena_factory, flash, hop, portada_st, sprite, sprite_mov, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "western_banjo"
CLAVES = ["siete", "veces", "nunca", "guardabosques", "virginia", "1942", "1977", "cejas", "pelo", "zapato", "sobrevivió",
          "tormenta", "roy", "sullivan", "rayos", "récord", "guinness", "lado", "nubes", "negras"]
ES = os.path.join(F3D, "t4_escenarios")
BOSQUE, CIELO = f"{ES}/bosque_a", f"{ES}/bosque_b"
J = lambda **k: JR(**{**dict(x=640, ground=1960, scale=2.1), **k})


def sombrero(ctx, jp):
    en_cabeza(ctx, jp, "sombrero_a", 0.75, dy=8)


def llamas(ctx, jp, lt):
    """Pelo ardiendo: llama 3D (dos tomas alternas) sumada con brillo."""
    nm = "llama_a" if int(lt * 12) % 2 else "llama_b"; s = 2.0 + 0.15 * math.sin(lt * 30)
    en_cabeza(ctx, jp, nm, s, dy=25)
    ctx.save(); ctx.push_group(); en_cabeza(ctx, jp, nm, s * 1.15, dy=25); g = ctx.pop_group()
    ctx.set_operator(cairo.OPERATOR_ADD); ctx.set_source(g); ctx.paint_with_alpha(0.3); ctx.restore()


def humo(ctx, lt, x, y, n=6, s=1.0):
    for k in range(n):
        f = (lt * 0.8 + k / n) % 1
        ctx.arc(x + math.sin(k * 2.1 + lt * 2) * 30 * f * s, y - f * 260 * s, (18 + f * 60) * s, 0, 2 * math.pi)
        ctx.set_source_rgba(0.3, 0.3, 0.32, 0.5 * (1 - f)); ctx.fill()


def nube(ctx, lt, x, y, s=1.4, k=0, luz=False):
    sprite(ctx, "nube_b" if luz else ("nube_a" if k % 2 == 0 else "nube_b"), x + math.sin(lt * 0.6 + k) * 25, y, s)


def cae_rayo(ctx, lt, t0, x, y_suelo, s=1.3, d=0.16):
    """Un rayo 3D que cae en x hasta y_suelo, visible d segundos, con resplandor."""
    if t0 <= lt < t0 + d:
        u = (lt - t0) / d
        ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)   # el rayo brilla
        for r, a in ((1.0, 0.95), (1.08, 0.35)):
            sprite(ctx, "rayo_a" if int(t0 * 10) % 2 else "rayo_b", x, y_suelo, s * r, alpha=a * (1 - u * 0.6))
        ctx.restore()


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    rayos7 = [T("siete", 1) + k * 0.17 for k in range(7)]
    return [
        # 0 · «A este hombre le pasó siete veces algo que a ti no te va a pasar nunca.» — nubarrón, fogonazo, Jager humeando
        S(0.0, "Era guardabosques", BOSQUE,
          cam=lambda self, lt: (lerp(560, 520, ease(lt / 4.5)), lerp(1060, 1000, ease(lt / 4.5)), lerp(1.2, 1.32, ease(lt / 4.5))),
          jager=lambda self, lt: (pose("miedo" if lt > 1.3 else "mirar_lejos", J(), expr="mareado" if lt > 1.3 else "pensativo", look_x=0).copy(hip_lift=hop(lt, 1.3, 40)), ()),
          mid=lambda self, ctx, lt, jp: nube(ctx, lt, 600, 820, 1.5),
          front=lambda self, ctx, lt, jp: (sombrero(ctx, jp), humo(ctx, lt, world_joints(jp)["head"][0], world_joints(jp)["head"][1] - 60) if lt > 1.3 else None),
          fg=lambda self, ctx, lt: flash(ctx, lt, 1.25, 0.2, 0.95)),
        # 1 · «Era guardabosques en Virginia.» — Jager con el sombrero ante la torre de vigilancia
        S("Era guardabosques", "Entre 1942", BOSQUE,
          barrido=1,
          cam=lambda self, lt: (lerp(700, 760, ease(lt / 1.9)), lerp(900, 860, ease(lt / 1.9)), 1.15),
          jager=lambda self, lt: (pose("presentar", J(x=430), expr="feliz", look_x=1), ()),
          front=lambda self, ctx, lt, jp: sombrero(ctx, jp)),
        # 2 · «Entre 1942 y 1977,» — Jager patrulla el sendero; pasan los años
        S("Entre 1942", "le quemó", BOSQUE,
          cam=lambda self, lt: (lerp(460, 620, ease(lt / 3.7)), 1050, 1.18),
          jager=lambda self, lt: (walk(pose("reposo", J(x=lerp(320, 760, lt / 3.7))), lt * 1.3, 1).copy(expr="neutral"), ()),
          mid=lambda self, ctx, lt, jp: [nube(ctx, lt, 200 + k * 420 + lt * 40, 760 + k * 40, 1.1, k) for k in range(3)],
          front=lambda self, ctx, lt, jp: sombrero(ctx, jp)),
        # 3 · «le quemó las cejas,» — fogonazo: cejas humeando
        S("le quemó", "le prendió", BOSQUE,
          cam=lambda self, lt: (600, lerp(1120, 1080, ease(lt / 1.2)), lerp(1.9, 1.7, ease(lt / 1.2))),
          jager=lambda self, lt: (pose("sorpresa", J(), expr="asustado", look_x=0), ()),
          front=lambda self, ctx, lt, jp: (sombrero(ctx, jp), humo(ctx, lt, world_joints(jp)["head"][0], world_joints(jp)["head"][1] - 20, 5, 0.6)),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.0, 0.25, 0.95)),
        # 4 · «le prendió el pelo dos veces» — fogonazo: pelo en llamas (dos fogonazos), corre
        S("le prendió", "y le agujereó", BOSQUE,
          barrido=-1,
          cam=lambda self, lt: (lerp(480, 640, ease(lt / 1.8)), 1060, 1.25),
          jager=lambda self, lt: (run(pose("reposo", J(x=lerp(380, 800, lt / 1.8))), lt * 2.6, 1).copy(expr="gritando"), ()),
          front=lambda self, ctx, lt, jp: llamas(ctx, jp, lt),
          fg=lambda self, ctx, lt: (flash(ctx, lt, 0.0, 0.2, 0.9), flash(ctx, lt, 1.0, 0.2, 0.9))),
        # 5 · «y le agujereó un zapato.» — fogonazo: la bota sale volando, humeando
        S("y le agujereó", "Y sobrevivió", BOSQUE,
          cam=lambda self, lt: (560, lerp(1300, 1250, ease(lt / 1.7)), 1.45),
          jager=lambda self, lt: (pose("sorpresa", J(), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.15, 60)), ()),
          front=lambda self, ctx, lt, jp: (sombrero(ctx, jp),
                                           sprite(ctx, "zapato_a", lerp(620, 360, ease_out(min(1, lt / 0.8))), 1960 - 400 * math.sin(math.pi * min(1, lt / 0.8)), 1.3, rot=lt * 6 * (lt < 0.8)),
                                           humo(ctx, lt, lerp(620, 360, ease_out(min(1, lt / 0.8))) - 40, 1920 - 400 * math.sin(math.pi * min(1, lt / 0.8)), 4, 0.5)),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.05, 0.2, 0.9)),
        # 6 · «Y sobrevivió siempre.» — pulgar arriba, chamuscado y con humo
        S("Y sobrevivió", "La gente", BOSQUE,
          barrido=1,
          cam=lambda self, lt: (lerp(600, 560, ease(lt / 1.7)), 1040, lerp(1.35, 1.25, ease(lt / 1.7))),
          jager=lambda self, lt: (pose("pulgar_arriba", J(), expr="chulo", look_x=0), ()),
          front=lambda self, ctx, lt, jp: (sombrero(ctx, jp), humo(ctx, lt, world_joints(jp)["head"][0], world_joints(jp)["head"][1] - 80, 4, 0.8))),
        # 7 · «La gente no quería ponerse a su lado cuando había tormenta.» — los niños se apartan de él bajo el nubarrón
        S("La gente", "Se llamaba", BOSQUE,
          cam=lambda self, lt: (540, lerp(1000, 960, ease(lt / 3.3)), 1.08),
          jager=lambda self, lt: (pose("triste", J(x=540), expr="triste", look_x=0), ()),
          mid=lambda self, ctx, lt, jp: (nube(ctx, lt, 540, 700, 1.3),
                                         sprite(ctx, "nina_pie", lerp(380, 60, ease(win(lt, 0.4, 1.6))), 1940, 0.6, True),
                                         sprite(ctx, "nino_pie", lerp(720, 1030, ease(win(lt, 0.6, 1.8))), 1950, 0.65)),
          front=lambda self, ctx, lt, jp: sombrero(ctx, jp)),
        # 8 · REVELACIÓN «Se llamaba Roy Sullivan, y le cayeron siete rayos.» — caen los siete rayos 3D, uno tras otro
        S("Se llamaba", "El récord", CIELO,
          barrido=-1,
          cam=lambda self, lt: (540, lerp(980, 1020, ease(lt / 3.6)), lerp(1.05, 1.15, ease(lt / 3.6)) + 0.02 * math.sin(lt * 50) * (rayos7[0] - self.t0 <= lt)),
          jager=lambda self, lt: (pose("victoria" if lt < rayos7[0] - self.t0 else ("flipando" if int(lt * 12) % 2 else "miedo"), J(x=560, ground=1960),
                                       expr="chulo" if lt < rayos7[0] - self.t0 else "mareado", look_x=0), ()),
          mid=lambda self, ctx, lt, jp: nube(ctx, lt, 560, 560, 1.6, luz=rayos7[0] - self.t0 <= lt),
          front=lambda self, ctx, lt, jp: (sombrero(ctx, jp),
                                           [cae_rayo(ctx, lt, t - self.t0, 560 + (k % 3 - 1) * 20, world_joints(jp)["head"][1] - 30, 1.0) for k, t in enumerate(rayos7)]),
          fg=lambda self, ctx, lt: [flash(ctx, lt, t - self.t0, 0.07, 0.4) for t in rayos7]),
        # 9 · «El récord Guinness sigue siendo suyo.» — copa en la mano, chamuscado
        S("El récord", "¿Te pondrías", BOSQUE,
          cam=lambda self, lt: (lerp(620, 580, ease(lt / 2)), 1040, 1.3),
          jager=lambda self, lt: (pose("victoria", J(), expr="feliz", look_x=0), ()),
          front=lambda self, ctx, lt, jp: (sombrero(ctx, jp), en_mano(ctx, jp, "copa_a", 1.5 * back(win(lt, 0.1, 0.45)) + 0.001, lado="r"),
                                           humo(ctx, lt, world_joints(jp)["head"][0], world_joints(jp)["head"][1] - 80, 3, 0.6))),
        # 10 · «¿Te pondrías a su lado? Comenta.» — el nubarrón le sigue a todas partes
        S("¿Te pondrías", "Así que,", BOSQUE,
          cam=lambda self, lt: (540, 1000, 1.1),
          jager=lambda self, lt: (walk(pose("reposo", J(x=lerp(400, 680, lt / 2.2))), lt * 1.3, 1).copy(expr="nervioso"), ()),
          mid=lambda self, ctx, lt, jp: nube(ctx, lt, lerp(400, 680, lt / 2.2), 900, 1.0),
          front=lambda self, ctx, lt, jp: sombrero(ctx, jp)),
        # 11 · bucle «Así que, si ves nubes negras, recuerda:» — se juntan las nubes sobre él, como al principio
        S("Así que,", tm.end + 1, BOSQUE,
          barrido=1,
          cam=lambda self, lt: (lerp(580, 560, ease(lt / 3)), 1060, 1.2),
          jager=lambda self, lt: (pose("mirar_lejos", J(), expr="pensativo", look_x=0), ()),
          mid=lambda self, ctx, lt, jp: [nube(ctx, lt, lerp(-300 + k * 1500, 600, ease(min(1, lt / 2.5))), 820 + k * 20, 1.5 - k * 0.3, k) for k in range(2)],
          front=lambda self, ctx, lt, jp: sombrero(ctx, jp)),
    ]


def golpes(tm):
    return [tm.at("cejas,"), tm.at("siete", 1)]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    r0 = T("siete", 1)
    return ([
        (0.0, T("Era guardabosques"), portada_st("LE PASÓ 7 VECES", 300, 120)),
        (0.0, T("Era guardabosques"), portada_st("A TI, NUNCA", 450, 140, YEL, 3, None)),
        (T("Era guardabosques"), T("Entre 1942"), st("GUARDABOSQUES", size=110)),
        (T("Entre 1942"), T("y 1977,"), st("1942", size=190)),
        (T("y 1977,"), T("le quemó"), st("1977", size=190, col=WHITE, rot=3, bg=RED)),
        (T("cejas,"), T("le prendió"), st("¡LAS CEJAS!", size=130)),
        (T("pelo"), T("y le agujereó"), st("¡EL PELO! ×2", size=120, col=WHITE, rot=3, bg=RED)),
        (T("zapato."), T("Y sobrevivió"), st("¡LA BOTA!", size=140)),
        (T("sobrevivió"), T("La gente"), st("SOBREVIVIÓ", size=130, col=WHITE, rot=-3, bg=(0.15, 0.55, 0.3))),
        (T("tormenta."), T("Se llamaba"), st("¡LEJOS DE ÉL!", size=120)),
        (T("Roy"), r0, st("ROY SULLIVAN", size=120, col=WHITE, rot=-3, bg=(0.15, 0.25, 0.5))),
        (T("récord"), T("¿Te pondrías"), st("RÉCORD MUNDIAL", size=110)),
        (T("¿Te pondrías"), T("Así que,"), lambda ctx, u: comment_card(ctx, ["¿TE PONDRÍAS", "A SU LADO?"], u)),
        (T("Así que,"), end, st("7 RAYOS", size=170, col=WHITE, bg=RED)),
    ] + [(r0 + k * 0.17, (r0 + (k + 1) * 0.17) if k < 6 else T("El récord"), (lambda f: (lambda ctx, u: f(ctx, 1.0)))(st(f"{k + 1} RAYO" + ("S" if k else ""), size=150 + k * 8, col=WHITE, rot=(-3, 3)[k % 2], bg=RED)))
         for k in range(7)])


def sfx(tm):
    T = tm.at
    r0 = T("siete", 1)
    return ([(1.25, A_.boom(0.5), 0.45),
             (T("Era guardabosques") + 0.1, A_.whoosh(0.25), 0.25),
             (T("le quemó"), A_.boom(0.35), 0.4), (T("le prendió"), A_.boom(0.35), 0.35), (T("le prendió") + 1.0, A_.boom(0.3), 0.3),
             (T("y le agujereó") + 0.05, A_.boom(0.3), 0.35), (T("y le agujereó") + 0.1, A_.whoosh(0.4), 0.3),
             (T("Y sobrevivió") + 0.1, A_.pop(500, 1200, 0.08), 0.35),
             (T("La gente") + 0.4, A_.whoosh(0.5, False), 0.25),
             (T("Se llamaba") + 0.1, A_.whoosh(0.25, False), 0.3)]
            + [(r0 + k * 0.17, A_.boom(0.18), 0.3) for k in range(7)]
            + [(T("El récord") + 0.15, A_.pop(600, 1400, 0.08), 0.4),
               (T("Así que,") + 0.1, A_.whoosh(0.25, False), 0.3)])
