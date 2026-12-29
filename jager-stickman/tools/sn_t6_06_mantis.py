"""Reel T6-06 · «Este animal da el puñetazo más rápido de la naturaleza» (galera mantis, Odontodactylus scyllarus; cavitación).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): el fondo marino en penumbra y con luz, la galera
mantis (mazas plegadas y golpe extendido), el caparazón de caracol (entero y roto), el cangrejo y la pecera. Las burbujas de
cavitación, el destello y el chasquido son 2D. La galera es una silueta hasta «La galera mantis»."""
import math
import os

import cairo

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, burbuja_pop, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "tribal_hielo"
CLAVES = ["puñetazo", "rápido", "naturaleza", "golpe", "tres", "milésimas", "agua", "burbujas", "estallan", "destello",
          "luz", "calor", "chasquido", "falla", "conchas", "caracol", "cangrejo", "galera", "mantis", "dedo"]
ES = os.path.join(F3D, "t4_escenarios")
LUZ, OSCURO = f"{ES}/mar_a", f"{ES}/mar_b"
J = lambda **k: JR(**{**dict(x=840, ground=1960, scale=1.9), **k})
MX, MY, MS = 560, 1780, 0.66          # galera mantis: ancla y escala
PUNO = (MX - 480 * MS, MY - 110 * MS)  # punta de la maza con el golpe extendido


def mantis(ctx, x, y, s, golpe=False, sil=0.0, alpha=1.0):
    if sil > 0:
        g = cairo.RadialGradient(x, y - 120 * s, 0, x, y - 120 * s, 420 * s)
        g.add_color_stop_rgba(0, 0.3, 1.0, 0.6, 0.45 * sil); g.add_color_stop_rgba(1, 0.3, 1.0, 0.6, 0)
        ctx.save(); ctx.set_source(g); ctx.arc(x, y - 120 * s, 420 * s, 0, 7); ctx.fill(); ctx.restore()
    sprite(ctx, f"mantis_{'b' if golpe else 'a'}", x, y, s, sil=sil, alpha=alpha)


def golpea(lt, periodo=1.2, fase=0.0):
    return ((lt + fase) % periodo) < 0.18


def lineas(ctx, x, y, a=1.0):
    ctx.save(); ctx.set_source_rgba(1, 1, 1, 0.8 * a); ctx.set_line_width(7); ctx.set_line_cap(1)
    for k in range(5):
        yy = y - 60 + k * 30
        ctx.move_to(x + 60, yy); ctx.line_to(x + 230 - k % 2 * 40, yy); ctx.stroke()
    ctx.restore()


