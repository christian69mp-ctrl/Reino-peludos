"""Reel T6-08 · «Un médico se llevó el cerebro de un genio… y lo tuvo escondido más de veinte años» (Thomas Harvey, 1955-1978).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): la sala de autopsias de 1955 (mesa tapada, sin
cuerpo visible), el patólogo (de pie y cargando), el cerebro, los tarros con trocitos, la caja de sidra, el coche de los 50,
la máquina de escribir del periodista y el busto del genio. El genio es una silueta (el peinado) hasta «Albert Einstein»."""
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
MUSIC = "swing_jugueteria"
CLAVES = ["médico", "cerebro", "genio", "escondido", "veinte", "1955", "Princeton", "autopsia", "permiso", "familia", "queda",
          "doscientos", "cuarenta", "trocitos", "tarros", "despiden", "muda", "caja", "sidra", "1978", "periodista", "Einstein"]
ES = os.path.join(F3D, "t4_escenarios")
HOSP, CALLE = f"{ES}/hospital_a", f"{ES}/campo_a"
MS = 0.8                              # escala del médico
J = lambda **k: JR(**{**dict(x=840, ground=1960, scale=1.9), **k})


def halo(ctx, x, y, r, a=0.55, col=(1.0, 0.6, 0.7)):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    ctx.save(); ctx.set_source(g); ctx.arc(x, y, r, 0, 7); ctx.fill(); ctx.restore()


def cerebro(ctx, x, y, s, lt, brillo=True):
    if brillo:
        halo(ctx, x, y - 40 * s, 180 * s, 0.5 + 0.15 * math.sin(lt * 4))
    sprite(ctx, "cerebro_a", x, y + 6 * math.sin(lt * 2), s)


def genio(ctx, x, y, s, sil=1.0, lt=0.0):
    if sil > 0:
        halo(ctx, x, y - 330 * s, 360 * s, 0.6 * sil, (1.0, 0.85, 0.5))
    sprite(ctx, "genio_a", x, y, s, sil=sil)


def cortes(ctx, x, y, lt):
    """Tajos blancos sobre el cerebro (sin tijeras ni sangre)."""
    ctx.save(); ctx.set_line_cap(1)
    for k in range(4):
        u = ((lt - 0.3) * 3 - k * 0.6) % 2.4
        if 0 < u < 1:
            ctx.set_source_rgba(1, 1, 1, 1 - u); ctx.set_line_width(10)
            ctx.move_to(x - 120 + k * 60, y - 110); ctx.line_to(x - 140 + k * 60 + 40 * u, y + 40 * u); ctx.stroke()
    ctx.restore()


