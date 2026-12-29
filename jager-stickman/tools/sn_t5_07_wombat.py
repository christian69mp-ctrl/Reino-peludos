"""Reel T5-07 · «Hay un animal que hace algo en forma de cubo…» (el wómbat y sus cacas cúbicas; estudio de 2018, Ig Nobel).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): el monte australiano con eucaliptos y madriguera,
los cubitos sobre la roca y el tronco, una fábrica (que no es), el intestino, la medalla y el wómbat, que es una silueta
hasta «El wómbat.». Segundo remate en «Caca.»."""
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
CLAVES = ["animal", "cubo", "científicos", "años", "fábrica", "Australia", "madrigueras", "rocas", "troncos", "territorio",
          "cúbico", "rueda", "2018", "intestino", "premio", "wómbat", "cubos", "Caca", "caca"]
ES = os.path.join(F3D, "t4_escenarios")
BUSH, LAB = f"{ES}/bush_a", f"{ES}/lab_a"
J = lambda **k: JR(**{**dict(x=810, ground=1930, scale=1.9), **k})
FIJO = lambda f: (lambda ctx, u: f(ctx, 1.0))


def roca_cubos(ctx, lt=0.0, x=380, y=1760, s=1.6):
    sprite(ctx, "cubos_a", x, y, s)


def wombat(ctx, x, lt, s=1.2, y=1640, sil=0.0, anda=True, flip=False):
    sprite(ctx, f"wombat_{'ab'[int(lt * 6) % 2]}" if anda else "wombat_c", x, y - (abs(math.sin(lt * 6 * math.pi / 2)) * 6 if anda else 0), s, flip=flip, sil=sil)


