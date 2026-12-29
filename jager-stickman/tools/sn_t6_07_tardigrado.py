"""Reel T6-07 · «Este animal viajó al espacio sin traje… y volvió vivo» (tardígrados en FOTON-M3, 2007; Jönsson et al. 2008).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): la órbita con la Tierra, el Sol y las estrellas, la
cápsula FOTON con la muestra pegada por fuera, el tardígrado (andando y en «tonel»), la gota, el musgo y la lupa. El animal es
una silueta hasta «El tardígrado»."""
import math
import os

import cairo

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "lofi_insomnio"
CLAVES = ["espacio", "traje", "vivo", "2007", "cápsula", "Diez", "días", "órbita", "aire", "frío", "radiación", "Sol",
          "agua", "andar", "crías", "seca", "bolita", "todo", "musgo", "tardígrado", "oso"]
ES = os.path.join(F3D, "t4_escenarios")
ORB, CALLE = f"{ES}/orbita_a", f"{ES}/parque_a"
J = lambda **k: JR(**{**dict(x=830, ground=1960, scale=1.9), **k})
CX, CY, CS = 380, 1250, 1.0           # cápsula
TX, TY = CX + 95, CY + 10             # dónde va pegada la muestra


def halo(ctx, x, y, r, a=0.6, col=(0.6, 1.0, 0.8)):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    ctx.save(); ctx.set_source(g); ctx.arc(x, y, r, 0, 7); ctx.fill(); ctx.restore()


def capsula(ctx, lt, x=CX, y=CY, s=CS, muestra=True, sil=1.0):
    yy = y + 14 * math.sin(lt * 1.2)
    sprite(ctx, "capsula_a", x, yy, s, rot=0.05 * math.sin(lt * 0.7))
    if muestra:
        halo(ctx, x + 95 * s, yy + 10 * s, 70 * s, 0.7)
        tardi(ctx, x + 95 * s, yy + 25 * s, 0.12 * s, lt, sil=sil)


