"""Reel T6-09 · «Este sitio es más antiguo que el Imperio azteca» (Universidad de Oxford: docencia documentada desde 1096;
Tenochtitlan, 1325).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): Tenochtitlan con el Templo Mayor y el lago, el
edificio gótico con torre (de noche y a oscuras antes del desvelo; con las ventanas encendidas al desvelar), la carabela, la
imprenta, el reloj de bolsillo, el aula y el birrete. La línea del tiempo es 2D. El sitio se queda a oscuras hasta «La
Universidad de Oxford»; lo que hacían, hasta «Dar clase»."""
import math
import os

import cairo

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, en_cabeza, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "minueto_moda"
CLAVES = ["antiguo", "Imperio", "azteca", "aztecas", "capital", "1325", "doscientos", "años", "mismo", "días", "1096",
          "Colón", "imprenta", "relojes", "funcionaba", "abierto", "hoy", "Universidad", "Oxford", "clase"]
ES = os.path.join(F3D, "t4_escenarios")
OX, OXL, AZT, AULA = f"{ES}/oxford_a", f"{ES}/oxford_b", f"{ES}/tenochtitlan_a", f"{ES}/aula_a"
J = lambda **k: JR(**{**dict(x=830, ground=1960, scale=1.9), **k})


def noche(ctx, a=0.82):
    """Deja el edificio a oscuras (silueta nocturna) antes del desvelo."""
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgba(0, 0.03, 0.04, 0.12, a * 0.75); g.add_color_stop_rgba(0.6, 0.01, 0.01, 0.04, a); g.add_color_stop_rgba(1, 0.01, 0.01, 0.03, a * 0.9)
    ctx.save(); ctx.set_source(g); ctx.paint(); ctx.restore()
    ctx.save(); ctx.set_source_rgba(1, 1, 0.95, 0.9)
    for k in range(40):
        ctx.arc((k * 197) % 1080, (k * 83) % 600 + 40, 2 + k % 3, 0, 7); ctx.fill()
    ctx.restore()