def tarros(ctx, lt, t0, n=8, x0=170, y0=1880):
    for k in range(n):
        u = win(lt, t0 + k * 0.12, t0 + k * 0.12 + 0.3)
        if u > 0:
            sprite(ctx, "tarro_a", x0 + (k % 4) * 115, y0 - (k // 4) * 170, max(0.02, 0.55 * back(u)))


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · gancho: el médico sale a escondidas con la caja; un cerebro brilla
        S(0.0, "1955,", HOSP,
          cam=lambda self, lt: (lerp(520, 500, ease(lt / 5.8)), lerp(1350, 1300, ease(lt / 5.8)), lerp(1.2, 1.12, ease(lt / 5.8))),
          jager=lambda self, lt: (pose("sorpresa" if lt < 2.7 else "shh", J(), expr="sorprendido" if lt < 2.7 else "picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "medico_b", lerp(560, 300, ease(win(lt, 2.6, 5.6))), 1920 - abs(math.sin(lt * 6)) * 10 * (2.6 < lt < 5.6), MS),
                                         sprite(ctx, "caja_sidra_a", lerp(560, 300, ease(win(lt, 2.6, 5.6))), 1920 - 370 * MS + 50, 0.55),
                                         cerebro(ctx, 420, 1200, 0.9, lt) if lt < 2.7 else None)),
        # 1 · «1955, Princeton.»
        S("1955,", "Hace", HOSP,
          barrido=1,
          cam=lambda self, lt: (lerp(600, 520, ease(lt / 2.8)), lerp(1150, 1250, ease(lt / 2.8)), lerp(1.0, 1.1, ease(lt / 2.8))),
          jager=lambda self, lt: (pose("presentar", J(), expr="hablando", look_x=-1), ())),
        # 2 · «Hace la autopsia y, sin permiso de la familia, se lo queda.»
        S("Hace", "Lo corta", HOSP,
          barrido=-1,
          cam=lambda self, lt: (lerp(480, 440, ease(lt / 3.6)), lerp(1400, 1450, ease(lt / 3.6)), lerp(1.3, 1.45, ease(lt / 3.6))),
          jager=lambda self, lt: (pose("explicar" if lt < 1.2 else ("stop" if lt < 2.7 else "flipando"), J(), expr="hablando" if lt < 2.7 else "flipando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "medico_b" if lt > 2.7 else "medico_a", 400, 1920, MS),
                                         cerebro(ctx, 400, lerp(1150, 1920 - 370 * MS + 120, ease(win(lt, 2.7, 3.3))), 0.4, lt) if lt > 2.7 else None)),
        # 3 · «Lo corta en unos doscientos cuarenta trocitos y lo guarda en tarros.»
        S("Lo corta", "Lo despiden.", HOSP,
          barrido=1,
          cam=lambda self, lt: (lerp(440, 400, ease(lt / 4)), lerp(1500, 1550, ease(lt / 4)), lerp(1.4, 1.5, ease(lt / 4))),
          jager=lambda self, lt: (pose("contar", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (cerebro(ctx, 400, 1600, 0.8 * (1 - ease(win(lt, 1.6, 2.4))), lt) if lt < 2.4 else None,
                                         cortes(ctx, 400, 1560, lt) if 0.3 < lt < 1.6 else None,
                                         tarros(ctx, lt, 2.2))),
        # 4 · «Lo despiden.»
        S("Lo despiden.", "Se muda,", HOSP,
          cam=lambda self, lt: (540, 1350, lerp(1.25, 1.32, lt)),
          jager=lambda self, lt: (pose("senalarse" if lt < 0.4 else "jarras", J(), expr="enfadado", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "medico_a", 400, 1920 - hop(lt, 0.15, 60), MS),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.15, 0.1, 0.3)),
        # 5 · «Se muda, y el cerebro con él, en una caja de sidra.» — el coche cruza con la caja en la baca
        S("Se muda,", "Hasta que,", CALLE,
          barrido=-1,
          cam=lambda self, lt: (540, lerp(1500, 1450, ease(lt / 3.4)), lerp(1.3, 1.22, ease(lt / 3.4))),
          jager=lambda self, lt: (pose("senalar_izq", J(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "coche50_a", lerp(-300, 1300, lt / 3.36), 1900 + 4 * math.sin(lt * 25), 1.15),
                                         sprite(ctx, "caja_sidra_a", lerp(-300, 1300, lt / 3.36) - 20, 1900 - 226 * 1.15 + 15 + 4 * math.sin(lt * 25), 0.6))),
        # 6 · «Hasta que, en 1978, un periodista lo encuentra.» — teclea… y la caja se abre: ¡los tarros!
        S("Hasta que,", "¿El genio?", HOSP,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 440, ease(lt / 4.2)), lerp(1400, 1500, ease(lt / 4.2)), lerp(1.25, 1.45, ease(lt / 4.2))),
          jager=lambda self, lt: (pose("pensando" if lt < 3.3 else "flipando", J(), expr="pensativo" if lt < 3.3 else "flipando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "maquina_a", 330, 1900 - (4 if (lt * 8) % 1 < 0.5 and lt < 3.2 else 0), 0.9) if lt < 3.4 else None,
                                         sprite(ctx, "caja_sidra_a", 420, 1920, 1.1) if lt > 3.4 else None,
                                         tarros(ctx, lt, 3.45, n=4, x0=260, y0=1700) if lt > 3.4 else None),
          fg=lambda self, ctx, lt: flash(ctx, lt, 3.42, 0.15, 0.5)),
        # 7 · «¿El genio?» — la silueta del peinado
        S("¿El genio?", "Albert", HOSP,
          cam=lambda self, lt: (lerp(480, 420, ease(lt)), lerp(1400, 1450, ease(lt)), lerp(1.25, 1.55, ease(lt))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: genio(ctx, 400, 1900, 1.05, 1.0, lt)),
        # 8 · REVELACIÓN «Albert Einstein.»
        S("Albert", "¿Qué harías", HOSP,
          cam=lambda self, lt: (lerp(420, 520, ease_out(min(1, lt))), lerp(1450, 1350, ease_out(min(1, lt))), lerp(1.55, 1.2, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("flipando", J(), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.02, 55)), ()),
          mid=lambda self, ctx, lt, jp: genio(ctx, 400, 1900, 1.05 * (1 + 0.1 * back(win(lt, 0, 0.4)) - 0.1 * win(lt, 0, 0.4)), 1 - ease(win(lt, 0.0, 0.3)), lt),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 9 · tarjeta «¿Qué harías tú con él?»
        S("¿Qué harías", "Porque", HOSP,
          cam=lambda self, lt: (540, 1350, lerp(1.2, 1.25, lt / 2)),
          jager=lambda self, lt: (pose("pensando", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "tarro_a", 300, 1900, 0.8), cerebro(ctx, 470, 1880, 0.55, lt))),
        # 10 · bucle «Porque sí, el cerebro más famoso:» — vuelve el cerebro brillando del gancho
        S("Porque", tm.end + 1, HOSP,
          barrido=1,
          cam=lambda self, lt: (520, lerp(1350, 1350, lt), lerp(1.22, 1.2, ease(lt / 2.5))),
          jager=lambda self, lt: (pose("senalar" if lt < 1.4 else "sorpresa", J(), expr="picaro" if lt < 1.4 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "medico_b", 560, 1920, MS), sprite(ctx, "caja_sidra_a", 560, 1920 - 370 * MS + 50, 0.55),
                                         cerebro(ctx, 420, 1200, 0.9, lt))),
    ]


def golpes(tm):
    return [tm.at("queda."), tm.at("Albert")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("1955,"), portada_st("SE LLEVÓ", 300, 150)),
        (0.0, T("1955,"), portada_st("SU CEREBRO", 450, 140, YEL, 3, None)),
        (T("veinte"), T("1955,"), st("+20 AÑOS", size=150, y=620)),
        (T("1955,"), T("Hace"), st("1955", size=180)),
        (T("Princeton."), T("Hace"), st("PRINCETON", size=130, y=500)),
        (T("permiso"), T("se lo"), st("SIN PERMISO", size=130, col=WHITE, rot=-4, bg=RED)),
        (T("queda."), T("Lo corta"), st("¡SE LO QUEDA!", size=120)),
        (T("doscientos"), T("y lo"), st("240 TROZOS", size=150)),
        (T("tarros."), T("Lo despiden."), st("EN TARROS", size=140)),
        (T("despiden."), T("Se muda,"), st("¡DESPEDIDO!", size=150, col=WHITE, rot=5, bg=RED)),
        (T("sidra."), T("Hasta que,"), st("CAJA DE SIDRA", size=110)),
        (T("1978,"), T("un periodista"), st("1978", size=180)),
        (T("encuentra."), T("¿El genio?"), st("¡LO ENCUENTRA!", size=120, col=WHITE, rot=-3, bg=RED)),
        (T("Einstein."), T("¿Qué harías"), st("¡ALBERT EINSTEIN!", size=110, col=WHITE, rot=-4, bg=RED)),
        (T("¿Qué harías"), T("Porque"), lambda ctx, u: comment_card(ctx, ["¿QUÉ HARÍAS", "TÚ CON ÉL?"], u)),
        (T("famoso:"), end, st("+20 AÑOS", size=150, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.5, False), 0.25),
             (2.7, A_.whoosh(0.4), 0.3),
             (T("1955,") + 0.05, A_.whoosh(0.4, False), 0.3),
             (T("Hace") + 0.05, A_.whoosh(0.3), 0.3),
             (T("queda.") - 0.05, A_.pop(400, 900, 0.15), 0.4),
             (T("Lo corta") + 0.05, A_.whoosh(0.3, False), 0.3)]
            + [(T("Lo corta") + 2.2 + k * 0.12, A_.pop(700, 1100, 0.05), 0.2) for k in range(8)]
            + [(T("Lo despiden.") + 0.1, A_.boom(0.2), 0.35),
               (T("Se muda,") + 0.05, A_.whoosh(1.2), 0.3),
               (T("Hasta que,") + 0.05, A_.whoosh(0.3, False), 0.3)]
            + [(T("Hasta que,") + 0.6 + k * 0.125, A_.tick(), 0.25) for k in range(20)]
            + [(T("Hasta que,") + 3.42, A_.boom(0.3), 0.4),
               (T("¿El genio?"), A_.whoosh(0.4, False), 0.3),
               (T("Albert") - 0.05, A_.boom(0.4), 0.45),
               (T("¿Qué harías") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Porque") + 0.05, A_.whoosh(0.25, False), 0.3)])
