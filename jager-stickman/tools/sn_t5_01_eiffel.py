"""Reel T5-01 · «Un hombre vendió algo enorme que no era suyo… y lo vendió dos veces» (Victor Lustig, 1925).
Formato publicado + estilo nuevo: Jager 2D (de falso funcionario, con chistera) y todo lo demás 3D (Blender): salón de
hotel de lujo de París, Campo de Marte al atardecer, la torre de celosía, chatarreros, contrato, fajos y vigas.
Sin stock ni tarjeta «?»: «algo enorme» es una silueta a contraluz hasta «La Torre Eiffel.», cuando se enciende."""
import math
import os

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from jager.rig import world_joints
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, en_cabeza, en_mano, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "ragtime_inventos"
CLAVES = ["enorme", "dos", "veces", "1925", "funcionario", "chatarreros", "hotel", "parís", "estado", "desmonta",
          "piezas", "pagó", "vergüenza", "denunció", "volvió", "vender", "lustig", "torre", "eiffel", "picado"]
ES = os.path.join(F3D, "t4_escenarios")
HOTEL, CAMPO = f"{ES}/hotel_a", f"{ES}/campo_a"
J = lambda **k: JR(**{**dict(x=800, ground=1930, scale=1.9), **k})
TORRE = (540, 1120)                  # pie de la torre al fondo del paseo


def chistera(ctx, jp, lt=0.0, quita=0.0):
    """Sombrero de copa del disfraz; quita>0 lo levanta en reverencia."""
    en_cabeza(ctx, jp, "chistera_a", 0.95, dy=10 - 60 * quita, rot=-0.3 * quita)


def torre(ctx, lt, tapada=1.0, s=1.3, dy=0.0):
    """La torre tapada con la lona (tapada=1) o destapada: la lona sale volando hacia arriba."""
    if tapada < 1:
        sprite(ctx, "torre_a", TORRE[0], TORRE[1] + dy, s)
    if tapada > 0:
        u = 1 - tapada
        sprite(ctx, "lona_a", TORRE[0] + 260 * u, TORRE[1] + dy - 1400 * u * u, s * (1 + 0.15 * u), rot=0.5 * u, alpha=1 - u * 0.3)