def linea_tiempo(ctx, u, y=930):
    """Línea del tiempo 2D: 1096 → 1325 → 1492 → hoy."""
    x0, x1 = 170, 930
    ctx.save(); ctx.set_line_cap(1); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(12)
    ctx.move_to(x0, y); ctx.line_to(lerp(x0, x1, ease(min(1, u * 1.6))), y); ctx.stroke(); ctx.restore()
    for k, (anio, lab, col) in enumerate(((1096, "1096", YEL), (1325, "1325", (0.4, 0.9, 0.6)), (1492, "1492", WHITE), (2026, "HOY", WHITE))):
        f = (anio - 1096) / (2026 - 1096); x = lerp(x0 + 40, x1 - 40, f)
        a = min(1, max(0, (u * 1.6 - f) * 4))
        if a > 0:
            ctx.save(); ctx.set_source_rgba(*col, a); ctx.arc(x, y, 20, 0, 7); ctx.fill(); ctx.restore()
            st(lab, x, y - 80 if k % 2 == 0 else y + 90, 70 if k else 90, col, 0)(ctx, a)


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    A2 = T("Así que,")
    return [
        # 0 · gancho: un edificio a oscuras en la noche
        S(0.0, "Cuando", OX,
          cam=lambda self, lt: (lerp(540, 520, ease(lt / 3.3)), lerp(1150, 1100, ease(lt / 3.3)), lerp(1.15, 1.25, ease(lt / 3.3))),
          jager=lambda self, lt: (pose("senalar", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: noche(ctx)),
        # 1 · «Cuando los aztecas fundaron su gran capital, en 1325,» — Tenochtitlan
        S("Cuando", "aquí", AZT,
          barrido=1,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 4.4)), lerp(1050, 1150, ease(lt / 4.4)), lerp(1.35, 1.15, ease(lt / 4.4))),
          jager=lambda self, lt: (pose("presentar", J(), expr="hablando", look_x=-1), ())),
        # 2 · «aquí ya se llevaba más de doscientos años haciendo lo mismo, todos los días.»
        S("aquí", "Hay", OX,
          barrido=-1,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 5)), lerp(1150, 1200, ease(lt / 5)), lerp(1.2, 1.1, ease(lt / 5))),
          jager=lambda self, lt: (pose("contar" if lt < 3.2 else "mareado", J(), expr="hablando" if lt < 3.2 else "mareado", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: noche(ctx)),
        # 3 · «Hay constancia desde 1096.» — la línea del tiempo
        S("Hay", "Antes", OX,
          barrido=1,
          cam=lambda self, lt: (540, 1200, lerp(1.1, 1.15, lt / 2.7)),
          jager=lambda self, lt: (pose("explicar_uno", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (noche(ctx, 0.88), linea_tiempo(ctx, win(lt, 0.3, 2.6)))),
        # 4 · «Antes de que existieran Colón, la imprenta o los relojes de bolsillo, ya funcionaba.»
        S("Antes", "Y sigue", OX,
          barrido=-1,
          cam=lambda self, lt: (540, lerp(1300, 1350, ease(lt / 5.3)), lerp(1.2, 1.28, ease(lt / 5.3))),
          jager=lambda self, lt: (pose("pensando" if lt < 4.2 else "victoria", J(), expr="pensativo" if lt < 4.2 else "feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (noche(ctx, 0.88),
                                         sprite(ctx, "carabela_a", 300, 1500, max(0.02, 0.8 * back(win(lt, 1.1, 1.5)))) if lt > 1.1 else None,
                                         sprite(ctx, "imprenta_a", 560, 1900, max(0.02, 0.75 * back(win(lt, 1.9, 2.3)))) if lt > 1.9 else None,
                                         sprite(ctx, "reloj_bolsillo_a", 260, 1800, max(0.02, 0.7 * back(win(lt, 2.9, 3.3)))) if lt > 2.9 else None)),
        # 5 · «Y sigue abierto hoy.»
        S("Y sigue", "¿El sitio?", OX,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 500, ease(lt / 1.5)), lerp(1200, 1100, ease(lt / 1.5)), lerp(1.15, 1.3, ease(lt / 1.5))),
          jager=lambda self, lt: (pose("pulgar_arriba", J(), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: noche(ctx)),
        # 6 · «¿El sitio?» — hacia la torre a oscuras
        S("¿El sitio?", "La Universidad", OX,
          cam=lambda self, lt: (lerp(500, 540, ease(lt)), lerp(1100, 900, ease(lt)), lerp(1.3, 1.6, ease(lt))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: noche(ctx)),
        # 7 · REVELACIÓN «La Universidad de Oxford.» — se encienden todas las ventanas
        S("La Universidad", "¿Y lo", OXL,
          cam=lambda self, lt: (540, lerp(900, 1150, ease_out(min(1, lt))), lerp(1.6, 1.12, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("flipando", J(), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.02, 55)), ()),
          mid=lambda self, ctx, lt, jp: noche(ctx, 0.82 * (1 - ease(win(lt, 0.0, 0.35)))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 8 · «¿Y lo que hacían?» — un aula vacía, en penumbra
        S("¿Y lo", "Dar clase.", AULA,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 520, ease(lt)), lerp(1200, 1150, ease(lt)), lerp(1.15, 1.3, ease(lt))),
          jager=lambda self, lt: (pose("pensando", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: noche(ctx, 0.6)),
        # 9 · «Dar clase.» — luz, y a Jager le cae el birrete
        S("Dar clase.", "¿Te lo", AULA,
          cam=lambda self, lt: (540, 1200, lerp(1.3, 1.15, ease_out(min(1, lt * 2)))),
          jager=lambda self, lt: (pose("celebrar", J(), expr="feliz", look_x=-1).copy(hip_lift=hop(lt, 0.3, 50)), ()),
          front=lambda self, ctx, lt, jp: en_cabeza(ctx, jp, "birrete_a", 1.2, dy=-lerp(500, 0, ease(win(lt, 0.0, 0.3)))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02, 0.15, 0.6)),
        # 10 · tarjeta «¿Te lo esperabas?»
        S("¿Te lo", A2, OXL,
          cam=lambda self, lt: (540, 1200, lerp(1.12, 1.18, lt / 2)),
          jager=lambda self, lt: (pose("pensando", J(), expr="pensativo", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: en_cabeza(ctx, jp, "birrete_a", 1.2)),
        # 11 · bucle «Así que, si crees que tu cole es viejo:» — vuelve el edificio a oscuras del gancho
        S(A2, tm.end + 1, OX,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 540, lt), lerp(1150, 1150, lt), lerp(1.12, 1.15, ease(lt / 2.5))),
          jager=lambda self, lt: (pose("senalar" if lt < 1.5 else "sorpresa", J(), expr="picaro" if lt < 1.5 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: noche(ctx, 0.82 * ease(win(lt, 0.0, 0.6)))),
    ]


def golpes(tm):
    return [tm.at("La Universidad"), tm.at("Dar clase.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    aqui = T("aquí")
    return [
        (0.0, T("Cuando"), portada_st("MÁS ANTIGUA", 300, 140)),
        (0.0, T("Cuando"), portada_st("QUE LOS AZTECAS", 450, 115, YEL, 3, None)),
        (T("1325,"), T("aquí"), st("1325", size=180, col=WHITE, rot=-4, bg=RED)),
        (T("doscientos"), T("todos"), lambda ctx, u: st(f"+{int(229 * ease(min(1, u * (T('todos') - T('doscientos')) / 1.4)))} AÑOS", size=150)(ctx, u)),
        (T("todos"), T("Hay"), st("TODOS LOS DÍAS", size=110)),
        (T("1096."), T("Antes"), st("1096", size=170, col=WHITE, rot=-4, bg=RED, y=330)),
        (T("Colón,"), T("la imprenta"), st("COLÓN", size=130)),
        (T("imprenta"), T("o los"), st("IMPRENTA", size=130)),
        (T("relojes"), T("ya funcionaba."), st("RELOJ DE BOLSILLO", size=95)),
        (T("funcionaba."), T("Y sigue"), st("…Y YA FUNCIONABA", size=100, col=WHITE, rot=-3, bg=RED)),
        (T("abierto"), T("¿El sitio?"), st("SIGUE ABIERTO", size=120)),
        (T("Oxford."), T("¿Y lo"), st("¡OXFORD!", size=180, col=WHITE, rot=-4, bg=RED)),
        (T("clase."), T("¿Te lo"), st("¡DAR CLASE!", size=160, col=WHITE, rot=4, bg=RED)),
        (T("¿Te lo"), T("Así que,"), lambda ctx, u: comment_card(ctx, ["¿TE LO", "ESPERABAS?"], u)),
        (T("viejo:"), end, st("MÁS ANTIGUA QUE LOS AZTECAS", size=70, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    A_n = T("Antes")
    return ([(0.2, A_.whoosh(0.5, False), 0.25),
             (T("Cuando") + 0.05, A_.whoosh(0.4), 0.3),
             (T("1325,"), A_.boom(0.25), 0.35),
             (T("aquí") + 0.05, A_.whoosh(0.4, False), 0.3)]
            + [(T("doscientos") + k * 0.15, A_.tick(), 0.25) for k in range(9)]
            + [(T("Hay") + 0.05, A_.whoosh(0.3), 0.3),
               (T("Hay") + 0.3, A_.whoosh(1.4, False), 0.25),
               (A_n + 0.05, A_.whoosh(0.3, False), 0.3),
               (A_n + 1.1, A_.pop(400, 900, 0.12), 0.35),
               (A_n + 1.9, A_.pop(450, 950, 0.12), 0.35),
               (A_n + 2.9, A_.pop(500, 1000, 0.12), 0.35),
               (T("funcionaba.") - 0.05, A_.boom(0.25), 0.35),
               (T("Y sigue") + 0.05, A_.whoosh(0.3), 0.3),
               (T("¿El sitio?"), A_.whoosh(0.4, False), 0.3),
               (T("La Universidad") - 0.05, A_.boom(0.45), 0.45),
               (T("¿Y lo") + 0.05, A_.whoosh(0.3), 0.3),
               (T("Dar clase.") - 0.03, A_.pop(300, 900, 0.15), 0.45),
               (T("¿Te lo") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Así que,") + 0.05, A_.whoosh(0.25, False), 0.3)])
