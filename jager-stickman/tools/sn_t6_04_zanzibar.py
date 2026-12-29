"""Reel T6-04 · «Esto empezó a las nueve y dos… y a las nueve y cuarenta ya había terminado» (guerra anglo-zanzibariana, 27-8-1896).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): el muelle de Zanzíbar con el palacio blanco y la torre
del reloj, el gran reloj de latón (agujas en 2D), el sultán (de pie, sentado en el trono y huyendo) y los barcos de guerra.
Las explosiones son 2D. El desvelo es «Una guerra.»; sin cifras de víctimas."""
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
MUSIC = "marcha_romana"
CLAVES = ["nueve", "dos", "cuarenta", "terminado", "1896", "sultán", "primo", "trono", "permiso", "ultimátum", "Fuera",
          "cinco", "barcos", "fuego", "palacio", "escapa", "treinta", "minutos", "guerra", "corta", "historia"]
ES = os.path.join(F3D, "t4_escenarios")
PUERTO, BAHIA = f"{ES}/zanzibar_a", f"{ES}/oceano_b"
J = lambda **k: JR(**{**dict(x=820, ground=1930, scale=1.9), **k})
MAR_Y = 1200


def reloj(ctx, x, y, s, minutos):
    """Reloj de latón con agujas 2D; `minutos` = minutos desde las 9:00."""
    sprite(ctx, "reloj_pared_a", x, y, s)
    R_ = 170 * s; h = 9 + minutos / 60.0
    ctx.save(); ctx.set_line_cap(1); ctx.set_source_rgb(0.08, 0.08, 0.08)
    for ang, L, w in (((h % 12) / 12 * 2 * math.pi, 0.5, 14), ((minutos % 60) / 60 * 2 * math.pi, 0.78, 9)):
        ctx.set_line_width(w * s); ctx.move_to(x, y); ctx.line_to(x + math.sin(ang) * R_ * L, y - math.cos(ang) * R_ * L); ctx.stroke()
    ctx.set_source_rgb(0.75, 0.1, 0.1); ctx.arc(x, y, 9 * s, 0, 2 * math.pi); ctx.fill(); ctx.restore()


def barcos(ctx, lt, n=5, fuego=False):
    for k, (x, y, sc) in enumerate(((620, MAR_Y - 20, 0.55), (180, MAR_Y, 0.65), (880, MAR_Y + 20, 0.7), (420, MAR_Y + 70, 0.95), (760, MAR_Y + 150, 1.15))[:n]):
        sprite(ctx, "acorazado_a", x, y + 4 * math.sin(lt * 1.5 + k), sc * 0.75)
        if fuego:
            u = (lt * 1.3 + k * 0.37) % 1.0
            if u < 0.25:
                g = cairo.RadialGradient(x - 220 * sc, y - 90 * sc, 0, x - 220 * sc, y - 90 * sc, 110 * sc)
                g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.95 * (1 - u * 4)); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
                ctx.save(); ctx.set_source(g); ctx.arc(x - 220 * sc, y - 90 * sc, 110 * sc, 0, 7); ctx.fill(); ctx.restore()


