"""Reel T5-03 · «Napoleón conquistó media Europa… y tuvo que huir de un ejército que nadie esperaba» (conejos, 1807).
Formato publicado + estilo nuevo: Jager 2D (con bicornio) y todo lo demás 3D (Blender): prado de caza con tiendas a rayas,
jaulas, látigo de cochero, carruaje imperial y una horda de conejos. Hasta «Conejos.» el «ejército» es una nube de polvo
que avanza; en el desvelo el polvo se abre y aparecen."""
import math
import os
import random

import cairo

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, en_cabeza, en_mano, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "marcha_romana"
CLAVES = ["Napoleón", "Europa", "huir", "ejército", "1807", "Rusia", "cacería", "cientos", "animales", "cargaron", "contra",
          "latigazos", "avanzando", "carruaje", "Conejos", "granja", "comida", "emperador"]
ES = os.path.join(F3D, "t4_escenarios")
PRADO, HOTEL = f"{ES}/prado_a", f"{ES}/hotel_a"
J = lambda **k: JR(**{**dict(x=800, ground=1930, scale=1.9), **k})
FIJO = lambda f: (lambda ctx, u: f(ctx, 1.0))

_R = random.Random(1807)
HORDA = [(_R.uniform(-150, 1000), _R.random(), _R.random() * 6.28, _R.choice("ab")) for _ in range(46)]


def bicornio(ctx, jp, vuela=0.0):
    """El bicornio de Napoleón sobre la cabeza de Jager; vuela>0 sale despedido al correr."""
    en_cabeza(ctx, jp, "bicornio_a", 0.55, dy=-14 - 420 * vuela, rot=-0.1 - 2.5 * vuela)