def tachon(ctx, u, x=540, y=1300, r=260):
    """Aspa roja que tacha (dibujada en dos trazos)."""
    ctx.save(); ctx.set_source_rgb(*RED); ctx.set_line_width(42); ctx.set_line_cap(1)
    for k, (a, b) in enumerate((((-1, -1), (1, 1)), ((1, -1), (-1, 1)))):
        v = max(0.0, min(1.0, (u - k * 0.15) / 0.15))
        if v > 0:
            ctx.move_to(x + a[0] * r, y + a[1] * r); ctx.line_to(x + lerp(a[0], b[0], v) * r, y + lerp(a[1], b[1], v) * r); ctx.stroke()
    ctx.restore()


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · gancho: unos cubitos marrones sobre una roca; Jager los estudia con curiosidad
        S(0.0, "No,", BUSH,
          cam=lambda self, lt: (lerp(520, 500, ease(lt / 6)), lerp(1350, 1400, ease(lt / 6)), lerp(1.3, 1.4, ease(lt / 6))),
          jager=lambda self, lt: (pose("agachado" if lt < 3.0 else "rascarse", J(x=760), expr="sorprendido" if lt < 3.0 else "confundido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: roca_cubos(ctx, lt)),
        # 1 · «No, no es una fábrica.» — aparece una fábrica y se tacha
        S("No,", "Vive", BUSH,
          barrido=1,
          cam=lambda self, lt: (540, 1250, 1.15),
          jager=lambda self, lt: (pose("stop", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "fabrica_a", 400, 1650, max(0.02, 1.5 * back(win(lt, 0.0, 0.4)))),
                                         tachon(ctx, lt - 1.0, 400, 1420, 230))),
        # 2 · «Vive en Australia, cava madrigueras y lo deja encima de rocas y troncos para marcar su territorio.»
        S("Vive", "Como", BUSH,
          barrido=-1,
          cam=lambda self, lt: (lerp(480, 560, ease(lt / 5.6)), lerp(1200, 1300, ease(lt / 5.6)), lerp(1.1, 1.25, ease(lt / 5.6))),
          jager=lambda self, lt: (pose("presentar" if lt < 2.2 else "explicar", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (wombat(ctx, lerp(150, 330, ease(win(lt, 0.8, 2.4))), lt, 0.9, 1480, sil=1.0, anda=lt < 2.4),
                                         sprite(ctx, "cubos_a", 250, 1800, max(0.02, 1.4 * back(win(lt, 2.6, 3.0)))),
                                         sprite(ctx, "cubos_c", 560, 1700, max(0.02, 1.1 * back(win(lt, 3.3, 3.7)))))),
        # 3 · «Como es cúbico, no rueda.» — Jager le da un toquecito a un cubo… y no rueda
        S("Como", "En 2018,", BUSH,
          barrido=1,
          cam=lambda self, lt: (lerp(560, 580, ease(lt / 1.9)), lerp(1350, 1420, ease(lt / 1.9)), lerp(1.22, 1.32, ease(lt / 1.9))),
          jager=lambda self, lt: (pose("senalar_abajo" if lt < 1.1 else "facepalm", J(x=760), expr="hablando" if lt < 1.1 else "agobiado", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "cubos_b", 560 - 25 * math.sin(math.pi * win(lt, 0.4, 0.9)), 1900, 1.9,
                                               rot=-0.35 * math.sin(math.pi * win(lt, 0.4, 0.9)))),
        # 4 · «En 2018, un equipo lo estudió por dentro: la forma sale del intestino, que estira más por unas zonas que por otras.»
        S("En 2018,", "Hasta", LAB,
          barrido=-1,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 7)), lerp(1200, 1260, ease(lt / 7)), lerp(1.15, 1.28, ease(lt / 7))),
          jager=lambda self, lt: (pose("explicar_uno" if lt < 3.4 else "explicar", JR(x=820, ground=1950, scale=2.0), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "intestino_a", 420, 1230, max(0.02, 1.25 * back(win(lt, 2.8, 3.3)))),
                                         sprite(ctx, "cubos_b", lerp(560, 640, ease(win(lt, 5.0, 6.0))), 1240, 0.9) if lt > 5.0 else None)),
        # 5 · «Hasta les dieron un premio.» — medalla
        S("Hasta", "¿El", LAB,
          cam=lambda self, lt: (540, 1220, lerp(1.2, 1.25, lt / 1.7)),
          jager=lambda self, lt: (pose("celebrar", JR(x=820, ground=1950, scale=2.0), expr="feliz", look_x=-1).copy(hip_lift=hop(lt, 0.9, 45)), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "medalla_a", 430, 1380, max(0.02, 1.6 * back(win(lt, 0.8, 1.2))), rot=0.1 * math.sin(lt * 4))),
        # 6 · «¿El animal?» — la silueta asoma de la madriguera
        S("¿El", "El wómbat.", BUSH,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 460, ease(lt / 0.9)), lerp(1250, 1350, ease(lt / 0.9)), lerp(1.15, 1.35, ease(lt / 0.9))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: wombat(ctx, 400, lt, 1.5, 1740, sil=1.0, anda=False)),
        # 7 · REVELACIÓN «El wómbat.»
        S("El wómbat.", "¿Y lo que", BUSH,
          cam=lambda self, lt: (lerp(460, 540, ease_out(min(1, lt))), lerp(1350, 1250, ease_out(min(1, lt))), lerp(1.35, 1.18, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("enamorado", J(), expr="enamorado", look_x=-1).copy(hip_lift=hop(lt, 0.02, 50)), ()),
          mid=lambda self, ctx, lt, jp: wombat(ctx, 400, lt, 1.5, 1740, sil=1 - ease(win(lt, 0.0, 0.3)), anda=False),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 8 · «¿Y lo que hace en cubos?» — zoom a los cubitos
        S("¿Y lo que", "Caca.", BUSH,
          cam=lambda self, lt: (lerp(540, 460, ease(lt / 1.4)), lerp(1250, 1500, ease(lt / 1.4)), lerp(1.18, 1.55, ease(lt / 1.4))),
          jager=lambda self, lt: (pose("pensando", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (wombat(ctx, 270, lt, 1.1, 1640, anda=False), roca_cubos(ctx, lt, 470, 1800, 1.5))),
        # 9 · SEGUNDO REMATE «Caca.» — asco
        S("Caca.", "¿Lo sabías?", BUSH,
          cam=lambda self, lt: (lerp(460, 540, ease_out(min(1, lt / 0.6))), lerp(1500, 1300, ease_out(min(1, lt / 0.6))), lerp(1.55, 1.2, ease_out(min(1, lt / 0.6)))),
          jager=lambda self, lt: (pose("stop", J(), expr="asco", look_x=-1).copy(hip_lift=hop(lt, 0.02, 40)), ()),
          mid=lambda self, ctx, lt, jp: (wombat(ctx, 270, lt, 1.1, 1640, anda=False), roca_cubos(ctx, lt, 470, 1800, 1.5)),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02, 0.12, 0.5)),
        # 10 · tarjeta «¿Lo sabías?»
        S("¿Lo sabías?", "Porque", BUSH,
          cam=lambda self, lt: (540, 1250, lerp(1.18, 1.22, lt / 1.7)),
          jager=lambda self, lt: (pose("doble_pulgar", J(), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (wombat(ctx, lerp(230, 120, lt / 1.7), lt, 1.1, 1640, flip=True), roca_cubos(ctx, lt, 470, 1800, 1.5))),
        # 11 · bucle «Porque sí, en Australia, hasta la caca:» — la roca con cubitos del gancho
        S("Porque", tm.end + 1, BUSH,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 520, ease(lt / 2.9)), lerp(1250, 1350, ease(lt / 2.9)), lerp(1.18, 1.3, ease(lt / 2.9))),
          jager=lambda self, lt: (pose("senalar_izq" if lt < 1.7 else "agachado", J(x=760), expr="picaro" if lt < 1.7 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: roca_cubos(ctx, lt)),
    ]


def golpes(tm):
    return [tm.at("El wómbat."), tm.at("Caca.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("No,"), portada_st("LO HACE", 300, 150)),
        (0.0, T("No,"), portada_st("EN CUBOS", 450, 150, YEL, 3, None)),
        (T("científicos"), T("No,"), st("¿¡CÓMO!?", size=150, y=560)),
        (T("fábrica."), T("Vive"), st("NO ES UNA FÁBRICA", size=95)),
        (T("Australia,"), T("cava"), st("AUSTRALIA", size=140)),
        (T("territorio."), T("Como"), st("¡ESTO ES MÍO!", size=120, col=WHITE, rot=3, bg=RED)),
        (T("rueda."), T("En 2018,"), st("NO RUEDA", size=150)),
        (T("2018,"), T("un"), st("2018", size=170)),
        (T("intestino,"), T("Hasta"), st("EL INTESTINO", size=120, col=WHITE, rot=-3, bg=RED)),
        (T("premio."), T("¿El"), st("¡PREMIO IG NOBEL!", size=100)),
        (T("wómbat."), T("¿Y lo que"), st("¡EL WÓMBAT!", size=150, col=WHITE, rot=-4, bg=RED)),
        (T("Caca."), T("¿Lo sabías?"), st("¡CACA CÚBICA!", size=140, col=WHITE, rot=4, bg=(0.45, 0.28, 0.12))),
        (T("¿Lo sabías?"), T("Porque"), lambda ctx, u: comment_card(ctx, ["¿LO", "SABÍAS?"], u)),
        (T("caca:", 1), end, st("CACA EN CUBOS", size=110, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.5, False), 0.25),
             (T("No,") + 0.05, A_.pop(300, 700, 0.15), 0.35),
             (T("No,") + 1.0, A_.whoosh(0.15), 0.4),
             (T("No,") + 1.15, A_.whoosh(0.15), 0.4),
             (T("Vive") + 0.05, A_.whoosh(0.3, False), 0.3),
             (T("Vive") + 2.6, A_.pop(260, 600, 0.12), 0.35),
             (T("Vive") + 3.3, A_.pop(260, 600, 0.12), 0.35),
             (T("Como") + 0.45, A_.tick(), 0.4),
             (T("Como") + 0.85, A_.tick(), 0.4),
             (T("En 2018,") + 0.05, A_.whoosh(0.3), 0.3),
             (T("En 2018,") + 2.8, A_.pop(300, 700, 0.15), 0.35),
             (T("Hasta") + 0.8, A_.pop(400, 900, 0.15), 0.4),
             (T("¿El"), A_.whoosh(0.4, False), 0.3),
             (T("El wómbat.") - 0.05, A_.boom(0.4), 0.4),
             (T("Caca.") - 0.05, A_.boom(0.3), 0.4),
             (T("¿Lo sabías?") + 0.2, A_.whoosh(0.5), 0.3),
             (T("Porque") + 0.05, A_.whoosh(0.25, False), 0.3)])
