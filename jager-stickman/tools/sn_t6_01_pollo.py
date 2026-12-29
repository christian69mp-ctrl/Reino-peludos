"""Reel T6-01 · «Este animal vivió dieciocho meses… sin cabeza» (Mike, el pollo de Fruita, Colorado, 1945-1947).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): la granja con granero y valla, el tocón con el
hacha, el cuentagotas, la feria de la gira y el pollo, que es una silueta (con el cuello vendado) hasta «Un pollo.».
Sin sangre: el corte nunca se ve, el cuello lleva una venda con tirita."""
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
MUSIC = "polka_asco"
CLAVES = ["dieciocho", "meses", "cabeza", "Colorado", "1945", "hacha", "cerebro", "coágulo", "andando", "picotear",
          "cuentagotas", "cuello", "gira", "pagaba", "pollo", "Mike"]
ES = os.path.join(F3D, "t4_escenarios")
GRANJA, LAB, FERIA = f"{ES}/granja_a", f"{ES}/lab_a", f"{ES}/prado_a"
J = lambda **k: JR(**{**dict(x=810, ground=1930, scale=1.9), **k})


def pollo(ctx, x, lt, s=1.2, y=1700, sil=0.0, modo="anda", flip=False):
    """modo: anda (a/b alternando) · pica (c) · frente (d)."""
    if modo == "anda":
        fr = "ab"[int(lt * 5) % 2]; yy = y - abs(math.sin(lt * 5 * math.pi)) * 8
    elif modo == "pica":
        fr = "c" if int(lt * 3) % 2 else "a"; yy = y
    else:
        fr = "d"; yy = y - abs(math.sin(lt * 3)) * 5
    sprite(ctx, f"pollo_{fr}", x, yy, s, flip=flip, sil=sil)


