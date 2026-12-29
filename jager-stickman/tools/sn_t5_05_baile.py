"""Reel T5-05 · «En 1518, en una ciudad entera, la gente no podía parar de hacer algo… durante semanas» (la epidemia de baile
de Estrasburgo). Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): la plaza con casas de entramado
y la aguja de la catedral, el escenario con banderines, la gente de 1518, los músicos y la crónica. Hasta «Bailar.» la
gente son siluetas a contraluz que se sacuden; en el desvelo se iluminan y Jager se pone a bailar."""
import math
import os
import random

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "feria_pifano"
CLAVES = ["1518", "ciudad", "parar", "algo", "semanas", "mujer", "sola", "decenas", "cuatrocientos", "crónica", "autoridades",
          "cura", "escenario", "músicos", "peor", "agotados", "Estrasburgo", "Bailar", "moverte"]
ES = os.path.join(F3D, "t4_escenarios")
PLAZA, TABLADO = f"{ES}/estrasburgo_a", f"{ES}/estrasburgo_b"
J = lambda **k: JR(**{**dict(x=810, ground=1930, scale=1.9), **k})
FIJO = lambda f: (lambda ctx, u: f(ctx, 1.0))

_R = random.Random(1518)
GENTE = [(_R.uniform(40, 1000), _R.random(), _R.random() * 6.28, _R.choice(("aldeana", "aldeano"))) for _ in range(40)]
GENTE[0] = (420, 0.75, 0.0, "aldeana")             # la primera, Frau Troffea, en mitad de la calle
BAILES = ["dab", "victoria", "celebrar", "saludo_doble", "biceps"]


def gente(ctx, lt, n=1, sil=1.0, ritmo=4.0, x_hueco=None):
    """La gente bailando sin parar: alterna sus dos poses (a/b) con un saltito; detrás, más pequeños."""
    for k, (x, d, ph, quien) in sorted(enumerate(GENTE[:n]), key=lambda kv: kv[1][1]):
        if x_hueco and abs(x - x_hueco) < 120 and k:
            x += 200 if x > x_hueco else -200
        y = 1330 + d * 520
        s = 0.3 + d * 0.42
        fase = int(lt * ritmo + ph) % 2
        sprite(ctx, f"{quien}_{'ab'[fase]}", x, y - abs(math.sin(lt * ritmo * math.pi / 2 + ph)) * 30 * s, s, flip=fase == 1, sil=sil)