def chatarreros(ctx, lt, t_in=0.0, pagando=False):
    for k, x in enumerate((170, 420, 670)):
        u = back(win(lt, t_in + k * 0.18, t_in + k * 0.18 + 0.4))
        if u <= 0:
            continue
        b = 4 * math.sin(lt * 3 + k)
        nombre = "chatarrero_b" if (pagando and k == 1) else "chatarrero_a"
        sprite(ctx, nombre, x - 40, 1700 + (1 - u) * 300 + b, 1.6, flip=k == 2)


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · «Un hombre vendió algo enorme que no era suyo… y lo vendió dos veces.» — algo gigante a contraluz
        S(0.0, "En 1925", CAMPO,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 5)), lerp(1150, 1050, ease(lt / 5)), lerp(1.2, 1.08, ease(lt / 5))),
          jager=lambda self, lt: (pose("presentar" if lt < 3.2 else "contar", J(x=820), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: torre(ctx, lt, 1.0),
          front=lambda self, ctx, lt, jp: chistera(ctx, jp, lt)),
        # 1 · «En 1925 se hizo pasar por funcionario del Gobierno francés.» — se pone la chistera y enseña el contrato
        S("En 1925", "Reunió", HOTEL,
          barrido=1,
          cam=lambda self, lt: (lerp(580, 620, ease(lt / 4.7)), lerp(1300, 1280, ease(lt / 4.7)), lerp(1.25, 1.18, ease(lt / 4.7))),
          jager=lambda self, lt: (pose("chulo" if lt < 1.5 else "presentar", J(x=700), expr="picaro", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: (en_cabeza(ctx, jp, "chistera_a", 0.95, dy=10 - 300 * (1 - ease(win(lt, 0.2, 0.7)))),
                                           en_mano(ctx, jp, "contrato_a", 0.9) if lt > 1.5 else None)),
        # 2 · «Reunió en secreto a unos chatarreros en un hotel de lujo de París:» — aparecen tras la mesa
        S("Reunió", "«El Estado", HOTEL,
          cam=lambda self, lt: (lerp(480, 520, ease(lt / 3.7)), lerp(1300, 1350, ease(lt / 3.7)), 1.2),
          jager=lambda self, lt: (pose("shh", J(x=820), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: chatarreros(ctx, lt, 0.5),
          front=lambda self, ctx, lt, jp: chistera(ctx, jp, lt)),
        # 3 · «El Estado ya no puede mantenerlo. Se desmonta y se vende por piezas». — caen vigas sobre la mesa
        S("«El Estado", "Uno pagó.", HOTEL,
          barrido=-1,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 4.6)), 1330, lerp(1.2, 1.28, ease(lt / 4.6))),
          jager=lambda self, lt: (pose("explicar" if lt < 2.1 else "senalar_abajo", J(x=830), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (chatarreros(ctx, lt, -5),
                                         [sprite(ctx, "viga_a", 300 + k * 120, lerp(400, 1560 - k * 26, ease_out(win(lt, 2.1 + k * 0.3, 2.45 + k * 0.3))),
                                                 0.75, k % 2 == 1, rot=0.2 * (k - 1)) for k in range(3) if lt > 2.1 + k * 0.3]),
          front=lambda self, ctx, lt, jp: chistera(ctx, jp, lt)),
        # 4 · «Uno pagó. Le dio tanta vergüenza que no lo denunció.» — el fajo vuela a la mano de Jager
        S("Uno pagó.", "Así que,", HOTEL,
          cam=lambda self, lt: (lerp(560, 600, ease(lt / 3.7)), lerp(1300, 1250, ease(lt / 3.7)), lerp(1.3, 1.4, ease(lt / 3.7))),
          jager=lambda self, lt: (pose("celebrar" if lt < 1.6 else "shh", J(x=820), expr="feliz" if lt < 1.6 else "picaro", look_x=-1)
                                  .copy(hip_lift=hop(lt, 0.45, 45)), ()),
          mid=lambda self, ctx, lt, jp: chatarreros(ctx, lt, -5, pagando=True),
          front=lambda self, ctx, lt, jp: (chistera(ctx, jp, lt),
                                           sprite(ctx, "fajo_a", lerp(430, world_joints(jp)["hand_r"][0], ease(win(lt, 0.1, 0.45))),
                                                  lerp(1380, world_joints(jp)["hand_r"][1], ease(win(lt, 0.1, 0.45))) - 160 * math.sin(math.pi * win(lt, 0.1, 0.45)), 1.1)
                                           if lt < 1.6 else None)),
        # 5 · «Así que, meses después, lo volvió a vender.» — segunda reunión: otro contrato, otro fajo
        S("Así que,", "Se llamaba", HOTEL,
          barrido=1,
          cam=lambda self, lt: (lerp(640, 560, ease(lt / 3.2)), 1300, 1.25),
          jager=lambda self, lt: (pose("presentar" if lt < 1.6 else "contar", J(x=800), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: chatarreros(ctx, lt, 0.2),
          front=lambda self, ctx, lt, jp: (chistera(ctx, jp, lt), en_mano(ctx, jp, "contrato_a" if lt < 1.6 else "fajo_a", 0.9 if lt < 1.6 else 1.1))),
        # 6 · «Se llamaba Victor Lustig.» — reverencia quitándose la chistera
        S("Se llamaba", "¿Y lo", HOTEL,
          cam=lambda self, lt: (lerp(740, 760, ease(lt / 2)), lerp(1250, 1200, ease(lt / 2)), lerp(1.55, 1.65, ease(lt / 2))),
          jager=lambda self, lt: (pose("reverencia", J(x=800), expr="picaro", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: chistera(ctx, jp, lt, ease(win(lt, 0.4, 0.9)))),
        # 7 · «¿Y lo que vendió?» — el Campo de Marte, la sombra gigante arriba
        S("¿Y lo", "La Torre", CAMPO,
          barrido=-1,
          cam=lambda self, lt: (540, lerp(1250, 1100, ease(lt / 1.2)), lerp(1.3, 1.15, ease(lt / 1.2))),
          jager=lambda self, lt: (pose("mirar_lejos", JL(x=380, ground=1860, scale=1.8), expr="pensativo", look_x=1), ()),
          mid=lambda self, ctx, lt, jp: torre(ctx, lt, 1.0)),
        # 8 · REVELACIÓN «La Torre Eiffel.» — se enciende la torre entera
        S("La Torre", "¿Tú", CAMPO,
          cam=lambda self, lt: (540, lerp(1050, 960, ease_out(min(1, lt / 1.4))), lerp(1.25, 1.0, ease_out(min(1, lt / 1.4)))),
          jager=lambda self, lt: (pose("flipando", JL(x=330, ground=1860, scale=1.8), expr="flipando", look_x=1).copy(hip_lift=hop(lt, 0.05, 55)), ()),
          mid=lambda self, ctx, lt, jp: torre(ctx, lt, 1 - ease(win(lt, 0.0, 0.6))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 9 · «¿Tú habrías picado? Comenta.»
        S("¿Tú", "Porque", CAMPO,
          cam=lambda self, lt: (lerp(560, 600, ease(lt / 2)), 1150, 1.15),
          jager=lambda self, lt: (pose("pensando", J(x=800), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: torre(ctx, lt, 0.0),
          front=lambda self, ctx, lt, jp: en_mano(ctx, jp, "contrato_a", 0.9)),
        # 10 · bucle «Porque sí, aunque parezca imposible:» — vuelve el contraluz y la chistera, como al principio
        S("Porque", tm.end + 1, CAMPO,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 2.4)), lerp(1050, 1150, ease(lt / 2.4)), lerp(1.12, 1.2, ease(lt / 2.4))),
          jager=lambda self, lt: (pose("presentar", J(x=820), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: torre(ctx, lt, ease(win(lt, 0.0, 0.8))),
          front=lambda self, ctx, lt, jp: chistera(ctx, jp, lt)),
    ]


def golpes(tm):
    return [tm.at("pagó."), tm.at("La Torre")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En 1925"), portada_st("LO VENDIÓ", 300, 150)),
        (0.0, T("En 1925"), portada_st("DOS VECES", 450, 150, YEL, 3, None)),
        (T("1925"), T("Reunió"), st("1925", size=200)),
        (T("funcionario"), T("Reunió"), st("FUNCIONARIO (FALSO)", size=90, col=WHITE, rot=3, bg=(0.15, 0.35, 0.75), y=500)),
        (T("secreto"), T("«El Estado"), st("REUNIÓN SECRETA", size=110)),
        (T("piezas»."), T("Uno pagó."), st("SE VENDE POR PIEZAS", size=95, col=WHITE, rot=-3, bg=RED)),
        (T("pagó."), T("Le dio"), st("¡PAGÓ!", size=180)),
        (T("denunció."), T("Así que,"), st("NI LO DENUNCIÓ", size=110, col=WHITE, rot=3, bg=(0.15, 0.55, 0.3))),
        (T("vender."), T("Se llamaba"), st("¡OTRA VEZ!", size=150)),
        (T("Lustig."), T("¿Y lo"), st("VICTOR LUSTIG", size=120, col=WHITE, rot=-3, bg=RED)),
        (T("Eiffel."), T("¿Tú"), st("¡LA TORRE EIFFEL!", size=110, col=WHITE, rot=-4, bg=RED)),
        (T("¿Tú"), T("Porque"), lambda ctx, u: comment_card(ctx, ["¿TÚ HABRÍAS", "PICADO?"], u)),
        (T("Porque"), end, st("ASÍ VENDIÓ LA TORRE", size=95, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.3, A_.boom(0.4), 0.25),
             (T("dos") - 0.05, A_.pop(500, 900, 0.08), 0.35), (T("veces.") - 0.05, A_.pop(600, 1000, 0.08), 0.35),
             (T("En 1925") + 0.1, A_.whoosh(0.3), 0.3),
             (T("Reunió") + 0.5, A_.whoosh(0.25, False), 0.25)]
            + [(T("«El Estado") + 2.4 + k * 0.3, A_.boom(0.15), 0.35) for k in range(3)]
            + [(T("Uno pagó.") + 0.1, A_.whoosh(0.25), 0.3), (T("Uno pagó.") + 0.45, A_.pop(900, 1500, 0.06), 0.45),
               (T("Así que,") + 0.05, A_.whoosh(0.3), 0.3),
               (T("¿Y lo") + 0.05, A_.whoosh(0.3, False), 0.3),
               (T("La Torre") - 0.05, A_.boom(0.4), 0.4),
               (T("Porque") + 0.05, A_.whoosh(0.25, False), 0.3)])