def billetes(ctx, lt, t0=0.0):
    for k in range(6):
        u = (lt - t0 - k * 0.25)
        if u > 0:
            sprite(ctx, "billete_a", 150 + k * 90 + 30 * math.sin(u * 3 + k), 900 + (u * 380) % 900, 0.55, rot=math.sin(u * 4 + k) * 0.6)


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · gancho: una silueta de pollo cruza la granja… sin cabeza
        S(0.0, "Colorado,", GRANJA,
          cam=lambda self, lt: (lerp(560, 520, ease(lt / 4)), lerp(1300, 1380, ease(lt / 4)), lerp(1.2, 1.32, ease(lt / 4))),
          jager=lambda self, lt: (pose("sorpresa" if lt < 2.6 else "flipando", J(), expr="sorprendido" if lt < 2.6 else "flipando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: pollo(ctx, lerp(120, 420, lt / 4.0), lt, 1.25, 1720, sil=1.0, flip=True)),
        # 1 · «Colorado, 1945.»
        S("Colorado,", "Un granjero", GRANJA,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 520, ease(lt / 2.8)), lerp(1150, 1200, ease(lt / 2.8)), lerp(1.05, 1.1, ease(lt / 2.8))),
          jager=lambda self, lt: (pose("presentar", J(), expr="hablando", look_x=-1), ())),
        # 2 · «Un granjero fue a preparar la cena con el hacha, pero falló por poco:» — el tocón y el hachazo
        S("Un granjero", "le", GRANJA,
          barrido=-1,
          cam=lambda self, lt: (lerp(500, 470, ease(lt / 4.2)), lerp(1450, 1500, ease(lt / 4.2)), lerp(1.4, 1.5, ease(lt / 4.2))),
          jager=lambda self, lt: (pose("explicar" if lt < 2.4 else "miedo", J(x=780), expr="hablando" if lt < 2.4 else "asustado", look_x=-1)
                                  .copy(hip_lift=hop(lt, 2.6, 50)), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "tocon_a", 360, 1820, 1.5, rot=0.05 * math.sin(math.pi * win(lt, 2.4, 2.7))),
                                         pollo(ctx, 360 if lt < 2.6 else lerp(360, 120, ease(win(lt, 2.6, 4.0))), lt, 1.0, 1640, sil=1.0,
                                               modo="frente" if lt < 2.6 else "anda", flip=True)),
          fg=lambda self, ctx, lt: flash(ctx, lt, 2.5, 0.1, 0.5)),
        # 3 · «le quedó intacta la base del cerebro, y un coágulo evitó que se desangrara.»
        S("le", "Siguió", LAB,
          barrido=1,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 4.3)), 1250, lerp(1.18, 1.26, ease(lt / 4.3))),
          jager=lambda self, lt: (pose("explicar_uno", JR(x=820, ground=1950, scale=2.0), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "cerebro_a", 400, 1250, max(0.02, 1.4 * back(win(lt, 0.3, 0.7))), alpha=0.95),
                                         sprite(ctx, "gota_a", 400, 1520, max(0.02, 0.7 * back(win(lt, 2.1, 2.5)))) if lt > 2.1 else None)),
        # 4 · «Siguió andando, intentando picotear y hasta acicalarse.»
        S("Siguió", "Lo alimentaban", GRANJA,
          barrido=-1,
          cam=lambda self, lt: (lerp(560, 480, ease(lt / 3.8)), lerp(1350, 1450, ease(lt / 3.8)), lerp(1.25, 1.4, ease(lt / 3.8))),
          jager=lambda self, lt: (pose("flipando" if lt < 1.8 else "rascarse", J(), expr="flipando" if lt < 1.8 else "confundido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: pollo(ctx, lerp(180, 420, ease(win(lt, 0.0, 1.6))), lt, 1.3, 1740, sil=1.0,
                                              modo="anda" if lt < 1.6 else "pica", flip=True)),
        # 5 · «Lo alimentaban con un cuentagotas, directo por el cuello.»
        S("Lo alimentaban", "Lo llevaron", GRANJA,
          barrido=1,
          cam=lambda self, lt: (lerp(480, 460, ease(lt / 3.4)), lerp(1450, 1500, ease(lt / 3.4)), lerp(1.4, 1.5, ease(lt / 3.4))),
          jager=lambda self, lt: (pose("agachado", J(x=760), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (pollo(ctx, 420, lt, 1.3, 1740, sil=1.0, modo="frente"),
                                         sprite(ctx, "cuentagotas_a", 445, lerp(1100, 1330, ease(win(lt, 0.8, 1.6))) - 12 * math.sin(lt * 6) * (lt > 1.6), 1.4))),
        # 6 · «Lo llevaron de gira por todo el país, y la gente pagaba por verlo.» — feria con carpas
        S("Lo llevaron", "¿El animal?", FERIA,
          barrido=-1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 4.1)), lerp(1200, 1250, ease(lt / 4.1)), lerp(1.1, 1.18, ease(lt / 4.1))),
          jager=lambda self, lt: (pose("presentar" if lt < 2.1 else "contar", J(), expr="feliz" if lt < 2.1 else "picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (pollo(ctx, 380, lt, 1.2, 1720, sil=1.0, modo="frente"), billetes(ctx, lt, 2.1))),
        # 7 · «¿El animal?» — la silueta, de cerca
        S("¿El animal?", "Un pollo.", GRANJA,
          cam=lambda self, lt: (lerp(540, 430, ease(lt / 0.9)), lerp(1300, 1450, ease(lt / 0.9)), lerp(1.2, 1.45, ease(lt / 0.9))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: pollo(ctx, 400, lt, 1.5, 1760, sil=1.0, modo="frente")),
        # 8 · REVELACIÓN «Un pollo. Se llamaba Mike.»
        S("Un pollo.", "¿Te", GRANJA,
          cam=lambda self, lt: (lerp(430, 540, ease_out(min(1, lt))), lerp(1450, 1300, ease_out(min(1, lt))), lerp(1.45, 1.2, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("flipando" if lt < 1.0 else "saludo", J(), expr="flipando" if lt < 1.0 else "feliz", look_x=-1).copy(hip_lift=hop(lt, 0.02, 55)), ()),
          mid=lambda self, ctx, lt, jp: pollo(ctx, 400, lt, 1.5, 1760, sil=1 - ease(win(lt, 0.0, 0.3)), modo="frente"),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 9 · tarjeta «¿Te lo comerías?»
        S("¿Te", "Porque", GRANJA,
          cam=lambda self, lt: (540, 1300, lerp(1.2, 1.25, lt / 1.9)),
          jager=lambda self, lt: (pose("stop", J(), expr="asco", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: pollo(ctx, lerp(400, 250, lt / 1.9), lt, 1.4, 1750, flip=True)),
        # 10 · bucle «Porque sí, aunque parezca mentira:» — vuelve la silueta del gancho
        S("Porque", tm.end + 1, GRANJA,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 2.2)), lerp(1250, 1300, ease(lt / 2.2)), lerp(1.15, 1.2, ease(lt / 2.2))),
          jager=lambda self, lt: (pose("senalar_izq" if lt < 1.2 else "sorpresa", J(), expr="picaro" if lt < 1.2 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: pollo(ctx, lerp(-60, 120, lt / 2.2), lt, 1.25, 1720, sil=1.0, flip=True)),
    ]


def golpes(tm):
    return [tm.at("cabeza."), tm.at("Un pollo.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Colorado,"), portada_st("VIVIÓ 18 MESES", 300, 125)),
        (0.0, T("Colorado,"), portada_st("SIN CABEZA", 450, 150, YEL, 3, None)),
        (T("1945."), T("Un granjero"), st("1945", size=180)),
        (T("hacha,"), T("pero"), st("¡ZAS!", size=170, col=WHITE, rot=-6, bg=RED)),
        (T("falló"), T("le"), st("FALLÓ POR POCO", size=110)),
        (T("cerebro,"), T("y un"), st("BASE DEL CEREBRO: OK", size=90)),
        (T("coágulo"), T("Siguió"), st("UN COÁGULO", size=120, col=WHITE, rot=3, bg=RED)),
        (T("picotear"), T("Lo alimentaban"), st("¡SIGUE ANDANDO!", size=115)),
        (T("cuentagotas,"), T("Lo llevaron"), st("CUENTAGOTAS", size=125)),
        (T("gira"), T("y la"), st("DE GIRA", size=150)),
        (T("pagaba"), T("¿El animal?"), st("¡PAGABAN POR VERLO!", size=95, col=WHITE, rot=-3, bg=RED)),
        (T("pollo."), T("Se llamaba"), st("¡UN POLLO!", size=165, col=WHITE, rot=-4, bg=RED)),
        (T("Se llamaba"), T("¿Te"), st("SE LLAMABA MIKE", size=115)),
        (T("¿Te"), T("Porque"), lambda ctx, u: comment_card(ctx, ["¿TE LO", "COMERÍAS?"], u)),
        (T("mentira:"), end, st("18 MESES SIN CABEZA", size=95, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.5, False), 0.25),
            (T("Colorado,") + 0.05, A_.whoosh(0.3), 0.3),
            (T("Un granjero") + 0.05, A_.whoosh(0.3, False), 0.3),
            (T("Un granjero") + 2.45, A_.whoosh(0.15), 0.45),
            (T("Un granjero") + 2.55, A_.boom(0.2), 0.35),
            (T("le") + 0.05, A_.whoosh(0.3), 0.3),
            (T("le") + 0.35, A_.pop(300, 700, 0.15), 0.35),
            (T("le") + 2.15, A_.pop(500, 900, 0.12), 0.35),
            (T("Siguió") + 0.05, A_.whoosh(0.3, False), 0.3)]
            + [(T("Siguió") + 1.7 + k * 0.33, A_.tick(), 0.35) for k in range(6)]
            + [(T("Lo alimentaban") + 0.05, A_.whoosh(0.3), 0.3),
               (T("Lo alimentaban") + 1.7, A_.pop(700, 1100, 0.08), 0.3),
               (T("Lo llevaron") + 0.05, A_.whoosh(0.3, False), 0.3)]
            + [(T("Lo llevaron") + 2.1 + k * 0.25, A_.pop(400, 800, 0.08), 0.25) for k in range(6)]
            + [(T("¿El animal?"), A_.whoosh(0.4, False), 0.3),
               (T("Un pollo.") - 0.05, A_.boom(0.4), 0.4),
               (T("¿Te") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Porque") + 0.05, A_.whoosh(0.25, False), 0.3)])