def humo(ctx, lt, x=330, y=900):
    ctx.save()
    for k in range(9):
        u = (lt * 0.45 + k / 9) % 1.0
        ctx.set_source_rgba(0.25, 0.23, 0.22, 0.55 * (1 - u))
        ctx.arc(x + 60 * math.sin(k * 2.1) + u * 90, y - u * 420, 50 + u * 110, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    A2 = T("A las", 2)
    return [
        # 0 · gancho: el reloj corre de las 9:02 a las 9:40
        S(0.0, "1896.", PUERTO,
          cam=lambda self, lt: (lerp(540, 520, ease(lt / 5.8)), lerp(1250, 1200, ease(lt / 5.8)), lerp(1.18, 1.1, ease(lt / 5.8))),
          jager=lambda self, lt: (pose("senalar" if lt < 2.6 else "flipando", J(), expr="hablando" if lt < 2.6 else "flipando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: reloj(ctx, 400, 1350, 1.6, 2 if lt < 2.7 else lerp(2, 40, ease(win(lt, 2.7, 4.6))))),
        # 1 · «1896.» — panorámica del puerto
        S("1896.", "Muere", PUERTO,
          barrido=1,
          cam=lambda self, lt: (lerp(380, 560, ease(lt / 2.4)), lerp(1050, 1150, ease(lt / 2.4)), lerp(1.25, 1.05, ease(lt / 2.4))),
          jager=lambda self, lt: (pose("presentar", J(), expr="hablando", look_x=-1), ())),
        # 2 · «Muere el sultán de una isla africana y su primo se sienta en el trono sin permiso del Imperio británico.»
        S("Muere", "Le dan", PUERTO,
          barrido=-1,
          cam=lambda self, lt: (lerp(520, 540, ease(lt / 5.9)), lerp(1350, 1400, ease(lt / 5.9)), lerp(1.3, 1.38, ease(lt / 5.9))),
          jager=lambda self, lt: (pose("explicar" if lt < 2.3 else "explicar_uno", J(), expr="hablando" if lt < 4 else "picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "sultan_a", 380, 1900, 1.7, alpha=1 - ease(win(lt, 0.3, 1.2))) if lt < 1.2 else None,
                                         sprite(ctx, "sultan_c", 400, 1910, max(0.02, 1.7 * back(win(lt, 2.0, 2.5)))) if lt > 2.0 else None)),
        # 3 · «Le dan un ultimátum: «Fuera antes de las nueve».» — el reloj marca las 9:00
        S("Le dan", "No se va.", PUERTO,
          barrido=1,
          cam=lambda self, lt: (540, lerp(1300, 1250, ease(lt / 3.4)), lerp(1.25, 1.18, ease(lt / 3.4))),
          jager=lambda self, lt: (pose("stop", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: reloj(ctx, 400, 1350, max(0.02, 1.5 * back(win(lt, 0.0, 0.4))), lerp(-20, 0, ease(win(lt, 1.2, 2.6))))),
        # 4 · «No se va.» — el sultán en el trono, de brazos cruzados
        S("No se va.", A2, PUERTO,
          cam=lambda self, lt: (540, 1400, lerp(1.35, 1.4, lt)),
          jager=lambda self, lt: (pose("facepalm", J(), expr="agobiado", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "sultan_c", 400, 1910, 1.7)),
        # 5a · «A las nueve y dos, cinco barcos de guerra abren fuego» — la flota en la bahía
        S(A2, "sobre", BAHIA,
          barrido=-1,
          cam=lambda self, lt: (540 + (9 * math.sin(lt * 55) if lt > 2.3 else 0), lerp(1250, 1200, ease(lt / 3.1)), lerp(1.12, 1.05, ease(lt / 3.1))),
          jager=lambda self, lt: (pose("miedo" if lt > 2.3 else "contar", J(), expr="asustado" if lt > 2.3 else "hablando", look_x=-1).copy(hip_lift=hop(lt, 2.4, 50)), ()),
          mid=lambda self, ctx, lt, jp: barcos(ctx, lt, fuego=lt > 2.4),
          fg=lambda self, ctx, lt: [flash(ctx, lt, 2.4 + k * 0.4, 0.08, 0.35) for k in range(2)]),
        # 5b · «sobre el palacio.» — humo y temblor en el palacio
        S("sobre", "El nuevo", PUERTO,
          cam=lambda self, lt: (540 + 9 * math.sin(lt * 55) * (1 - win(lt, 0.4, 1.0)), lerp(1150, 1200, ease(lt)), lerp(1.08, 1.12, ease(lt))),
          jager=lambda self, lt: (pose("miedo", J(), expr="asustado", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: humo(ctx, lt + 0.5),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.05, 0.12, 0.6)),
        # 6 · «El nuevo sultán escapa por la puerta de atrás.»
        S("El nuevo", "¿Lo que", PUERTO,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 480, ease(lt / 3)), lerp(1350, 1400, ease(lt / 3)), lerp(1.3, 1.38, ease(lt / 3))),
          jager=lambda self, lt: (pose("senalar_izq", J(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "sultan_b", lerp(500, -250, ease(win(lt, 0.8, 2.6))), 1900 - abs(math.sin(lt * 14)) * 18, 1.7, flip=True),
                                         humo(ctx, lt, 250, 950))),
        # 7 · «¿Lo que duró solo treinta y ocho minutos?»
        S("¿Lo que", "Una guerra.", PUERTO,
          cam=lambda self, lt: (lerp(540, 460, ease(lt / 2.5)), lerp(1300, 1350, ease(lt / 2.5)), lerp(1.2, 1.4, ease(lt / 2.5))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: reloj(ctx, 400, 1380, 1.7, lerp(2, 40, ease(win(lt, 0.5, 2.0))))),
        # 8 · REVELACIÓN «Una guerra. La más corta de la historia.»
        S("Una guerra.", "¿Cuánto", BAHIA,
          cam=lambda self, lt: (lerp(460, 540, ease_out(min(1, lt))), lerp(1350, 1250, ease_out(min(1, lt))), lerp(1.4, 1.1, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("flipando", J(), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.02, 55)), ()),
          mid=lambda self, ctx, lt, jp: (barcos(ctx, lt, fuego=lt < 1.2), humo(ctx, lt + 3, 300, 1100)),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 9 · tarjeta «¿Cuánto habrías aguantado tú?»
        S("¿Cuánto", "Porque", PUERTO,
          cam=lambda self, lt: (540, 1300, lerp(1.2, 1.25, lt / 2.3)),
          jager=lambda self, lt: (pose("pensando", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: reloj(ctx, 400, 1400, 1.4, 40)),
        # 10 · bucle «Porque sí, a las nueve y dos:» — el reloj vuelve a las 9:02
        S("Porque", tm.end + 1, PUERTO,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 540, lt), lerp(1300, 1250, ease(lt / 2.2)), lerp(1.22, 1.18, ease(lt / 2.2))),
          jager=lambda self, lt: (pose("senalar" if lt < 1.3 else "sorpresa", J(), expr="picaro" if lt < 1.3 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: reloj(ctx, 400, 1350, 1.6, lerp(40, 62, ease(win(lt, 0.2, 1.6))))),
    ]


def golpes(tm):
    return [tm.at("A las", 2), tm.at("Una guerra.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    A2 = T("A las", 2)
    return [
        (0.0, T("1896."), portada_st("DURÓ 38", 300, 150)),
        (0.0, T("1896."), portada_st("MINUTOS", 450, 150, YEL, 3, None)),
        (T("dos"), T("y a"), st("9:02", size=170, y=700)),
        (T("cuarenta"), T("1896."), st("9:40", size=170, col=WHITE, rot=3, bg=RED, y=700)),
        (T("1896."), T("Muere"), st("1896", size=180)),
        (T("sultán"), T("y su"), st("ZANZÍBAR", size=140)),
        (T("permiso"), T("Le dan"), st("SIN PERMISO", size=130, col=WHITE, rot=-3, bg=RED)),
        (T("«Fuera"), T("No se va."), st("«FUERA ANTES DE LAS 9»", size=85)),
        (T("No se va."), A2, st("NO SE VA", size=150)),
        (T("cinco"), T("abren"), st("5 BARCOS", size=150)),
        (T("fuego"), T("El nuevo"), st("¡FUEGO!", size=170, col=WHITE, rot=-5, bg=RED)),
        (T("atrás."), T("¿Lo que"), st("¡POR DETRÁS!", size=130)),
        (T("treinta"), T("Una guerra."), st("38 MINUTOS", size=140)),
        (T("guerra.", 1), T("La más"), st("¡UNA GUERRA!", size=155, col=WHITE, rot=-4, bg=RED)),
        (T("La más"), T("¿Cuánto"), st("LA MÁS CORTA", size=140)),
        (T("¿Cuánto"), T("Porque"), lambda ctx, u: comment_card(ctx, ["¿CUÁNTO HABRÍAS", "AGUANTADO TÚ?"], u)),
        (T("dos:", 2), end, st("9:02", size=170, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    A2 = T("A las", 2)
    return ([(0.2, A_.whoosh(0.5, False), 0.25)]
            + [(2.7 + k * 0.2, A_.tick(), 0.3) for k in range(10)]
            + [(T("1896.") + 0.05, A_.whoosh(0.4), 0.3),
               (T("Muere") + 0.05, A_.whoosh(0.3, False), 0.3),
               (T("Muere") + 2.0, A_.pop(300, 700, 0.15), 0.35),
               (T("Le dan") + 0.05, A_.pop(400, 900, 0.15), 0.35),
               (T("No se va.") + 0.05, A_.whoosh(0.2), 0.3),
               (A2 + 0.05, A_.whoosh(0.3, False), 0.3)]
            + [(A2 + 2.4 + k * 0.45, A_.boom(0.35), 0.4) for k in range(4)]
            + [(T("El nuevo") + 0.8, A_.whoosh(0.6), 0.35),
               (T("¿Lo que") + 0.05, A_.whoosh(0.4, False), 0.3)]
            + [(T("¿Lo que") + 0.5 + k * 0.15, A_.tick(), 0.3) for k in range(10)]
            + [(T("Una guerra.") - 0.05, A_.boom(0.5), 0.45),
               (T("¿Cuánto") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Porque") + 0.05, A_.whoosh(0.25, False), 0.3)])