def tardi(ctx, x, y, s, lt, sil=0.0, tonel=False, anda=0.0, alpha=1.0):
    bob = 0 if tonel else 6 * s / 0.5 * abs(math.sin(lt * 6)) * anda
    sprite(ctx, "tardigrado_b" if tonel else "tardigrado_a", x, y - bob, max(0.02, s), sil=sil, alpha=alpha)


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    A2 = T("Así que,")
    return [
        # 0 · gancho: la cápsula en órbita con algo diminuto pegado por fuera
        S(0.0, "En 2007,", ORB,
          cam=lambda self, lt: (lerp(520, 480, ease(lt / 4.2)), lerp(1250, 1230, ease(lt / 4.2)), lerp(1.12, 1.22, ease(lt / 4.2))),
          jager=lambda self, lt: (pose("sorpresa", J(), expr="sorprendido", look_x=-1).copy(hip_lift=30 + 15 * math.sin(lt * 1.5)), ()),
          mid=lambda self, ctx, lt, jp: capsula(ctx, lt)),
        # 1 · «En 2007, unos científicos europeos lo pegaron por fuera de una cápsula.» — de cerca a la muestra
        S("En 2007,", "Diez", ORB,
          barrido=1,
          cam=lambda self, lt: (lerp(480, TX, ease(lt / 4.5)), lerp(1230, TY - 40, ease(lt / 4.5)), lerp(1.22, 2.0, ease(lt / 4.5))),
          jager=lambda self, lt: (pose("explicar", J(), expr="hablando", look_x=-1).copy(hip_lift=30 + 15 * math.sin(lt * 1.5)), ()),
          mid=lambda self, ctx, lt, jp: capsula(ctx, lt)),
        # 2 · «Diez días en órbita, sin aire, a un frío brutal y con radiación del Sol.»
        S("Diez", "Al volver,", ORB,
          barrido=-1,
          cam=lambda self, lt: (lerp(560, 520, ease(lt / 5)), lerp(1150, 1250, ease(lt / 5)), lerp(1.05, 1.15, ease(lt / 5))),
          jager=lambda self, lt: (pose("contar" if lt < 3.6 else "miedo", J(), expr="hablando" if lt < 3.6 else "asustado", look_x=-1)
                                  .copy(hip_lift=30 + 15 * math.sin(lt * 1.5)), ()),
          mid=lambda self, ctx, lt, jp: capsula(ctx, lt, x=lerp(260, 460, lt / 5), s=0.85),
          fg=lambda self, ctx, lt: flash(ctx, lt, 4.3, 0.4, 0.5)),
        # 3 · «Al volver, le echaron agua… y se puso a andar.» — de vuelta en la Tierra: tonel, gota y ¡anda!
        S("Al volver,", "Algunos", CALLE,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 430, ease(lt / 3)), lerp(1500, 1650, ease(lt / 3)), lerp(1.3, 1.7, ease(lt / 3))),
          jager=lambda self, lt: (pose("presentar" if lt < 1.8 else "flipando", J(), expr="hablando" if lt < 1.8 else "flipando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (tardi(ctx, 400 + (60 * win(lt, 2.0, 3.1) if lt > 1.9 else 0), 1830, 0.4, lt, sil=1.0, tonel=lt < 1.9, anda=1.0 if lt > 2.0 else 0),
                                         sprite(ctx, "gota_a", 400, lerp(1300, 1800, ease(win(lt, 0.9, 1.5))), 0.45) if 0.9 < lt < 1.55 else None),
          fg=lambda self, ctx, lt: flash(ctx, lt, 1.9, 0.12, 0.3)),
        # 4 · «Algunos hasta tuvieron crías.»
        S("Algunos", "Se seca,", CALLE,
          cam=lambda self, lt: (lerp(430, 470, ease(lt / 2.2)), 1650, lerp(1.7, 1.6, ease(lt / 2.2))),
          jager=lambda self, lt: (pose("celebrar", J(), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (tardi(ctx, 460 + 30 * lt, 1830, 0.4, lt, sil=1.0, anda=1.0),
                                         [tardi(ctx, 330 - k * 80 + 30 * lt, 1890, max(0.02, 0.18 * back(win(lt, 1.0 + k * 0.2, 1.3 + k * 0.2))), lt + k, sil=1.0, anda=1.0)
                                          for k in range(3) if lt > 1.0 + k * 0.2])),
        # 5 · «Se seca, se hace una bolita y aguanta casi todo.»
        S("Se seca,", "Y vive", CALLE,
          barrido=-1,
          cam=lambda self, lt: (lerp(470, 420, ease(lt / 3.5)), lerp(1650, 1700, ease(lt / 3.5)), lerp(1.6, 1.8, ease(lt / 3.5))),
          jager=lambda self, lt: (pose("explicar_uno" if lt < 1.9 else "jarras", J(), expr="hablando" if lt < 1.9 else "chulo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: tardi(ctx, 420, 1830, 0.4 * (1 - 0.25 * ease(win(lt, 0.4, 1.3))), lt, sil=1.0, tonel=lt > 1.3),
          fg=lambda self, ctx, lt: flash(ctx, lt, 1.3, 0.1, 0.3)),
        # 6 · «Y vive en el musgo de tu calle.» — el musgo y la lupa
        S("Y vive", "¿El animal?", CALLE,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 450, ease(lt / 1.8)), lerp(1450, 1600, ease(lt / 1.8)), lerp(1.2, 1.5, ease(lt / 1.8))),
          jager=lambda self, lt: (pose("senalar_abajo", J(), expr="sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "musgo_a", 420, 1930, 1.6),
                                         sprite(ctx, "lupa_a", lerp(700, 460, ease(win(lt, 0.6, 1.5))), lerp(1300, 1620, ease(win(lt, 0.6, 1.5))), 1.1) if lt > 0.6 else None)),
        # 7 · «¿El animal?» — dentro de la lupa, una silueta
        S("¿El animal?", "El tardígrado:", CALLE,
          cam=lambda self, lt: (lerp(450, 430, ease(lt)), lerp(1600, 1620, ease(lt)), lerp(1.5, 1.9, ease(lt))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "musgo_a", 420, 1930, 1.6), sprite(ctx, "lupa_a", 460, 1620, 1.1),
                                         tardi(ctx, 440, 1660, 0.3, lt, sil=1.0, anda=1.0))),
        # 8 · REVELACIÓN «El tardígrado: el oso de agua.» — se ilumina y crece hasta llenar la lupa
        S("El tardígrado:", "¿Lo habías", CALLE,
          cam=lambda self, lt: (lerp(430, 520, ease_out(min(1, lt))), lerp(1620, 1500, ease_out(min(1, lt))), lerp(1.9, 1.35, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("flipando", J(), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.02, 55)), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "musgo_a", 420, 1930, 1.6),
                                         tardi(ctx, 420, 1760, lerp(0.3, 0.7, ease(win(lt, 0.0, 0.6))), lt, sil=1 - ease(win(lt, 0.0, 0.3)), anda=1.0)),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 9 · tarjeta «¿Lo habías visto alguna vez?»
        S("¿Lo habías", A2, CALLE,
          cam=lambda self, lt: (540, 1450, lerp(1.25, 1.3, lt / 2.3)),
          jager=lambda self, lt: (pose("pensando", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "musgo_a", 420, 1930, 1.6), tardi(ctx, 420 + 15 * lt, 1780, 0.65, lt, anda=1.0))),
        # 10 · «Así que, la próxima vez que veas musgo:» — la lupa sobre el musgo… y de vuelta al espacio
        S(A2, T("musgo", 1), CALLE,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 450, ease(lt / 2)), lerp(1450, 1650, ease(lt / 2)), lerp(1.25, 1.7, ease(lt / 2))),
          jager=lambda self, lt: (pose("senalar_izq", J(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "musgo_a", 420, 1930, 1.6), sprite(ctx, "lupa_a", 460, 1620, 1.1),
                                         tardi(ctx, 440, 1660, 0.3, lt, sil=1.0, anda=1.0))),
        S(T("musgo", 1), tm.end + 1, ORB,
          cam=lambda self, lt: (520, 1250, 1.12),
          jager=lambda self, lt: (pose("sorpresa", J(), expr="sorprendido", look_x=-1).copy(hip_lift=30), ()),
          mid=lambda self, ctx, lt, jp: capsula(ctx, lt)),
    ]