def baila(lt, J_, ritmo=3.0, expr="feliz"):
    p = pose(BAILES[int(lt * ritmo) % len(BAILES)], J_, expr=expr, look_x=-1)
    return p.copy(hip_lift=abs(math.sin(lt * ritmo * math.pi)) * 45)


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · gancho: siluetas sacudiéndose al fondo de la plaza; Jager no entiende nada
        S(0.0, "Empezó", PLAZA,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 7)), lerp(1250, 1150, ease(lt / 7)), lerp(1.25, 1.12, ease(lt / 7))),
          jager=lambda self, lt: (pose("pensando" if lt < 3.5 else "rascarse", J(), expr="pensativo" if lt < 3.5 else "confundido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: gente(ctx, lt, 9, 1.0, x_hueco=810)),
        # 1 · «Empezó una mujer, sola, en mitad de la calle.»
        S("Empezó", "A la semana,", PLAZA,
          barrido=1,
          cam=lambda self, lt: (lerp(480, 440, ease(lt / 3.2)), lerp(1300, 1350, ease(lt / 3.2)), lerp(1.3, 1.4, ease(lt / 3.2))),
          jager=lambda self, lt: (pose("senalar_izq", J(), expr="sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: gente(ctx, lt, 1, 1.0)),
        # 2 · «A la semana, ya eran decenas.» — van apareciendo
        S("A la semana,", "Al mes,", PLAZA,
          barrido=-1,
          cam=lambda self, lt: (lerp(440, 540, ease(lt / 2.1)), lerp(1350, 1200, ease(lt / 2.1)), lerp(1.4, 1.12, ease(lt / 2.1))),
          jager=lambda self, lt: (pose("sorpresa", J(), expr="sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: gente(ctx, lt, 1 + int(14 * ease(win(lt, 0.4, 1.6))), 1.0, x_hueco=810)),
        # 3 · «Al mes, hasta 400, según una crónica de la época.» — la plaza llena; la crónica
        S("Al mes,", "Las autoridades", PLAZA,
          cam=lambda self, lt: (540, lerp(1200, 1150, lt / 4), lerp(1.12, 1.08, lt / 4)),
          jager=lambda self, lt: (pose("flipando" if lt < 2.2 else "explicar_uno", J(), expr="flipando" if lt < 2.2 else "hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (gente(ctx, lt, 40, 1.0, x_hueco=810),
                                         sprite(ctx, "cronica_a", 380, 1720, max(0.02, 1.4 * back(win(lt, 2.2, 2.7)))))),
        # 4 · «Las autoridades pensaron que la cura era hacer todavía más, así que montaron un escenario y contrataron músicos.»
        S("Las autoridades", "Fue", TABLADO,
          barrido=1,
          cam=lambda self, lt: (lerp(560, 520, ease(lt / 6.8)), lerp(1250, 1180, ease(lt / 6.8)), lerp(1.2, 1.1, ease(lt / 6.8))),
          jager=lambda self, lt: (pose("explicar" if lt < 3.5 else ("presentar" if lt < 5.4 else "facepalm"), J(), expr="hablando" if lt < 5.4 else "agobiado", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: ([sprite(ctx, f"musico_{m}", x, 1395 - 400 * (1 - ease_out(win(lt, 5.3 + k * 0.2, 5.8 + k * 0.2))), 0.42,
                                                 alpha=ease(win(lt, 5.3 + k * 0.2, 5.6 + k * 0.2)))
                                          for k, (m, x) in enumerate((("flauta", 410), ("tambor", 590)))],
                                         gente(ctx, lt, 18, 1.0, x_hueco=810))),
        # 5 · «Fue peor. Algunos, dicen, cayeron agotados.» — más rápido; alguno cae
        S("Fue", "Pasó", TABLADO,
          barrido=-1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 3.6)), lerp(1180, 1300, ease(lt / 3.6)), lerp(1.1, 1.25, ease(lt / 3.6))),
          jager=lambda self, lt: (pose("mareado" if lt > 1.0 else "sorpresa", J(), expr="mareado" if lt > 1.0 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: ([sprite(ctx, f"musico_{m}", x, 1395, 0.42) for m, x in (("flauta", 410), ("tambor", 590))],
                                         gente(ctx, lt, 26, 1.0, ritmo=7.0, x_hueco=810),
                                         sprite(ctx, "aldeana_c", 330, 1850, 0.8 * ease(win(lt, 1.6, 1.9)) + 0.02, sil=1.0))),
        # 6 · «Pasó en Estrasburgo.» — la cámara sube hacia la aguja de la catedral
        S("Pasó", "¿Y lo que", PLAZA,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 1.4)), lerp(1150, 800, ease(lt / 1.4)), lerp(1.1, 1.35, ease(lt / 1.4))),
          jager=lambda self, lt: (pose("senalar_arriba", J(), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: gente(ctx, lt, 14, 1.0, x_hueco=810)),
        # 7 · «¿Y lo que no podían parar de hacer?» — siluetas cerca
        S("¿Y lo que", "Bailar.", PLAZA,
          cam=lambda self, lt: (540, lerp(1150, 1300, ease(lt / 1.9)), lerp(1.1, 1.3, ease(lt / 1.9))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: gente(ctx, lt, 20, 1.0, x_hueco=810)),
        # 8 · REVELACIÓN «Bailar.» — luz, y Jager baila con ellos
        S("Bailar.", "¿Cuánto", PLAZA,
          cam=lambda self, lt: (540, lerp(1300, 1170, ease_out(min(1, lt))), lerp(1.3, 1.1, ease_out(min(1, lt)))),
          jager=lambda self, lt: (baila(lt, J(), 5.0, "flipando"), ()),
          mid=lambda self, ctx, lt, jp: gente(ctx, lt, 24, 1 - ease(win(lt, 0.0, 0.3)), x_hueco=810),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 9 · tarjeta «¿Cuánto aguantarías tú?» — sigue bailando
        S("¿Cuánto", T("Así que,", 1), PLAZA,
          cam=lambda self, lt: (540, 1170, lerp(1.1, 1.16, lt / 2.3)),
          jager=lambda self, lt: (baila(lt, J(), 3.5), ()),
          mid=lambda self, ctx, lt, jp: gente(ctx, lt, 24, 0.0, x_hueco=810)),
        # 10 · bucle «Así que, si un día no puedes parar de moverte:» — vuelven las siluetas del gancho
        S(T("Así que,", 1), tm.end + 1, PLAZA,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 3)), lerp(1150, 1250, ease(lt / 3)), lerp(1.12, 1.25, ease(lt / 3))),
          jager=lambda self, lt: (baila(lt, J(), 3.0) if lt < 1.8 else pose("pensando", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: gente(ctx, lt, 24 - int(15 * ease(win(lt, 0.5, 2.0))), ease(win(lt, 0.3, 1.5)), x_hueco=810)),
    ]


def golpes(tm):
    return [tm.at("peor."), tm.at("Bailar.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    dias = [(T("durante") + k * 0.3, T("durante") + (k + 1) * 0.3 if k < 3 else T("Empezó"), FIJO(st(c, size=140, col=WHITE, rot=3, bg=RED)))
            for k, c in enumerate(["DÍA 1", "DÍA 7", "DÍA 20", "DÍA 40"])]
    cuenta = [(T("cuatrocientos,") + k * 0.25, T("cuatrocientos,") + (k + 1) * 0.25 if k < 3 else T("según"), FIJO(st(c, size=170)))
              for k, c in enumerate(["50", "150", "300", "400"])]
    return ([
        (0.0, T("durante"), portada_st("NO PODÍAN", 300, 150)),
        (0.0, T("durante"), portada_st("PARAR", 450, 170, YEL, 3, None)),
        (T("mujer,"), T("A la semana,"), st("UNA MUJER", size=130)),
        (T("decenas."), T("Al mes,"), st("DECENAS", size=150, col=WHITE, rot=3, bg=RED)),
        (T("crónica"), T("Las autoridades"), st("SEGÚN LA CRÓNICA", size=100, y=480)),
        (T("cura"), T("así"), st("¿LA CURA? ¡MÁS!", size=110)),
        (T("músicos."), T("Fue"), st("+ MÚSICOS", size=140, col=WHITE, rot=-3, bg=RED)),
        (T("peor."), T("Algunos,"), st("¡PEOR!", size=170)),
        (T("agotados."), T("Pasó"), st("AGOTADOS", size=140, col=WHITE, rot=3, bg=RED)),
        (T("Estrasburgo."), T("¿Y lo que"), st("ESTRASBURGO", size=130)),
        (T("Bailar."), T("¿Cuánto"), st("¡BAILAR!", size=170, col=WHITE, rot=-4, bg=RED)),
        (T("¿Cuánto"), T("Así que,", 1), lambda ctx, u: comment_card(ctx, ["¿CUÁNTO", "AGUANTARÍAS TÚ?"], u)),
        (T("moverte:"), end, st("NO PODÍAN PARAR", size=100, col=WHITE, bg=RED)),
    ] + dias + cuenta)


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.5, False), 0.25),
             (T("1518,"), A_.boom(0.3), 0.3)]
            + [(T("durante") + k * 0.3, A_.tick(), 0.35) for k in range(4)]
            + [(T("Empezó") + 0.05, A_.whoosh(0.3), 0.3),
               (T("A la semana,") + 0.05, A_.whoosh(0.3, False), 0.3)]
            + [(T("A la semana,") + 0.4 + k * 0.12, A_.pop(300, 800, 0.06), 0.2) for k in range(8)]
            + [(T("cuatrocientos,") + k * 0.25, A_.tick(), 0.4) for k in range(4)]
            + [(T("crónica") - 0.1, A_.pop(260, 600, 0.15), 0.35),
               (T("Las autoridades") + 0.05, A_.whoosh(0.3), 0.3),
               (T("músicos.") - 0.15, A_.pop(300, 700, 0.12), 0.35),
               (T("peor.") - 0.05, A_.boom(0.4), 0.4),
               (T("agotados.") - 0.2, A_.boom(0.2), 0.3),
               (T("Pasó") + 0.05, A_.whoosh(0.6), 0.3),
               (T("¿Y lo que"), A_.whoosh(0.4, False), 0.3),
               (T("Bailar.") - 0.05, A_.boom(0.4), 0.4),
               (T("¿Cuánto") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Así que,", 1) + 0.05, A_.whoosh(0.25, False), 0.3)])
