"""Reel T4-05 · «Hay un animal que se ríe si le haces cosquillas… y tú nunca lo has oído» (risa ultrasónica de las ratas).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): laboratorio, mesa de acero, osciloscopio,
jaula, micrófono de ultrasonidos, guante azul y rata blanca (de pie, saltando, boca arriba, encogida de miedo).
Sin stock ni tarjeta «?»: hasta «La rata.» el animal está a contraluz (silueta) y en el remate se enciende la luz."""
import math
import os

import cairo

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, en_cabeza, en_mano, escena_factory, flash, hop, portada_st, sprite, sprite_mov, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "ragtime_inventos"
CLAVES = ["animal", "ríe", "cosquillas", "nunca", "oído", "ultrasonido", "micrófono", "especial", "científicos", "barriga",
          "huir", "mano", "más", "saltitos", "alegría", "asustado", "rata", "comenta"]
LAB = os.path.join(F3D, "t4_escenarios", "lab_a")
MESA = 1100                       # tablero de la mesa en pantalla
JM = lambda **k: JR(**{**dict(x=700, ground=1930, scale=2.2), **k})


def rata(ctx, nombre, x, s=1.0, flip=False, sil=1.0, dy=0.0, **k):
    sprite(ctx, f"rata_{nombre}", x, MESA + dy, s, flip, sil, **k)


def risa(ctx, lt, x, y, oye=False):
    """Ondas de la risa: invisibles al oído (grises, punteadas) o captadas por el micro (verdes, sólidas)."""
    for k in range(3):
        f = (lt * 1.6 + k / 3) % 1
        ctx.save(); ctx.set_line_width(7 * (1 - f) + 2)
        if oye:
            ctx.set_source_rgba(0.25, 1.0, 0.45, 0.9 * (1 - f))
        else:
            ctx.set_dash([10, 14]); ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - f))
        ctx.arc(x, y, 40 + f * 200, -2.4, -0.7); ctx.stroke(); ctx.restore()


def osciloscopio(ctx, lt, activo):
    """Traza viva sobre la pantalla del osciloscopio 3D (cuando el micro capta la risa)."""
    x0, x1, y = 820, 1080, 1010
    ctx.save(); ctx.rectangle(x0, y - 70, x1 - x0, 140); ctx.clip()
    ctx.move_to(x0, y)
    for i in range(80):
        x = x0 + (x1 - x0) * i / 79
        a = (55 if activo else 6) * math.sin(i * 0.9 + lt * 18) * (0.6 + 0.4 * math.sin(i * 0.23 + lt * 5))
        ctx.line_to(x, y + a)
    ctx.set_source_rgba(0.5, 1, 0.6, 0.95); ctx.set_line_width(5); ctx.stroke(); ctx.restore()


def penumbra(ctx, a):
    if a > 0:
        g = cairo.RadialGradient(540, 1100, 200, 540, 1100, 1100)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a)
        ctx.set_source(g); ctx.paint()


