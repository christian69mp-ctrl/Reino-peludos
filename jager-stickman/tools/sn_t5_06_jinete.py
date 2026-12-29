"""Reel T5-06 · «Este jinete ganó la carrera de su vida… y nunca se enteró» (Frank Hayes, Belmont Park, 1923).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): el hipódromo con tribuna y público, el caballo
con su jinete al galope, los rivales, las vallas, la copa y el jinete en el suelo. El remate («había muerto») se cuenta
con respeto: el jinete cae, y en el desvelo aparece una aureola sobre él."""
import math
import os

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "western_banjo"
CLAVES = ["jinete", "ganó", "carrera", "vida", "enteró", "1923", "profesional", "caballos", "primera", "vallas", "nadie",
          "obstáculo", "adelantó", "meta", "cabeza", "felicitarlo", "silla", "Frank", "Hayes", "muerto", "infarto", "victoria"]
ES = os.path.join(F3D, "t4_escenarios")
HIPO = f"{ES}/hipodromo_a"
J = lambda **k: JR(**{**dict(x=830, ground=1930, scale=1.8), **k})
FIJO = lambda f: (lambda ctx, u: f(ctx, 1.0))
SUELO = 1540                           # la pista, a la altura del caballo


def caballo(ctx, x, lt, s=0.9, quien="caballo", y=SUELO, galope=True, salto=0.0):
    fr = ("a" if int(lt * 8) % 2 == 0 else "b") if galope else "e"
    sprite(ctx, f"{quien}_{fr}", x, y - salto - (abs(math.sin(lt * 8 * math.pi / 2)) * 12 if galope else 0), s)


