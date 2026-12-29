"""Reel T6-05 · «Este hombre empezó a hacer algo en 1922… y no paró hasta 1990» (Charles Osborne, el hipo más largo, Guinness).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): la granja, el granjero (de pie, levantando y dando
un respingo), el cerdo enorme, el calendario de pared, el vaso de agua, la tarta de boda y los ocho hijos. Lo que no podía
parar se guarda hasta «El hipo.»: antes solo se ven los respingos; en el desvelo salen los «¡HIP!» por todas partes."""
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
CLAVES = ["1922", "1990", "Sesenta", "ocho", "años", "granja", "cerdo", "enorme", "sustos", "agua", "médicos", "Nada",
          "casó", "hijos", "récord", "cuatrocientos", "millones", "Charles", "Osborne", "hipo"]
ES = os.path.join(F3D, "t4_escenarios")
GRANJA, LAB = f"{ES}/granja_a", f"{ES}/lab_a"
J = lambda **k: JR(**{**dict(x=830, ground=1950, scale=1.9), **k})
G_S = 0.95


def respingo(lt, periodo=1.3, fase=0.0):
    """0..1: pequeño salto periódico (el hipo, sin decirlo)."""
    u = ((lt + fase) % periodo) / periodo
    return math.sin(u / 0.18 * math.pi) if u < 0.18 else 0.0


def granjero(ctx, x, y, s, lt, sil=0.0, periodo=1.3, fr=None):
    r = respingo(lt, periodo)
    sprite(ctx, f"granjero_{fr or ('c' if r > 0.3 else 'a')}", x, y - 70 * s * r, s, sil=sil)


def calendario(ctx, x, y, s, anio, giro=0.0):
    sprite(ctx, "calendario_a", x, y, s, rot=giro)
    st(str(int(anio)), x, y - 40 * s, int(95 * s), WHITE, 0, RED)(ctx, 1.0)