def burbujas(ctx, x, y, u, n=9):
    """Burbujas de cavitación que se abren delante de la maza (u 0..1)."""
    ctx.save()
    for k in range(n):
        a = k * 2.4; r = (14 + 10 * (k % 3)) * ease(min(1, u * 1.5 - k * 0.05)) if u * 1.5 > k * 0.05 else 0
        if r <= 0:
            continue
        bx = x - 30 - 70 * u * math.cos(a) ** 2; by = y + 50 * math.sin(a) * u
        ctx.arc(bx, by, r, 0, 7); ctx.set_source_rgba(0.85, 0.95, 1.0, 0.35); ctx.fill_preserve()
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def destello(ctx, x, y, u):
    if not 0 < u < 1:
        return
    g = cairo.RadialGradient(x, y, 0, x, y, 260 * (0.4 + u))
    g.add_color_stop_rgba(0, 1, 1, 0.9, 1 - u); g.add_color_stop_rgba(0.35, 1, 0.7, 0.2, 0.7 * (1 - u)); g.add_color_stop_rgba(1, 1, 0.4, 0.1, 0)
    ctx.save(); ctx.set_source(g); ctx.arc(x, y, 260 * (0.4 + u), 0, 7); ctx.fill(); ctx.restore()


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    A2 = T("Así que,", 1)
    return [
        # 0 · gancho: la silueta golpea en la penumbra (y la cámara tiembla con cada golpe)
        S(0.0, "Su golpe", OSCURO,
          cam=lambda self, lt: (lerp(520, 500, ease(lt / 3.7)) + (10 if golpea(lt) else 0), lerp(1350, 1300, ease(lt / 3.7)), lerp(1.25, 1.15, ease(lt / 3.7))),
          jager=lambda self, lt: (pose("sorpresa", J(), expr="sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (mantis(ctx, MX, MY, MS, golpea(lt), sil=1.0),
                                         burbuja_pop(ctx, *PUNO, 0.8, lt % 1.2, 0.02)),
          fg=lambda self, ctx, lt: flash(ctx, lt % 1.2, 0.02, 0.08, 0.25)),
        # 1 · «Su golpe dura menos de tres milésimas de segundo.» — a cámara superlenta
        S("Su golpe", "Es tan", OSCURO,
          barrido=1,
          cam=lambda self, lt: (lerp(480, 420, ease(lt / 3.4)), lerp(1450, 1500, ease(lt / 3.4)), lerp(1.35, 1.55, ease(lt / 3.4))),
          jager=lambda self, lt: (pose("contar", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (mantis(ctx, MX + (-40 * ease(win(lt, 1.0, 2.6))), MY, MS, lt > 1.0, sil=1.0),
                                         lineas(ctx, PUNO[0] - 40 * ease(win(lt, 1.0, 2.6)), PUNO[1], win(lt, 1.0, 1.4)) if lt > 1.0 else None)),
        # 2 · «Es tan rápido que el agua delante del puño se abre y forma burbujas…»
        S("Es tan", "y cuando", OSCURO,
          barrido=-1,
          cam=lambda self, lt: (lerp(420, 330, ease(lt / 4.4)), lerp(1500, 1480, ease(lt / 4.4)), lerp(1.5, 1.85, ease(lt / 4.4))),
          jager=lambda self, lt: (pose("explicar", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (mantis(ctx, MX, MY, MS, lt > 1.4, sil=1.0),
                                         burbujas(ctx, *PUNO, win(lt, 1.6, 3.4)) if lt > 1.6 else None)),
        # 3 · «y cuando esas burbujas estallan, sueltan un destello de luz, calor y un chasquido.»
        S("y cuando", "Así que,", OSCURO,
          barrido=1,
          cam=lambda self, lt: (lerp(330, 480, ease(lt / 5.2)) + (12 * math.sin(lt * 70) if 1.1 < lt < 1.5 or 4.3 < lt < 4.7 else 0),
                                lerp(1480, 1400, ease(lt / 5.2)), lerp(1.85, 1.35, ease(lt / 5.2))),
          jager=lambda self, lt: (pose("miedo" if lt > 1.1 else "senalar", J(), expr="asustado" if lt > 1.1 else "hablando", look_x=-1)
                                  .copy(hip_lift=hop(lt, 1.12, 55)), ()),
          mid=lambda self, ctx, lt, jp: (mantis(ctx, MX, MY, MS, True, sil=1.0),
                                         burbujas(ctx, *PUNO, 1 - win(lt, 0.9, 1.15)) if lt < 1.15 else None,
                                         destello(ctx, PUNO[0] - 40, PUNO[1], win(lt, 1.1, 2.6)),
                                         burbuja_pop(ctx, PUNO[0] - 40, PUNO[1], 1.4, lt, 4.3)),
          fg=lambda self, ctx, lt: (flash(ctx, lt, 1.12, 0.2, 0.9), flash(ctx, lt, 2.5, 0.15, 0.3))),
        # 4 · «Así que, si falla el golpe, la burbuja le da por él.» — el caracol recibe la onda igualmente
        S("Así que,", "Rompe", OSCURO,
          barrido=-1,
          cam=lambda self, lt: (lerp(480, 400, ease(lt / 3.4)), lerp(1450, 1500, ease(lt / 3.4)), lerp(1.4, 1.5, ease(lt / 3.4))),
          jager=lambda self, lt: (pose("explicar_uno", J(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "concha_a", PUNO[0] - 30, MY + 10, 0.7, rot=-0.3 * win(lt, 1.9, 2.1) * (1 - win(lt, 2.1, 2.5))),
                                         mantis(ctx, MX, MY, MS, 1.7 < lt < 2.1, sil=1.0),
                                         burbujas(ctx, *PUNO, win(lt, 1.7, 1.95)) if 1.7 < lt < 1.95 else None,
                                         destello(ctx, PUNO[0] - 40, PUNO[1], win(lt, 1.95, 2.8))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 1.95, 0.12, 0.5)),
        # 5 · «Rompe conchas de caracol y cangrejo como si nada.»
        S("Rompe", "¿El animal?", OSCURO,
          barrido=1,
          cam=lambda self, lt: (lerp(400, 480, ease(lt / 3)), lerp(1500, 1450, ease(lt / 3)), lerp(1.5, 1.38, ease(lt / 3))),
          jager=lambda self, lt: (pose("flipando" if lt > 0.6 else "sorpresa", J(), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.5, 40)), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "concha_b" if lt > 0.5 else "concha_a", PUNO[0] - 30, MY + 10, 0.7),
                                         sprite(ctx, "cangrejo_a", PUNO[0] - 80 + 60 * ease(win(lt, 1.6, 2.0)), MY - 30 - (200 * math.sin(math.pi * win(lt, 1.6, 2.4))),
                                                0.6, rot=6 * win(lt, 1.6, 2.4)) if lt > 1.0 else None,
                                         mantis(ctx, MX, MY, MS, golpea(lt, 1.1, 0.65), sil=1.0)),
          fg=lambda self, ctx, lt: (flash(ctx, lt, 0.5, 0.1, 0.4), flash(ctx, lt, 1.6, 0.1, 0.4))),
        # 6 · «¿El animal?» — la silueta, de cerca
        S("¿El animal?", "La galera", OSCURO,
          cam=lambda self, lt: (lerp(480, 380, ease(lt)), lerp(1450, 1520, ease(lt)), lerp(1.38, 1.7, ease(lt))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: mantis(ctx, MX, MY, MS, False, sil=1.0)),
        # 7 · REVELACIÓN «La galera mantis.» — se enciende con todos sus colores
        S("La galera", "Mide", LUZ,
          cam=lambda self, lt: (lerp(380, 520, ease_out(min(1, lt))), lerp(1520, 1400, ease_out(min(1, lt))), lerp(1.7, 1.3, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("flipando", J(), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.02, 55)), ()),
          mid=lambda self, ctx, lt, jp: mantis(ctx, MX, MY, MS * (1 + 0.15 * back(win(lt, 0.0, 0.4)) - 0.15 * win(lt, 0.0, 0.4)), golpea(lt, 0.8, 0.5),
                                               sil=1 - ease(win(lt, 0.0, 0.3))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 8 · «Mide como un dedo.» — encoge hasta caber junto al dedo de Jager
        S("Mide", "¿Te", LUZ,
          cam=lambda self, lt: (lerp(520, 640, ease(lt / 1.3)), lerp(1400, 1350, ease(lt / 1.3)), lerp(1.3, 1.55, ease(lt / 1.3))),
          jager=lambda self, lt: (pose("senalar_abajo", J(), expr="sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: mantis(ctx, lerp(MX, 660, ease(win(lt, 0.0, 0.8))), lerp(MY, 1700, ease(win(lt, 0.0, 0.8))),
                                               lerp(MS, 0.14, ease(win(lt, 0.0, 0.8))), False)),
        # 9 · tarjeta «¿Te atreverías a echarle un pulso?»
        S("¿Te", A2, LUZ,
          cam=lambda self, lt: (540, 1350, lerp(1.25, 1.3, lt / 2.7)),
          jager=lambda self, lt: (pose("biceps", J(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: mantis(ctx, MX, MY, MS * 0.9, golpea(lt, 1.0), False)),
        # 10 · «Así que, si un día ves uno en un acuario,» — la pecera
        S(A2, "piensa:", LUZ,
          barrido=1,
          cam=lambda self, lt: (lerp(500, 480, ease(lt / 2.6)), lerp(1400, 1450, ease(lt / 2.6)), lerp(1.25, 1.35, ease(lt / 2.6))),
          jager=lambda self, lt: (pose("senalar_izq", J(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "pecera_a", 400, 1880, 1.2), mantis(ctx, 420, 1800, 0.25, golpea(lt, 1.0)))),
        # 11 · bucle «piensa:» — vuelve el gancho
        S("piensa:", tm.end + 1, OSCURO,
          cam=lambda self, lt: (520, 1350, 1.25),
          jager=lambda self, lt: (pose("sorpresa", J(), expr="sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: mantis(ctx, MX, MY, MS, golpea(lt, 1.2, 0.5), sil=1.0)),
    ]


def golpes(tm):
    return [tm.at("estallan,"), tm.at("La galera")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Su golpe"), portada_st("EL PUÑETAZO", 300, 130)),
        (0.0, T("Su golpe"), portada_st("MÁS RÁPIDO", 450, 140, YEL, 3, None)),
        (T("milésimas"), T("Es tan"), st("0,003 s", size=170, col=WHITE, rot=-4, bg=RED)),
        (T("burbujas…"), T("y cuando"), st("BURBUJAS", size=140)),
        (T("luz,"), T("calor"), st("¡LUZ!", size=170)),
        (T("calor"), T("y un"), st("¡CALOR!", size=160, col=WHITE, rot=4, bg=RED)),
        (T("chasquido."), T("Así que,"), st("¡CLAC!", size=180)),
        (T("falla"), T("la burbuja"), st("SI FALLA…", size=130)),
        (T("caracol"), T("y cangrejo"), st("CRAC", size=160)),
        (T("cangrejo"), T("¿El animal?"), st("¡CRAC!", size=170, col=WHITE, rot=5, bg=RED)),
        (T("mantis."), T("Mide"), st("¡GALERA MANTIS!", size=120, col=WHITE, rot=-4, bg=RED)),
        (T("dedo."), T("¿Te"), st("~10 cm", size=160)),
        (T("¿Te"), T("Así que,", 1), lambda ctx, u: comment_card(ctx, ["¿LE ECHAS", "UN PULSO?"], u)),
        (T("piensa:"), end, st("0,003 s", size=150, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.02, A_.boom(0.15), 0.3), (1.22, A_.boom(0.15), 0.3), (2.42, A_.boom(0.15), 0.3),
             (T("Su golpe") + 0.05, A_.whoosh(0.4), 0.3),
             (T("Su golpe") + 1.0, A_.whoosh(1.2, False), 0.35),
             (T("Es tan") + 0.05, A_.whoosh(0.3, False), 0.3)]
            + [(T("Es tan") + 1.6 + k * 0.2, A_.pop(800 + 60 * k, 1200, 0.05), 0.2) for k in range(8)]
            + [(T("y cuando") + 0.05, A_.whoosh(0.3), 0.3),
               (T("y cuando") + 1.1, A_.boom(0.5), 0.5),
               (T("y cuando") + 4.3, A_.pop(1500, 400, 0.08), 0.45),
               (T("Así que,") + 0.05, A_.whoosh(0.3, False), 0.3),
               (T("Así que,") + 1.95, A_.boom(0.25), 0.4),
               (T("Rompe") + 0.05, A_.whoosh(0.2), 0.3),
               (T("Rompe") + 0.5, A_.pop(1200, 300, 0.1), 0.45),
               (T("Rompe") + 1.6, A_.pop(1000, 250, 0.1), 0.45),
               (T("¿El animal?"), A_.whoosh(0.4, False), 0.3),
               (T("La galera") - 0.05, A_.boom(0.4), 0.45),
               (T("Mide") + 0.05, A_.whoosh(0.4), 0.3),
               (T("¿Te") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Así que,", 1) + 0.05, A_.whoosh(0.25, False), 0.3),
               (T("piensa:") + 0.02, A_.boom(0.15), 0.3)])