def vallas(ctx, lt, desfase=0.0, aparecen=None):
    for k in range(3):
        x = 200 + k * 620 - desfase
        if -300 < x < 1400:
            e = 1.0 if aparecen is None else back(win(lt, aparecen + k * 0.25, aparecen + 0.5 + k * 0.25))
            sprite(ctx, "valla_a", x, SUELO + 20, max(0.02, 0.85 * e))


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · gancho: el caballo cruza la meta; Jager lo celebra
        S(0.0, "Nueva", HIPO,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 4.4)), lerp(1300, 1200, ease(lt / 4.4)), lerp(1.25, 1.12, ease(lt / 4.4))),
          jager=lambda self, lt: (pose("celebrar" if lt < 2.8 else "encogerse", J(), expr="feliz" if lt < 2.8 else "nervioso", look_x=-1).copy(hip_lift=hop(lt, 0.9, 45)), ()),
          mid=lambda self, ctx, lt, jp: caballo(ctx, lerp(-250, 650, ease_out(min(1, lt / 2.6))), lt)),
        # 1 · «Nueva York, 1923.» — barrido por la tribuna
        S("Nueva", "No", HIPO,
          barrido=1,
          cam=lambda self, lt: (lerp(400, 680, ease(lt / 2.8)), lerp(950, 1000, ease(lt / 2.8)), 1.35),
          jager=lambda self, lt: (pose("presentar", J(), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: caballo(ctx, 450, lt, galope=False)),
        # 2 · «No era jinete profesional: trabajaba cuidando caballos.»
        S("No", "Era", HIPO,
          barrido=-1,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 3.5)), lerp(1300, 1350, ease(lt / 3.5)), lerp(1.25, 1.35, ease(lt / 3.5))),
          jager=lambda self, lt: (pose("explicar" if lt < 1.7 else "explicar_uno", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: caballo(ctx, 420, lt, galope=False)),
        # 3 · «Era su primera carrera de verdad, con vallas.» — aparecen las vallas
        S("Era", "Casi", HIPO,
          cam=lambda self, lt: (540, 1250, lerp(1.2, 1.12, lt / 3)),
          jager=lambda self, lt: (pose("contar" if lt < 2.0 else "sorpresa", J(), expr="hablando" if lt < 2.0 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (vallas(ctx, lt, 0, aparecen=2.0), caballo(ctx, 360, lt, galope=False))),
        # 4 · «Casi nadie apostaba por su caballo,»
        S("Casi", "pero", HIPO,
          barrido=1,
          cam=lambda self, lt: (lerp(520, 480, lt / 1.9), 1300, lerp(1.3, 1.4, lt / 1.9)),
          jager=lambda self, lt: (pose("encogerse", J(), expr="confundido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (caballo(ctx, 420, lt, galope=False), sprite(ctx, "rival_a", 760, SUELO - 40, 0.75, alpha=0.9))),
        # 5 · «pero saltó cada obstáculo, adelantó a todos y cruzó la meta primero, por una cabeza.» — la carrera
        S("pero", "Cuando", HIPO,
          barrido=-1,
          cam=lambda self, lt: (540, 1250, 1.15),
          jager=lambda self, lt: (pose("celebrar" if lt > 3.6 else "flipando", J(x=880, scale=1.5), expr="feliz" if lt > 3.6 else "flipando", look_x=-1)
                                  .copy(hip_lift=hop(lt, 3.6, 50) + hop(lt, 4.2, 40)), ()),
          mid=lambda self, ctx, lt, jp: (vallas(ctx, lt, (lt * 520) % 620 if lt < 1.8 else 0),
                                         sprite(ctx, f"rival_{'ab'[int(lt * 8) % 2]}", lerp(700, 200, ease(win(lt, 1.6, 3.3))), SUELO - 50, 0.75),
                                         caballo(ctx, lerp(380, 560, ease(win(lt, 1.6, 3.3))), lt,
                                                 salto=180 * max(0, math.sin(math.pi * ((lt * 520 / 620) % 1))) if lt < 1.8 else 0.0))),
        # 6 · «Cuando fueron a felicitarlo, cayó de la silla.» — llega la copa… y el jinete cae
        S("Cuando", "Se llamaba", HIPO,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 500, ease(lt / 3)), lerp(1250, 1350, ease(lt / 3)), lerp(1.15, 1.3, ease(lt / 3))),
          jager=lambda self, lt: (pose("pulgar_arriba" if lt < 1.6 else "sorpresa", J(), expr="feliz" if lt < 1.6 else "asustado", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (caballo(ctx, 420, lt, galope=False, quien="caballo") if lt < 1.6 else sprite(ctx, "caballo_d", 420, SUELO, 0.9),
                                         sprite(ctx, "jockey_a", lerp(470, 380, ease(win(lt, 1.6, 2.1))), lerp(SUELO - 230, SUELO + 120, ease(win(lt, 1.6, 2.1))), 0.9,
                                                rot=lerp(-1.2, 0, ease(win(lt, 1.6, 2.1)))) if lt >= 1.6 else None,
                                         sprite(ctx, "copa_a", 640, 1700, max(0.02, 0.9 * back(win(lt, 0.2, 0.7))))),
          fg=lambda self, ctx, lt: None),
        # 7 · «Se llamaba Frank Hayes,»
        S("Se llamaba", "y había", HIPO,
          cam=lambda self, lt: (500, 1350, lerp(1.3, 1.35, lt / 1.6)),
          jager=lambda self, lt: (pose("pensando", J(), expr="preocupado", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "caballo_d", 420, SUELO, 0.9), sprite(ctx, "jockey_a", 380, SUELO + 120, 0.9))),
        # 8 · REVELACIÓN «y había muerto en plena carrera, de un infarto.» — aureola
        S("y había", "¿Cuenta", HIPO,
          cam=lambda self, lt: (lerp(500, 540, ease(lt / 3)), lerp(1350, 1250, ease(lt / 3)), lerp(1.35, 1.18, ease(lt / 3))),
          jager=lambda self, lt: (pose("flipando" if lt < 1.4 else "triste", J(), expr="flipando" if lt < 1.4 else "triste", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "caballo_d", 420, SUELO, 0.9), sprite(ctx, "jockey_a", 380, SUELO + 120, 0.9),
                                         sprite(ctx, "aureola_a", 500, SUELO + 60 - 70 * ease(win(lt, 0.4, 1.0)) + 8 * math.sin(lt * 3), 1.5,
                                                alpha=ease(win(lt, 0.4, 0.9)))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.42)),
        # 9 · tarjeta «¿Cuenta como victoria?»
        S("¿Cuenta", "Porque", HIPO,
          cam=lambda self, lt: (540, 1250, lerp(1.18, 1.22, lt / 2.2)),
          jager=lambda self, lt: (pose("rascarse", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "caballo_d", 420, SUELO, 0.9), sprite(ctx, "copa_a", 640, 1700, 0.9),
                                         sprite(ctx, "aureola_a", 500, SUELO - 10 + 8 * math.sin(lt * 3), 1.5))),
        # 10 · bucle «Porque sí, pasó de verdad:» — el caballo vuelve a galopar hacia la meta, como en el gancho
        S("Porque", tm.end + 1, HIPO,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 1.9)), lerp(1200, 1300, ease(lt / 1.9)), lerp(1.12, 1.25, ease(lt / 1.9))),
          jager=lambda self, lt: (pose("senalar_izq", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: caballo(ctx, lerp(-300, 250, lt / 1.9), lt)),
    ]


def golpes(tm):
    return [tm.at("meta"), tm.at("muerto")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Nueva"), portada_st("GANÓ LA CARRERA", 300, 120)),
        (0.0, T("Nueva"), portada_st("Y NO SE ENTERÓ", 450, 130, YEL, 3, None)),
        (T("York,"), T("No"), st("NUEVA YORK · 1923", size=100)),
        (T("profesional:"), T("trabajaba"), st("NO ERA JINETE", size=120, col=WHITE, rot=3, bg=RED)),
        (T("caballos."), T("Era"), st("MOZO DE CUADRA", size=110)),
        (T("primera"), T("Casi"), st("1ª CARRERA", size=140)),
        (T("nadie"), T("pero"), st("CUOTA 20 A 1", size=120, col=WHITE, rot=-3, bg=RED)),
        (T("adelantó"), T("meta"), st("¡ADELANTA!", size=130)),
        (T("meta"), T("Cuando"), st("¡GANA!", size=170, col=WHITE, rot=-4, bg=(0.15, 0.55, 0.3))),
        (T("silla."), T("Se llamaba"), st("¿¡QUÉ!?", size=160)),
        (T("Frank"), T("y había"), st("FRANK HAYES", size=130)),
        (T("muerto"), T("¿Cuenta"), st("YA HABÍA MUERTO", size=110, col=WHITE, rot=-3, bg=RED)),
        (T("infarto."), T("¿Cuenta"), st("INFARTO EN CARRERA", size=85, y=480)),
        (T("¿Cuenta"), T("Porque"), lambda ctx, u: comment_card(ctx, ["¿CUENTA COMO", "VICTORIA?"], u)),
        (T("verdad:", 1), end, st("GANÓ SIN SABERLO", size=100, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.5), 0.3),
             (2.4, A_.boom(0.25), 0.3),
             (T("Nueva") + 0.05, A_.whoosh(0.6), 0.3),
             (T("No") + 0.05, A_.whoosh(0.3, False), 0.3)]
            + [(T("Era") + 2.0 + k * 0.25, A_.pop(260, 600, 0.12), 0.35) for k in range(3)]
            + [(T("pero") + 0.05, A_.whoosh(0.3), 0.3)]
            + [(T("pero") + 0.6 + k * 1.19, A_.whoosh(0.3, False), 0.3) for k in range(2)]
            + [(T("meta") - 0.05, A_.boom(0.4), 0.4),
               (T("Cuando") + 0.2, A_.pop(300, 700, 0.15), 0.35),
               (T("silla.") - 0.1, A_.boom(0.3), 0.35),
               (T("muerto") - 0.05, A_.boom(0.35), 0.35),
               (T("¿Cuenta") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Porque") + 0.05, A_.whoosh(0.4), 0.3)])