def hips(ctx, lt, n=9):
    for k in range(n):
        u = lt - k * 0.12
        if u > 0:
            a = k * 2.4
            x = 540 + math.cos(a) * (160 + 40 * k); y = 1000 + math.sin(a) * (120 + 50 * k) - u * 40
            st("¡HIP!", x, y, 70 + 10 * (k % 3), YEL if k % 2 else WHITE, -10 + 20 * (k % 2), RED if k % 3 == 0 else None)(ctx, min(1, u * 3))


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · gancho: el granjero en silueta dando respingos; el calendario salta de 1922 a 1990
        S(0.0, "Sesenta", GRANJA,
          cam=lambda self, lt: (lerp(540, 510, ease(lt / 6.8)), lerp(1300, 1250, ease(lt / 6.8)), lerp(1.25, 1.15, ease(lt / 6.8))),
          jager=lambda self, lt: (pose("senalar" if lt < 3.6 else "flipando", J(), expr="hablando" if lt < 3.6 else "flipando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (granjero(ctx, 330, 1920, G_S, lt, sil=1.0),
                                         calendario(ctx, 640, 1200, 1.3, 1922 if lt < 3.9 else lerp(1922, 1990, ease(win(lt, 3.9, 5.2)))))),
        # 1 · «Sesenta y ocho años sin parar.» — el calendario pasa hojas sin parar
        S("Sesenta", "Empezó un", GRANJA,
          barrido=1,
          cam=lambda self, lt: (540, lerp(1250, 1200, ease(lt / 2.5)), lerp(1.2, 1.3, ease(lt / 2.5))),
          jager=lambda self, lt: (pose("mareado", J(), expr="mareado", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: calendario(ctx, 420, 1300, 1.4, 1922 + (lt * 30) % 68, 0.08 * math.sin(lt * 20))),
        # 2 · «Empezó un día en su granja, levantando un cerdo enorme.» — y ¡respingo!: el cerdo al suelo
        S("Empezó un", "Probó", GRANJA,
          barrido=-1,
          cam=lambda self, lt: (lerp(500, 460, ease(lt / 3.6)), lerp(1400, 1350, ease(lt / 3.6)), lerp(1.3, 1.4, ease(lt / 3.6))),
          jager=lambda self, lt: (pose("presentar" if lt < 2.6 else "sorpresa", J(), expr="hablando" if lt < 2.6 else "sorprendido", look_x=-1)
                                  .copy(hip_lift=hop(lt, 2.75, 40)), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "granjero_b" if lt < 2.7 else ("granjero_c" if lt < 3.1 else "granjero_a"), 360,
                                                1920 - (60 if 2.7 < lt < 3.1 else 0), G_S),
                                         sprite(ctx, "cerdo_a", 360 + (0 if lt < 2.7 else 120 * ease(win(lt, 2.7, 3.2))),
                                                lerp(1920, 1330, ease(win(lt, 1.6, 2.4))) if lt < 2.7 else lerp(1330, 1960, ease(win(lt, 2.7, 3.1))),
                                                0.9, rot=0 if lt < 2.7 else 0.6 * win(lt, 2.7, 3.1))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 2.75, 0.08, 0.3)),
        # 3 · «Probó de todo: sustos, agua, médicos de medio país.»
        S("Probó", "Nada", GRANJA,
          barrido=1,
          cam=lambda self, lt: (lerp(460, 540, ease(lt / 4.2)), lerp(1350, 1300, ease(lt / 4.2)), lerp(1.35, 1.25, ease(lt / 4.2))),
          jager=lambda self, lt: (pose("miedo" if 1.1 < lt < 2.1 else ("explicar_uno" if lt < 2.6 else "contar"), J(),
                                       expr="asustado" if 1.1 < lt < 2.1 else "hablando", look_x=-1).copy(hip_lift=hop(lt, 1.15, 60)), ()),
          mid=lambda self, ctx, lt, jp: (granjero(ctx, 330, 1920, G_S, lt, periodo=1.1),
                                         sprite(ctx, "vaso_a", 540, lerp(1700, 1640, ease(win(lt, 2.1, 2.5))), max(0.02, 1.2 * back(win(lt, 2.1, 2.5))))
                                         if 2.1 < lt < 2.7 else None,
                                         sprite(ctx, "vaso_a", 330, 1330, 1.0, rot=-1.9) if 2.7 < lt < 3.1 else None),
          fg=lambda self, ctx, lt: flash(ctx, lt, 1.15, 0.1, 0.5)),
        # 4 · «Nada funcionó.»
        S("Nada", "Aun así", LAB,
          cam=lambda self, lt: (540, 1300, lerp(1.2, 1.26, lt)),
          jager=lambda self, lt: (pose("facepalm", J(), expr="agobiado", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: granjero(ctx, 330, 1920, G_S, lt + 0.5, periodo=0.9)),
        # 5 · «Aun así se casó dos veces y tuvo ocho hijos.» — tarta de boda y los ocho críos
        S("Aun así", "Según", GRANJA,
          barrido=-1,
          cam=lambda self, lt: (lerp(540, 500, ease(lt / 3.4)), lerp(1350, 1450, ease(lt / 3.4)), lerp(1.2, 1.3, ease(lt / 3.4))),
          jager=lambda self, lt: (pose("celebrar" if lt < 1.8 else "contar", J(), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "tarta_a", 560, 1900, max(0.02, 1.0 * back(win(lt, 0.6, 1.1)))) if lt < 1.9 else None,
                                         granjero(ctx, 300, 1920, G_S, lt),
                                         [sprite(ctx, "nino_pie" if k % 2 else "nina_pie", 420 + (k % 4) * 95, 1880 + (k // 4) * 80,
                                                 max(0.02, 0.32 * back(win(lt, 2.1 + k * 0.1, 2.4 + k * 0.1)))) for k in range(8) if lt > 2.1 + k * 0.1])),
        # 6 · «Según el récord, unos cuatrocientos treinta millones de veces.» — el contador se dispara
        S("Según", "Se llamaba", GRANJA,
          barrido=1,
          cam=lambda self, lt: (540, lerp(1300, 1250, ease(lt / 4.2)), lerp(1.25, 1.15, ease(lt / 4.2))),
          jager=lambda self, lt: (pose("flipando" if lt > 2.7 else "explicar", J(), expr="flipando" if lt > 2.7 else "hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: granjero(ctx, 330, 1920, G_S, lt, sil=0.0, periodo=0.7)),
        # 7 · «Se llamaba Charles Osborne.»
        S("Se llamaba", "¿Y lo", GRANJA,
          cam=lambda self, lt: (lerp(540, 420, ease(lt / 2)), lerp(1300, 1450, ease(lt / 2)), lerp(1.15, 1.45, ease(lt / 2))),
          jager=lambda self, lt: (pose("presentar", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "granjero_a", 360, 1920, G_S)),
        # 8 · «¿Y lo que no podía parar?» — de cerca, en silueta, otro respingo
        S("¿Y lo", "El hipo.", GRANJA,
          cam=lambda self, lt: (lerp(420, 400, ease(lt / 1.5)), lerp(1450, 1400, ease(lt / 1.5)), lerp(1.45, 1.6, ease(lt / 1.5))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: granjero(ctx, 360, 1920, G_S, lt, sil=1.0, periodo=0.75)),
        # 9 · REVELACIÓN «El hipo.» — ¡HIP! por todas partes; a Jager también le da
        S("El hipo.", "¿Qué truco", GRANJA,
          cam=lambda self, lt: (lerp(400, 540, ease_out(min(1, lt * 1.5))), lerp(1400, 1300, ease_out(min(1, lt * 1.5))), lerp(1.6, 1.2, ease_out(min(1, lt * 1.5)))),
          jager=lambda self, lt: (pose("sorpresa", J(), expr="sorprendido", look_x=-1).copy(hip_lift=hop(lt, 0.02, 60) + 50 * respingo(lt, 0.35)), ()),
          mid=lambda self, ctx, lt, jp: (granjero(ctx, 360, 1920, G_S, lt, periodo=0.4), hips(ctx, lt)),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 10 · tarjeta «¿Qué truco usas tú?»
        S("¿Qué truco", "Porque", GRANJA,
          cam=lambda self, lt: (540, 1300, lerp(1.2, 1.25, lt / 2)),
          jager=lambda self, lt: (pose("pensando", J(), expr="pensativo", look_x=-1).copy(hip_lift=40 * respingo(lt, 0.9)), ()),
          mid=lambda self, ctx, lt, jp: (granjero(ctx, 330, 1920, G_S, lt), sprite(ctx, "vaso_a", 560, 1940, 0.9))),
        # 11 · bucle «Porque sí, sesenta y ocho años:» — vuelve la silueta del gancho y el calendario a 1922
        S("Porque", tm.end + 1, GRANJA,
          barrido=1,
          cam=lambda self, lt: (540, lerp(1300, 1300, lt), lerp(1.22, 1.25, ease(lt / 2.6))),
          jager=lambda self, lt: (pose("senalar" if lt < 1.3 else "sorpresa", J(), expr="picaro" if lt < 1.3 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (granjero(ctx, 330, 1920, G_S, lt, sil=1.0),
                                         calendario(ctx, 640, 1200, 1.3, lerp(1990, 1922, ease(win(lt, 0.6, 2.0)))))),
    ]


def golpes(tm):
    return [tm.at("cerdo"), tm.at("El hipo.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    seg = T("Según")
    return [
        (0.0, T("Sesenta"), portada_st("68 AÑOS", 300, 150)),
        (0.0, T("Sesenta"), portada_st("SIN PARAR", 450, 140, YEL, 3, None)),
        (T("Sesenta"), T("Empezó un"), st("68 AÑOS", size=180, col=WHITE, rot=-4, bg=RED)),
        (T("enorme."), T("Probó"), st("¡UN CERDO!", size=130)),
        (T("sustos,"), T("agua,"), st("¡BU!", size=190, col=WHITE, rot=-8, bg=RED)),
        (T("agua,"), T("médicos"), st("AGUA", size=150)),
        (T("médicos"), T("Nada"), st("MÉDICOS", size=150)),
        (T("Nada"), T("Aun así"), st("NADA", size=180, col=WHITE, rot=4, bg=RED)),
        (T("casó"), T("y tuvo"), st("2 BODAS", size=150)),
        (T("ocho", 1), T("Según"), st("8 HIJOS", size=150)),
        (seg + 1.0, T("Se llamaba"), lambda ctx, u: st(f"{int(430 * ease(min(1, (u * (T('Se llamaba') - seg - 1.0)) / 2.4))):,}".replace(",", ".") + ".000.000",
                                                         size=110, col=WHITE, rot=-3, bg=RED)(ctx, u)),
        (T("Charles"), T("¿Y lo"), st("CHARLES OSBORNE", size=95)),
        (T("hipo."), T("¿Qué truco"), st("¡EL HIPO!", size=170, col=WHITE, rot=-4, bg=RED)),
        (T("¿Qué truco"), T("Porque"), lambda ctx, u: comment_card(ctx, ["¿QUÉ TRUCO", "USAS TÚ?"], u)),
        (T("años", 1), end, st("68 AÑOS", size=150, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.5, False), 0.25),
             (3.9, A_.whoosh(0.4), 0.3),
             (T("Sesenta") + 0.05, A_.whoosh(0.3, False), 0.3)]
            + [(T("Sesenta") + 0.2 + k * 0.25, A_.tick(), 0.25) for k in range(9)]
            + [(T("Empezó un") + 0.05, A_.whoosh(0.3), 0.3),
               (T("Empezó un") + 1.6, A_.pop(300, 600, 0.2), 0.3),
               (T("Empezó un") + 2.75, A_.boom(0.25), 0.35),
               (T("Probó") + 0.05, A_.whoosh(0.3, False), 0.3),
               (T("Probó") + 1.15, A_.boom(0.2), 0.35),
               (T("Probó") + 2.1, A_.pop(500, 900, 0.12), 0.35),
               (T("Nada") + 0.05, A_.whoosh(0.2), 0.3),
               (T("Aun así") + 0.05, A_.whoosh(0.3, False), 0.3),
               (T("Aun así") + 0.6, A_.pop(400, 800, 0.15), 0.35)]
            + [(T("Aun así") + 2.1 + k * 0.1, A_.pop(700, 1100, 0.06), 0.2) for k in range(8)]
            + [(T("Según") + 0.05, A_.whoosh(0.3), 0.3),
               (T("Se llamaba") + 0.05, A_.whoosh(0.3, False), 0.3),
               (T("¿Y lo") + 0.05, A_.whoosh(0.4), 0.3),
               (T("El hipo.") - 0.05, A_.boom(0.4), 0.4)]
            + [(T("El hipo.") + 0.1 + k * 0.35, A_.pop(900, 400, 0.08), 0.35) for k in range(3)]
            + [(T("¿Qué truco") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Porque") + 0.05, A_.whoosh(0.25, False), 0.3)])
