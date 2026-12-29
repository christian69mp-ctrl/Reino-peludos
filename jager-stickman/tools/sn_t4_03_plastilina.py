"""Reel T4-03 · «Esta masa de colores no se inventó para jugar» (la plastilina empezó como limpiador de papel pintado).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D: bodegón de botes, salón de los años 30 (limpio y con
hollín, misma cámara), estufa de carbón, radiador, aula con pupitres, niños, masa gris, bolas de colores y figuritas.
Interacción: Jager frota la pared con la masa y el papel pintado sale limpio justo por donde pasa su mano."""
import math
import os

import cairo

import shorts_nativos as SN
from jager import pose
from jager import audio as A_
from jager.fx import back, ease, ease_out, lerp, win
from jager.rig import world_joints
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (BOD, F3D, JL, JR, WHITE, en_mano, escena_factory, flash, hop, polvo_luz, portada_st, sprite, sprite_mov, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "swing_jugueteria"
CLAVES = ["masa", "colores", "jugar", "treinta", "carbón", "hollín", "negro", "papel", "pintado", "cincinnati", "limpio",
          "calefacción", "nadie", "maestra", "figuritas", "juguete", "niños", "tuya"]
ES = os.path.join(F3D, "t4_escenarios")
LIMPIO, SUCIO, AULA = f"{ES}/salon30_limpio", f"{ES}/salon30_sucio", f"{ES}/aula_a"
MESA, MESA2 = f"{BOD}/plastilina_a", f"{BOD}/plastilina_b"
COLORES = ["rojo", "azul", "amarillo", "verde"]
ESTUFA = (330, 1180)              # boca de la estufa en pantalla (salon30)


def capa(ctx, carpeta, alpha=1.0):
    """Pinta otra versión del mismo plano (mismo encuadre) encima — dentro de la transformación de cámara."""
    ctx.set_source_surface(SN._img_capa(f"{carpeta}/fondo.png", True)[0], 0, 0); ctx.paint_with_alpha(alpha)


def humo(ctx, lt, x, y, n=8):
    for k in range(n):
        f = (lt * 0.5 + k / n) % 1
        r = 30 + f * 120; xx = x + math.sin(k * 1.7 + lt) * 40 * f; yy = y - f * 700
        ctx.arc(xx, yy, r, 0, 7); ctx.set_source_rgba(0.08, 0.07, 0.06, 0.35 * (1 - f)); ctx.fill()


def frota_pose(lt):
    """Jager frotando la pared con la masa: el brazo barre arriba y abajo mientras avanza."""
    w = math.sin(lt * 7)
    return pose("senalar_arriba", JL(x=lerp(250, 600, min(1, lt / 3.4)), ground=1820, scale=2.0), expr="picaro", look_x=1).copy(
        arm_r_up=125 + 35 * w, arm_r_lo=15 * w, hand_r="puno", torso=4 * w)


def frota_mascara(ctx, lt, t0=0.15):
    """Recorte = estela de la mano de Jager (círculos) desde t0 hasta lt."""
    t = t0
    while t <= lt:
        hx, hy = world_joints(frota_pose(t))["hand_r"]
        ctx.new_sub_path(); ctx.arc(hx, hy, 95, 0, 2 * math.pi)
        t += 0.02


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · «Esta masa de colores no se inventó para jugar.» — Jager aplasta una bola y dice «¡no!»
        S(0.0, "En los", MESA,
          cam=lambda self, lt: (lerp(560, 500, ease(lt / 3)), lerp(1000, 1060, ease(lt / 3)), 1.08 + 0.08 * ease(lt / 3)),
          jager=lambda self, lt: (pose("stop" if lt > 1.3 else "senalar_abajo", JR(x=860, ground=1880, scale=2.1), expr="enfadado" if lt > 1.3 else "picaro", look_x=-1)
                                  .copy(hip_lift=hop(lt, 1.3, 35)), ()),
          front=lambda self, ctx, lt, jp: sprite(ctx, "bola_rojo", 640, 1700, 1.3, aplasta=0.8 * math.sin(math.pi * win(lt, 0.5, 0.75)) + 0.4 * (lt > 0.75))),
        # 1 · «En los años treinta, las casas se calentaban con carbón,» — Jager echa paladas a la estufa
        S("En los", "y el hollín", LIMPIO,
          barrido=1,
          cam=lambda self, lt: (lerp(380, 520, ease(lt / 3.3)), 1050, 1.15),
          jager=lambda self, lt: (pose("senalar_izq", JR(x=640, ground=1800, scale=2.0), expr="neutral", look_x=-1)
                                  .copy(arm_r_up=-60 - 50 * math.sin(lt * 5), torso=-8 * math.sin(lt * 5)), ()),
          front=lambda self, ctx, lt, jp: (en_mano(ctx, jp, "pala_a", 0.6, flip=True, rot=0.6 + 0.3 * math.sin(lt * 5)),
                                           [sprite(ctx, "carbon_a", lerp(560, ESTUFA[0], (lt * 1.6 + k / 3) % 1),
                                                   lerp(1300, ESTUFA[1], (lt * 1.6 + k / 3) % 1) - 260 * math.sin(math.pi * ((lt * 1.6 + k / 3) % 1)), 0.5,
                                                   rot=lt * 6 + k) for k in range(3)]),
          fg=lambda self, ctx, lt: polvo_luz(ctx, lt, 18, (1, 0.7, 0.4))),
        # 2 · «y el hollín ponía negro el papel pintado.» — el hollín sube por la pared; Jager tose
        S("y el hollín", "Una empresa", LIMPIO,
          cam=lambda self, lt: (540, lerp(1000, 880, ease(lt / 2.5)), lerp(1.1, 1.25, ease(lt / 2.5))),
          jager=lambda self, lt: (pose("encogerse", JR(x=850, ground=1820, scale=2.0), expr="asco", look_x=-1).copy(torso=10 * abs(math.sin(lt * 6))), ()),
          mid=lambda self, ctx, lt, jp: _ensucia(ctx, ease(win(lt, 0.0, 2.2))),
          front=lambda self, ctx, lt, jp: humo(ctx, lt, ESTUFA[0], ESTUFA[1] - 400)),
        # 3 · «Una empresa de Cincinnati vendía una masa para frotarlo y dejarlo limpio.» — ¡Jager lo limpia con la masa!
        S("Una empresa", "Pero llegó", SUCIO,
          barrido=-1,
          cam=lambda self, lt: (lerp(430, 640, ease(lt / 4.5)), 960, 1.12),
          mid=lambda self, ctx, lt, jp: (ctx.save(), frota_mascara(ctx, lt), ctx.clip(), capa(ctx, LIMPIO), ctx.restore()),
          jager=lambda self, lt: (frota_pose(lt), ()),
          front=lambda self, ctx, lt, jp: en_mano(ctx, jp, "masa_a", 0.9)),
        # 4 · «Pero llegó la calefacción moderna, el hollín desapareció…» — entra el radiador; adiós estufa
        S("Pero llegó", "y ya no", LIMPIO,
          cam=lambda self, lt: (lerp(600, 540, ease(lt / 3.5)), 1040, 1.12 + 0.04 * lt),
          jager=lambda self, lt: (pose("presentar" if lt < 2 else "pulgar_arriba", JL(x=260, ground=1820, scale=2.0), expr="feliz", look_x=1), ()),
          front=lambda self, ctx, lt, jp: sprite(ctx, "radiador_a", lerp(1300, 760, back(win(lt, 0.2, 0.8))), 1700, 1.15)),
        # 5 · «y ya no la quería nadie.» — el bote de masa, solo; Jager pasa de largo silbando
        S("y ya no", "Hasta que", LIMPIO,
          cam=lambda self, lt: (lerp(560, 520, ease(lt / 1.6)), lerp(1150, 1250, ease(lt / 1.6)), lerp(1.2, 1.4, ease(lt / 1.6))),
          jager=lambda self, lt: (pose("brazos_cruzados", JL(x=lerp(700, 1150, lt / 1.6), ground=1880, scale=2.0), expr="aburrido", look_x=1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "bote_gris", 470, 1690, 1.3, aplasta=0.05 * math.sin(lt * 2))),
        # 6 · «Hasta que una maestra se la dio a sus alumnos para hacer figuritas.» — Jager de maestro, niños y figuritas
        S("Hasta que", "Le pusieron", AULA,
          barrido=1,
          cam=lambda self, lt: (lerp(420, 620, ease(lt / 3.7)), 1080, 1.1),
          jager=lambda self, lt: (pose("presentar" if lt < 1.8 else "pulgar_arriba", JL(x=230, ground=1760, scale=1.9), expr="feliz", look_x=1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "nina_brazos" if lt > 2.6 and int(lt * 4) % 2 else "nina_pie", 560, 1500, 0.55),
                                         sprite(ctx, "nino_brazos" if lt > 2.7 and int(lt * 4 + 1) % 2 else "nino_pie", 860, 1520, 0.6)),
          front=lambda self, ctx, lt, jp: (sprite(ctx, "masa_a", 540, 1380, 0.6),
                                           sprite(ctx, "figura_muneco", 700, 1390, 0.85 * back(win(lt, 2.5, 2.8))) if lt > 2.5 else None)),
        # 7 · «Le pusieron colores, nombre de juguete…» — las bolas grises se vuelven de colores, una a una
        S("Le pusieron", "y hoy", MESA2,
          cam=lambda self, lt: (540, lerp(1100, 1040, ease(lt / 2.6)), 1.15),
          jager=lambda self, lt: (pose("celebrar" if lt > 1.6 else "explicar", JR(x=880, ground=1880, scale=1.9), expr="feliz", look_x=-1).copy(hip_lift=hop(lt, 1.6, 40)), ()),
          front=lambda self, ctx, lt, jp: [sprite(ctx, f"bola_{c}" if lt > 0.3 + k * 0.3 else "bola_gris", 250 + k * 150, 1560 + (k % 2) * 40, 1.1,
                                                  aplasta=-0.6 * math.sin(math.pi * win(lt, 0.3 + k * 0.3, 0.45 + k * 0.3))) for k, c in enumerate(COLORES)],
          fg=lambda self, ctx, lt: [flash(ctx, lt, 0.3 + k * 0.3, 0.08, 0.25) for k in range(4)]),
        # 8 · «y hoy está en todas las casas con niños.» — desfile de figuritas; Jager juega en el suelo
        S("y hoy", "¿De qué", MESA,
          barrido=-1,
          cam=lambda self, lt: (lerp(460, 620, ease(lt / 2.9)), 1080, 1.12),
          jager=lambda self, lt: (pose("agachado", JR(x=880, ground=1880, scale=1.9), expr="riendo", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: (sprite(ctx, "figura_caracol", lerp(-100, 560, lt / 2.9), 1720, 1.2, aplasta=0.08 * math.sin(lt * 8)),
                                           sprite(ctx, "figura_muneco", lerp(-400, 300, lt / 2.9), 1740 - abs(math.sin(lt * 8)) * 30, 1.1))),
        # 9 · «¿De qué color era la tuya? Comenta.» — Jager hace malabares con las bolas de colores
        S("¿De qué", "Así que", MESA2,
          cam=lambda self, lt: (540, 1060, 1.1),
          jager=lambda self, lt: (pose("celebrar", JR(x=640, ground=1880, scale=2.0), expr="feliz", look_x=0), ()),
          front=lambda self, ctx, lt, jp: [sprite(ctx, f"bola_{c}", 640 + 210 * math.cos(lt * 5 + k * math.pi / 2), 1250 - 230 * abs(math.sin(lt * 5 + k * math.pi / 2)), 1.0)
                                           for k, c in enumerate(COLORES)]),
        # 10 · bucle «Así que, si la tienes en casa, que sepas que:» → vuelve al bodegón
        S("Así que", tm.end + 1, MESA,
          barrido=1,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 3)), 1000, 1.06),
          jager=lambda self, lt: (pose("pensando", JR(x=860, ground=1880, scale=2.1), expr="pensativo", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: sprite(ctx, "bola_rojo", 640, 1700, 1.3)),
    ]


def _ensucia(ctx, k):
    """El hollín cubre el papel pintado de arriba abajo (k 0→1)."""
    if k <= 0:
        return
    y = lerp(-200, 2200, k)
    g = cairo.LinearGradient(0, y - 500, 0, y)
    g.add_color_stop_rgba(0, 0, 0, 0, 1); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source_surface(SN._img_capa(f"{SUCIO}/fondo.png", True)[0], 0, 0)
    ctx.mask(g)


def golpes(tm):
    return [tm.at("frotarlo"), tm.at("figuritas.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En los"), portada_st("NO SE INVENTÓ", 300, 120)),
        (0.0, T("En los"), portada_st("PARA JUGAR", 450, 140, YEL, 3, None)),
        (T("En los"), T("y el hollín"), st("AÑOS 30", size=170)),
        (T("y el hollín"), T("Una empresa"), st("HOLLÍN", size=170, col=WHITE, rot=3, bg=(0.1, 0.1, 0.1))),
        (T("frotarlo"), T("Pero llegó"), st("¡LIMPIA PAREDES!", size=104)),
        (T("Pero llegó"), T("y ya no"), st("CALEFACCIÓN", size=130, col=WHITE, rot=3, bg=RED)),
        (T("y ya no"), T("Hasta que"), st("NADIE LA QUERÍA", size=104)),
        (T("Hasta que"), T("Le pusieron"), st("UNA MAESTRA", size=130, col=WHITE, rot=-3, bg=(0.15, 0.35, 0.75))),
        (T("Le pusieron"), T("y hoy"), st("¡PLASTILINA!", size=150)),
        (T("¿De qué"), T("Así que"), lambda ctx, u: comment_card(ctx, ["¿DE QUÉ COLOR", "ERA LA TUYA?"], u)),
        (T("Así que"), end, st("NO ERA PARA JUGAR", size=100, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.5, A_.pop(260, 160, 0.12), 0.45),                                                    # aplasta la bola
             (1.3, A_.boom(0.25), 0.25)]
            + [(T("En los") + k * 0.625, A_.tick(), 0.25) for k in range(5)]                         # paladas
            + [(T("y el hollín") + 0.3, A_.riser(1.8), 0.2),
               (T("frotarlo"), A_.whoosh(0.4), 0.35), (T("frotarlo") + 1.0, A_.whoosh(0.4, False), 0.3),
               (T("Pero llegó") + 0.4, A_.boom(0.35), 0.3),
               (T("figuritas.") - 0.4, A_.pop(500, 1400, 0.1), 0.5)]
            + [(T("Le pusieron") + 0.3 + k * 0.3, A_.pop(400 + k * 120, 900, 0.07), 0.4) for k in range(4)]
            + [(T("Así que") + 0.1, A_.whoosh(0.25, False), 0.3)])