def dedo(ctx, x, y, rot=0.0, s=1.0):
    sprite(ctx, "dedo_a", x, y, s, rot=rot)


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · «Hay un animal que se ríe si le haces cosquillas…» — Jager le hace cosquillas con el guante; la silueta se retuerce
        S(0.0, "y tú", LAB,
          cam=lambda self, lt: (lerp(470, 420, ease(lt / 3)), lerp(1080, 1120, ease(lt / 3)), lerp(1.25, 1.4, ease(lt / 3))),
          jager=lambda self, lt: (pose("senalar_izq", JM(), expr="riendo", look_x=-1).copy(arm_r_up=60 + 12 * math.sin(lt * 22)), ()),
          mid=lambda self, ctx, lt, jp: rata(ctx, "panza" if int(lt * 6) % 2 else "pie", 400, 1.1, aplasta=0.08 * math.sin(lt * 22)),
          front=lambda self, ctx, lt, jp: dedo(ctx, 520 + 25 * math.sin(lt * 22), MESA - 10, -1.0)),
        # 1 · «y tú nunca lo has oído.» — Jager pone la oreja: ondas de risa que no oye nadie
        S("y tú", "Se ríe", LAB,
          barrido=1,
          cam=lambda self, lt: (lerp(560, 520, ease(lt / 2.2)), 1100, 1.3),
          jager=lambda self, lt: (pose("llamar", JM(x=690), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (rata(ctx, "salta" if int(lt * 5) % 2 else "pie", 420, 1.1, dy=-25 * abs(math.sin(lt * 15))),
                                         risa(ctx, lt, 440, MESA - 120))),
        # 2 · «Se ríe en ultrasonido: solo se oye con un micrófono especial.» — entra el micro y el osciloscopio se dispara
        S("Se ríe", "Los científicos", LAB,
          cam=lambda self, lt: (lerp(520, 640, ease(lt / 4.2)), lerp(1080, 1040, ease(lt / 4.2)), 1.22),
          jager=lambda self, lt: (pose("senalar" if lt > 2.2 else "presentar", JL(x=330, ground=1930, scale=2.2), expr="flipando" if lt > 2.2 else "feliz", look_x=1), ()),
          mid=lambda self, ctx, lt, jp: (osciloscopio(ctx, lt, lt > 2.0),
                                         rata(ctx, "salta" if int(lt * 5) % 2 else "pie", 470, 1.0, dy=-20 * abs(math.sin(lt * 15))),
                                         sprite(ctx, "microfono_a", lerp(1100, 690, back(win(lt, 1.6, 2.1))), MESA, 0.9),
                                         risa(ctx, lt, 500, MESA - 110, lt > 2.0))),
        # 3 · «Los científicos le hacían cosquillas en la barriga,» — boca arriba, el guante le rasca la barriga
        S("Los científicos", "y en vez", LAB,
          barrido=-1,
          cam=lambda self, lt: (lerp(450, 470, ease(lt / 2.7)), lerp(1120, 1080, ease(lt / 2.7)), lerp(1.5, 1.35, ease(lt / 2.7))),
          jager=lambda self, lt: (pose("senalar_izq", JM(x=690), expr="riendo", look_x=-1).copy(arm_r_up=55 + 14 * math.sin(lt * 24)), ()),
          mid=lambda self, ctx, lt, jp: rata(ctx, "panza", 430, 1.15, aplasta=0.1 * math.sin(lt * 24)),
          front=lambda self, ctx, lt, jp: dedo(ctx, 470 + 30 * math.sin(lt * 24), MESA - 70, -1.3)),
        # 4 · «y en vez de huir, perseguía la mano para pedir más.» — la silueta corre detrás del guante
        S("y en vez", "Hasta pegaba", LAB,
          cam=lambda self, lt: (lerp(380, 700, ease(lt / 3.1)), 1090, 1.25),
          jager=lambda self, lt: (pose("senalar_izq", JR(x=lerp(640, 960, ease(lt / 3.1)), ground=1930, scale=2.2), expr="riendo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite_mov(ctx, "rata_salta" if int(lt * 8) % 2 else "rata_pie", lerp(250, 700, ease(lt / 3.1)), MESA, 1.0, 500, True, 1.0),
          front=lambda self, ctx, lt, jp: dedo(ctx, lerp(420, 900, ease(lt / 3.1)) + 30 * math.sin(lt * 9), MESA - 40, -1.2)),
        # 5 · «Hasta pegaba saltitos de alegría.» — saltos de alegría; Jager salta con ella
        S("Hasta pegaba", "Pero si", LAB,
          barrido=1,
          cam=lambda self, lt: (540, lerp(1100, 1060, ease(lt / 2.1)), lerp(1.35, 1.25, ease(lt / 2.1))),
          jager=lambda self, lt: (pose("celebrar", JM(x=700), expr="feliz", look_x=-1).copy(hip_lift=abs(math.sin(lt * 7)) * 50), ()),
          mid=lambda self, ctx, lt, jp: rata(ctx, "salta" if math.sin(lt * 7) > 0 else "pie", 470, 1.1, dy=-130 * abs(math.sin(lt * 7)))),
        # 6 · «Pero si estaba asustado, no había cosquillas que valieran.» — penumbra, encogida y temblando; el guante se retira
        S("Pero si", "¿El animal?", LAB,
          cam=lambda self, lt: (lerp(460, 430, ease(lt / 3.5)), 1100, lerp(1.3, 1.45, ease(lt / 3.5))),
          jager=lambda self, lt: (pose("stop" if lt > 1.6 else "encogerse", JM(x=680), expr="triste", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: rata(ctx, "miedo", 420 + 3 * math.sin(lt * 60), 1.1),
          front=lambda self, ctx, lt, jp: dedo(ctx, lerp(500, 760, ease(win(lt, 1.4, 2.2))), MESA - 30, -1.1),
          fg=lambda self, ctx, lt: penumbra(ctx, 0.6 * ease(min(1, lt / 0.6)))),
        # 7 · REVELACIÓN «¿El animal? La rata.» — se enciende la luz y la rata aparece iluminada
        S("¿El animal?", "¿Le harías", LAB,
          cam=lambda self, lt: (lerp(430, 470, ease_out(min(1, lt / 1.5))), 1080, lerp(1.55, 1.3, ease_out(min(1, lt / 1.5)))),
          jager=lambda self, lt: (pose("flipando" if lt > 1.2 else "pensando", JM(x=690), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 1.2, 50)), ()),
          mid=lambda self, ctx, lt, jp: rata(ctx, "salta" if lt > 1.25 and int(lt * 5) % 2 else "pie", 420, 1.15, sil=1 - ease(win(lt, 1.2, 1.5)),
                                             dy=-40 * abs(math.sin(lt * 10)) * (lt > 1.25)),
          fg=lambda self, ctx, lt: (penumbra(ctx, 0.6 * (1 - ease(win(lt, 1.15, 1.35)))), flash(ctx, lt, 1.22))),
        # 8 · «¿Le harías cosquillas a una rata? Comenta.» — la rata se le sube a la cabeza
        S("¿Le harías", "Así que", LAB,
          cam=lambda self, lt: (lerp(640, 680, ease(lt / 2.9)), 1040, 1.18),
          jager=lambda self, lt: (pose("riendo" if False else "celebrar", JR(x=760, ground=1930, scale=2.3), expr="riendo", look_x=0), ()),
          front=lambda self, ctx, lt, jp: en_cabeza(ctx, jp, "rata_pie" if int(lt * 3) % 2 else "rata_salta", 1.0, dy=lerp(-500, 0, ease_out(min(1, lt / 0.5))))),
        # 9 · bucle «Así que ya lo sabes:» — vuelve el guante a la silueta, como al principio
        S("Así que", tm.end + 1, LAB,
          barrido=-1,
          cam=lambda self, lt: (lerp(500, 470, ease(lt / 1.6)), 1080, 1.25),
          jager=lambda self, lt: (pose("senalar_izq", JM(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: rata(ctx, "pie", 400, 1.1),
          front=lambda self, ctx, lt, jp: dedo(ctx, 560, MESA - 10, -1.0)),
    ]


def golpes(tm):
    return [tm.at("micrófono"), tm.at("rata.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("y tú"), portada_st("SE RÍE CON", 300, 130)),
        (0.0, T("y tú"), portada_st("COSQUILLAS", 450, 150, YEL, 3, None)),
        (T("y tú"), T("Se ríe"), st("NUNCA LO OÍSTE", size=110)),
        (T("ultrasonido:"), T("Los científicos"), st("ULTRASONIDO", size=130, col=WHITE, rot=3, bg=(0.1, 0.55, 0.35))),
        (T("barriga,"), T("y en vez"), st("¡EN LA BARRIGA!", size=110)),
        (T("pedir"), T("Hasta pegaba"), st("¡MÁS!", size=190, col=WHITE, rot=-4, bg=RED)),
        (T("Hasta pegaba"), T("Pero si"), st("SALTITOS", size=150)),
        (T("asustado,"), T("¿El animal?"), st("CON MIEDO, NO", size=120, col=WHITE, rot=3, bg=(0.2, 0.2, 0.25))),
        (T("rata."), T("¿Le harías"), st("¡LA RATA!", size=160, col=WHITE, rot=-4, bg=RED)),
        (T("¿Le harías"), T("Así que"), lambda ctx, u: comment_card(ctx, ["¿LE HARÍAS", "COSQUILLAS?"], u)),
        (T("Así que"), end, st("SE RÍE", size=170, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.3 + k * 0.5, A_.pop(900 + k * 80, 1600, 0.05), 0.2) for k in range(5)]                 # cosquillas
            + [(T("y tú") + 0.3, A_.whoosh(0.25, False), 0.2),
               (T("Se ríe") + 1.6, A_.whoosh(0.3), 0.35), (T("Se ríe") + 2.1, A_.tick(), 0.4),
               (T("micrófono") + 0.1, A_.riser(0.8), 0.2)]
            + [(T("Los científicos") + 0.2 + k * 0.45, A_.pop(1100, 1700, 0.05), 0.2) for k in range(5)]
            + [(T("Hasta pegaba") + k * 0.45, A_.pop(500, 900, 0.08), 0.35) for k in range(4)]
            + [(T("Pero si") + 0.1, A_.boom(0.4), 0.2),
               (T("rata.") - 0.05, A_.boom(0.3), 0.35),
               (T("¿Le harías") + 0.4, A_.pop(500, 1200, 0.08), 0.4),
               (T("Así que") + 0.1, A_.whoosh(0.25, False), 0.3)])