def golpes(tm):
    return [tm.at("andar."), tm.at("El tardígrado:")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En 2007,"), portada_st("SOBREVIVIÓ", 300, 140)),
        (0.0, T("En 2007,"), portada_st("AL ESPACIO", 450, 150, YEL, 3, None)),
        (T("2007,"), T("unos"), st("2007", size=180)),
        (T("cápsula."), T("Diez"), st("POR FUERA", size=140, col=WHITE, rot=-4, bg=RED)),
        (T("Diez"), T("sin"), st("10 DÍAS", size=160)),
        (T("aire,"), T("a un"), st("SIN AIRE", size=150)),
        (T("frío"), T("y con"), st("FRÍO BRUTAL", size=130, col=WHITE, rot=3, bg=RED)),
        (T("radiación"), T("Al volver,"), st("RADIACIÓN", size=140)),
        (T("agua…"), T("y se"), st("+ AGUA", size=150)),
        (T("andar."), T("Algunos"), st("¡ANDA!", size=180, col=WHITE, rot=-5, bg=RED)),
        (T("crías."), T("Se seca,"), st("¡CRÍAS!", size=150)),
        (T("bolita"), T("y aguanta"), st("BOLITA", size=150)),
        (T("aguanta"), T("Y vive"), st("AGUANTA CASI TODO", size=95, col=WHITE, rot=-3, bg=RED)),
        (T("calle."), T("¿El animal?"), st("EN TU CALLE", size=130)),
        (T("tardígrado:"), T("el oso"), st("¡TARDÍGRADO!", size=140, col=WHITE, rot=-4, bg=RED)),
        (T("oso"), T("¿Lo habías"), st("EL OSO DE AGUA", size=110)),
        (T("¿Lo habías"), T("Así que,"), lambda ctx, u: comment_card(ctx, ["¿LO HABÍAS", "VISTO?"], u)),
        (T("musgo", 1), end, st("¡AL ESPACIO!", size=140, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.6, False), 0.25),
             (T("En 2007,") + 0.05, A_.whoosh(0.5), 0.3),
             (T("cápsula.") + 0.05, A_.pop(400, 900, 0.12), 0.35),
             (T("Diez") + 0.05, A_.whoosh(0.4, False), 0.3),
             (T("Sol.") - 0.05, A_.boom(0.4), 0.35),
             (T("Al volver,") + 0.05, A_.whoosh(0.4), 0.3),
             (T("Al volver,") + 1.5, A_.pop(900, 500, 0.1), 0.35),
             (T("andar.") - 0.05, A_.boom(0.25), 0.35)]
            + [(T("Algunos") + 1.0 + k * 0.2, A_.pop(800, 1200, 0.06), 0.25) for k in range(3)]
            + [(T("Se seca,") + 0.05, A_.whoosh(0.3, False), 0.3),
               (T("Se seca,") + 1.3, A_.pop(500, 250, 0.12), 0.35),
               (T("Y vive") + 0.05, A_.whoosh(0.3), 0.3),
               (T("Y vive") + 0.7, A_.whoosh(0.5, False), 0.3),
               (T("¿El animal?"), A_.whoosh(0.4, False), 0.3),
               (T("El tardígrado:") - 0.05, A_.boom(0.4), 0.45),
               (T("¿Lo habías") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Así que,") + 0.05, A_.whoosh(0.25, False), 0.3),
               (T("musgo", 1) + 0.02, A_.whoosh(0.4), 0.3)])