def polvo(ctx, lt, x0, x1, y, a=0.85, crece=1.0):
    """Nube de polvo que levanta el «ejército» (bolas pardas que se revuelven)."""
    ctx.save()
    for k in range(40):
        u = k / 39.0
        x = lerp(x0, x1, u) + 30 * math.sin(lt * 3 + k * 1.7)
        yy = y - 120 * abs(math.sin(k * 2.3)) * crece - 25 * math.sin(lt * 4 + k)
        r = (90 + 70 * abs(math.sin(k * 1.3))) * crece
        al = a * (0.55 + 0.45 * abs(math.sin(k * 0.7)))
        g = cairo.RadialGradient(x, yy, 0, x, yy, r)
        g.add_color_stop_rgba(0, 0.62, 0.52, 0.38, al); g.add_color_stop_rgba(0.6, 0.55, 0.45, 0.32, al * 0.8); g.add_color_stop_rgba(1, 0.5, 0.42, 0.3, 0)
        ctx.set_source(g); ctx.arc(x, yy, r, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def horda(ctx, lt, avance=0.0, n=46, hacia=820, dispersa=0.0):
    """Decenas de conejos saltando hacia `hacia` (los de delante más grandes)."""
    for k, (bx, d, ph, pose_) in enumerate(sorted(HORDA[:n], key=lambda h: h[1])):
        x = lerp(bx, hacia + (bx - 420) * 0.35, avance * (0.6 + 0.4 * d)) + dispersa * (bx - 420) * 0.8
        y = 1180 + d * 700
        s = 0.55 + d * 1.05
        salto = abs(math.sin(lt * 7 + ph)) * 40 * s
        sprite(ctx, "conejo_b" if (int(lt * 7 + ph) % 2) else "conejo_a", x, y - salto, s, flip=x > hacia)


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · gancho: Jager-Napoleón, chulo, en el prado; al fondo se levanta una polvareda
        S(0.0, "En", PRADO,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 5.8)), lerp(1250, 1150, ease(lt / 5.8)), lerp(1.25, 1.12, ease(lt / 5.8))),
          jager=lambda self, lt: (pose("chulo" if lt < 2.6 else "sorpresa", J(), expr="picaro" if lt < 2.6 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: polvo(ctx, lt, -100, 600, 1260, 0.8 * ease(win(lt, 2.6, 4.0)), 0.6),
          front=lambda self, ctx, lt, jp: bicornio(ctx, jp)),
        # 1 · «En 1807, tras firmar la paz con Rusia,» — firma el tratado
        S("En", "su jefe", PRADO,
          barrido=1,
          cam=lambda self, lt: (lerp(620, 600, ease(lt / 3.2)), 1300, lerp(1.3, 1.2, ease(lt / 3.2))),
          jager=lambda self, lt: (pose("explicar_uno", J(), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "contrato_a", 360, 1560, 1.0 * back(win(lt, 0.0, 0.5)) + 0.02, rot=-0.1),
          front=lambda self, ctx, lt, jp: bicornio(ctx, jp)),
        # 2 · «su jefe de Estado Mayor le organizó una cacería para celebrarlo.» — llegan las jaulas
        S("su jefe", "Soltaron", PRADO,
          barrido=-1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 3.8)), 1200, lerp(1.12, 1.2, ease(lt / 3.8))),
          jager=lambda self, lt: (pose("celebrar" if lt > 1.8 else "presentar", J(), expr="feliz", look_x=-1).copy(hip_lift=hop(lt, 2.0, 45)), ()),
          mid=lambda self, ctx, lt, jp: [sprite(ctx, "jaula_a", x, 1560 + 40 * (k % 2), max(0.02, 1.0 * back(win(lt, 0.3 + k * 0.35, 0.8 + k * 0.35))))
                                         for k, x in enumerate((180, 400, 600))],
          front=lambda self, ctx, lt, jp: bicornio(ctx, jp)),
        # 3 · «Soltaron cientos de animales en el campo.» — las jaulas se abren y todo se llena de polvo
        S("Soltaron", "Pero", PRADO,
          cam=lambda self, lt: (540, 1200, lerp(1.2, 1.1, ease(lt / 2.4))),
          jager=lambda self, lt: (pose("presentar", J(), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: ([sprite(ctx, "jaula_a", x, 1560 + 40 * (k % 2), 1.0, rot=0.05 * math.sin(lt * 20) * (lt < 0.8))
                                          for k, x in enumerate((180, 400, 600))],
                                         polvo(ctx, lt, 60, 700, 1560, 0.9 * ease(win(lt, 0.6, 1.6)), 0.8)),
          front=lambda self, ctx, lt, jp: bicornio(ctx, jp)),
        # 4 · «Pero en vez de escapar, cargaron todos a la vez contra él.» — la polvareda se le echa encima
        S("Pero", "Los cocheros", PRADO,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 600, ease(lt / 3.4)), lerp(1200, 1350, ease(lt / 3.4)), lerp(1.1, 1.3, ease(lt / 3.4))),
          jager=lambda self, lt: (pose("sorpresa" if lt < 1.1 else "miedo", J(), expr="sorprendido" if lt < 1.1 else "asustado", look_x=-1)
                                  .copy(hip_lift=hop(lt, 1.15, 50)), ()),
          mid=lambda self, ctx, lt, jp: polvo(ctx, lt, lerp(-100, 100, lt / 3.4), lerp(500, 760, ease(win(lt, 1.1, 3.4))), lerp(1450, 1750, lt / 3.4), 0.92, lerp(0.8, 1.3, lt / 3.4)),
          front=lambda self, ctx, lt, jp: bicornio(ctx, jp)),
        # 5 · «Los cocheros los espantaban a latigazos… y seguían avanzando.» — látigo, y el polvo sigue
        S("Los cocheros", T("Napoleón", 1), PRADO,
          barrido=-1,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 4.0)), 1250, lerp(1.25, 1.15, ease(lt / 4.0))),
          jager=lambda self, lt: (pose("stop" if lt < 2.4 else "facepalm", J(), expr="asustado" if lt < 2.4 else "agobiado", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (polvo(ctx, lt, -100, 640, 1700, 0.92, 1.2),
                                         sprite(ctx, "latigo_a", 260, 1250, 2.4, rot=0.6 * math.sin(lt * 9) if lt < 2.4 else 0.0)),
          front=lambda self, ctx, lt, jp: bicornio(ctx, jp)),
        # 6 · «Napoleón corrió a su carruaje.» — corre, el bicornio sale volando
        S(T("Napoleón", 1), "¿El enemigo?", PRADO,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 600, ease(lt / 2.1)), 1200, 1.12),
          jager=lambda self, lt: (pose("miedo", J(x=lerp(320, 820, ease(lt / 1.6))), expr="asustado", look_x=1).copy(hip_lift=abs(math.sin(lt * 14)) * 30), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "carruaje_a", 920, 1640, 1.7), polvo(ctx, lt, -200, 300, 1720, 0.92, 1.1)),
          front=lambda self, ctx, lt, jp: bicornio(ctx, jp, ease(win(lt, 0.4, 1.4)))),
        # 7 · «¿El enemigo?» — la polvareda lo tapa todo menos a Jager
        S("¿El enemigo?", "Conejos.", PRADO,
          cam=lambda self, lt: (540, lerp(1200, 1250, lt), lerp(1.12, 1.25, lt / 0.9)),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (polvo(ctx, lt, -150, 800, 1650, 0.95, 1.5), polvo(ctx, lt + 1.3, -100, 760, 1450, 0.9, 1.4))),
        # 8 · REVELACIÓN «Conejos.» — el polvo se abre: decenas de conejos
        S("Conejos.", "Eran", PRADO,
          cam=lambda self, lt: (540, lerp(1250, 1180, ease_out(min(1, lt))), lerp(1.25, 1.1, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("flipando", J(), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.05, 60)), ()),
          mid=lambda self, ctx, lt, jp: (horda(ctx, lt, 0.2), polvo(ctx, lt, -150, 800, 1650, 0.95 * (1 - ease(win(lt, 0.0, 0.5))), 1.5 + lt),
                                         sprite(ctx, "conejo_c", 420, 1900, 1.9 * back(win(lt, 0.05, 0.4)) + 0.02)),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 9 · «Eran de granja: creían que les traían comida.» — lo rodean pidiendo comida
        S("Eran", "¿Cuántos", PRADO,
          barrido=-1,
          cam=lambda self, lt: (lerp(540, 580, ease(lt / 2.8)), lerp(1180, 1300, ease(lt / 2.8)), lerp(1.1, 1.25, ease(lt / 2.8))),
          jager=lambda self, lt: (pose("rascarse" if lt < 1.4 else "encogerse", J(), expr="confundido" if lt < 1.4 else "nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (horda(ctx, lt, 0.55 + 0.25 * ease(lt / 2.8)), sprite(ctx, "conejo_c", 470, 1900, 1.7))),
        # 10 · tarjeta «¿Cuántos conejos aguantarías tú?»
        S("¿Cuántos", "Porque", PRADO,
          cam=lambda self, lt: (540, 1200, lerp(1.12, 1.18, lt / 2.6)),
          jager=lambda self, lt: (pose("contar", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: horda(ctx, lt, 0.8, hacia=760)),
        # 11 · bucle «Porque sí, el gran emperador:» — recupera el bicornio y la pose chula; vuelve la polvareda del gancho
        S("Porque", tm.end + 1, PRADO,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 2.2)), lerp(1150, 1250, ease(lt / 2.2)), lerp(1.12, 1.25, ease(lt / 2.2))),
          jager=lambda self, lt: (pose("chulo", J(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (horda(ctx, lt, 0.2, dispersa=ease(lt / 1.2)), polvo(ctx, lt, -100, 600, 1260, 0.8 * ease(win(lt, 0.8, 2.2)), 0.6)),
          front=lambda self, ctx, lt, jp: bicornio(ctx, jp, 1 - ease(win(lt, 0.0, 0.6)))),
    ]


def golpes(tm):
    return [tm.at("cargaron"), tm.at("Conejos.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En"), portada_st("NAPOLEÓN HUYÓ", 300, 130)),
        (0.0, T("En"), portada_st("DE ESTO", 450, 150, YEL, 3, None)),
        (T("1807,"), T("su jefe"), st("1807", size=170)),
        (T("Rusia,"), T("su jefe"), st("PAZ CON RUSIA", size=100, col=WHITE, y=500, rot=3, bg=(0.15, 0.3, 0.6))),
        (T("cacería"), T("Soltaron"), st("¡CACERÍA!", size=140)),
        (T("cientos"), T("Pero"), st("CIENTOS", size=150, col=WHITE, rot=3, bg=RED)),
        (T("cargaron"), T("Los cocheros"), st("¡AL ATAQUE!", size=140, col=WHITE, rot=-4, bg=RED)),
        (T("latigazos…"), T("y seguían"), st("¡ZAS!", size=150)),
        (T("avanzando."), T("Napoleón", 1), st("NI CASO", size=140, col=WHITE, rot=3, bg=RED)),
        (T("carruaje."), T("¿El enemigo?"), st("¡RETIRADA!", size=140)),
        (T("Conejos."), T("Eran"), st("¡CONEJOS!", size=160, col=WHITE, rot=-4, bg=RED)),
        (T("granja:"), T("¿Cuántos"), st("QUERÍAN COMIDA", size=110)),
        (T("¿Cuántos"), T("Porque"), lambda ctx, u: comment_card(ctx, ["¿CUÁNTOS CONEJOS", "AGUANTARÍAS TÚ?"], u)),
        (T("emperador:"), end, st("HUYÓ DE CONEJOS", size=110, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.5, False), 0.25),
             (T("ejército") - 0.2, A_.boom(0.5), 0.25),
             (T("En") + 0.05, A_.whoosh(0.3), 0.3),
             (T("su jefe") + 0.05, A_.whoosh(0.3, False), 0.3)]
            + [(T("su jefe") + 0.3 + k * 0.35, A_.pop(260, 600, 0.12), 0.35) for k in range(3)]
            + [(T("Soltaron") + 0.6, A_.boom(0.3), 0.3),
               (T("cargaron") - 0.05, A_.boom(0.45), 0.4),
               (T("Los cocheros") + 0.05, A_.whoosh(0.3), 0.3)]
            + [(T("latigazos…") + k * 0.35, A_.whoosh(0.12), 0.35) for k in range(3)]
            + [(T("carruaje.") - 0.6, A_.whoosh(0.4), 0.35),
               (T("¿El enemigo?"), A_.boom(0.25), 0.3),
               (T("Conejos.") - 0.05, A_.boom(0.4), 0.4)]
            + [(T("Conejos.") + 0.2 + k * 0.18, A_.pop(500, 900, 0.08), 0.25) for k in range(6)]
            + [(T("¿Cuántos") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Porque") + 0.05, A_.whoosh(0.25, False), 0.3)])
