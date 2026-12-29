"""Reel T4-09 · «Este plástico se inventó para ponerlo en la pared» (el plástico de burbujas nació como papel pintado, 1957).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): salón de época, lámina y rollo de burbujas,
dos cortinas de ducha, invernadero, ordenador de 1960 con bobinas, caja de envío y bodegón de burbujas.
Sin stock ni tarjeta «?»: la lámina es una silueta hasta «era papel pintado», cuando se ilumina en la pared."""
import math
import os

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (BOD, F3D, JL, JR, WHITE, burbuja_pop, en_cabeza, en_mano, escena_factory, flash, hop, portada_st, sprite,
                      sprite_mov, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "swing_jugueteria"
CLAVES = ["plástico", "pared", "1957", "ingenieros", "cortinas", "ducha", "aire", "decoración", "futuro", "nadie",
          "invernaderos", "tampoco", "ordenadores", "máquinas", "envíos", "burbujas", "papel", "pintado", "explotarlo"]
SALON = os.path.join(F3D, "t4_escenarios", "salon30_limpio")
BURB, BURB2 = f"{BOD}/burbujas_a", f"{BOD}/burbujas_b"
J = lambda **k: JR(**{**dict(x=800, ground=1830, scale=2.0), **k})
PARED = (430, 1500)                # dónde cuelga la lámina en la pared (pie del sprite)


def lamina(ctx, lt, sil=1.0, s=1.6, x=PARED[0], y=PARED[1], rot=0.0):
    sprite(ctx, "lamina_a", x, y + 4 * math.sin(lt * 2), s, sil=sil, rot=rot)


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · «Este plástico se inventó para ponerlo en la pared.» — Jager cuelga la lámina misteriosa
        S(0.0, "En 1957,", SALON,
          cam=lambda self, lt: (lerp(560, 520, ease(lt / 2.9)), lerp(1150, 1200, ease(lt / 2.9)), lerp(1.2, 1.3, ease(lt / 2.9))),
          jager=lambda self, lt: (pose("presentar", J(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: lamina(ctx, lt, 1.0, y=lerp(1700, PARED[1], back(win(lt, 0.2, 0.7))))),
        # 1 · «En 1957,» — barrido con la fecha
        S("En 1957,", "dos ingenieros", SALON,
          barrido=1,
          cam=lambda self, lt: (lerp(380, 700, ease(lt / 2)), lerp(1000, 1080, ease(lt / 2)), 1.12),
          jager=lambda self, lt: (pose("senalar_arriba", J(x=820), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: lamina(ctx, lt, 1.0)),
        # 2 · «dos ingenieros pegaron dos cortinas de ducha con aire en medio y pensaron:» — junta las dos cortinas
        S("dos ingenieros", "«Esto", SALON,
          cam=lambda self, lt: (lerp(520, 580, ease(lt / 4.4)), 1180, 1.25),
          jager=lambda self, lt: (pose("presentar" if lt < 2 else "explicar", J(x=830), expr="pensativo" if lt < 2 else "feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "cortina_a", lerp(200, 400, ease(win(lt, 0.8, 2.0))), 1780, 2.3),
                                         sprite(ctx, "cortina_b", lerp(640, 440, ease(win(lt, 0.8, 2.0))), 1780, 2.3, alpha=0.85),
                                         [burbuja_pop(ctx, 450 + (k % 3 - 1) * 60, 1300 + k * 60, 0.8, lt, 2.1 + k * 0.15) for k in range(5)])),
        # 3 · «Esto es la decoración del futuro». — la pared entera forrada (silueta) y Jager orgulloso
        S("«Esto", "No lo", SALON,
          barrido=-1,
          cam=lambda self, lt: (lerp(500, 540, ease(lt / 2.5)), lerp(1100, 1060, ease(lt / 2.5)), 1.1),
          jager=lambda self, lt: (pose("victoria", J(x=820), expr="chulo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: [lamina(ctx, lt, 1.0, 1.4, 200 + k * 330, 1520 - (k % 2) * 30) for k in range(3)]),
        # 4 · «No lo compró nadie.» — solo, con grillos; la lámina se descuelga
        S("No lo", "Lo probaron", SALON,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 1.3)), lerp(1250, 1300, ease(lt / 1.3)), lerp(1.4, 1.55, ease(lt / 1.3))),
          jager=lambda self, lt: (pose("triste", J(x=760), expr="triste", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: lamina(ctx, lt, 1.0, rot=lerp(0, 0.5, ease(win(lt, 0.4, 1.2))), y=PARED[1] + 200 * ease(win(lt, 0.4, 1.2)))),
        # 5 · «Lo probaron para aislar invernaderos. Tampoco.» — lámina (silueta) sobre el invernadero; pulgar abajo
        S("Lo probaron", "Hasta que", SALON,
          barrido=1,
          cam=lambda self, lt: (lerp(460, 560, ease(lt / 2.9)), 1250, 1.2),
          jager=lambda self, lt: (pose("pulgar_arriba", J(x=830), expr="feliz" if lt < 2.1 else "enfadado", look_x=-1)
                                  .copy(arm_r_up=60 if lt < 2.1 else -40, arm_r_lo=90 if lt < 2.1 else -90), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "invernadero_a", 430, 1830, 0.95),
                                         sprite(ctx, "lamina_rollo", lerp(250, 430, ease(win(lt, 0.3, 1.2))), 1830 - 170 - 250 * (1 - ease(win(lt, 0.3, 1.2))), 1.7, sil=1.0))),
        # 6 · «Hasta que una empresa de ordenadores lo usó para proteger sus máquinas en los envíos.»
        S("Hasta que", "Sí:", SALON,
          cam=lambda self, lt: (lerp(540, 600, ease(lt / 4.7)), 1200, 1.15),
          jager=lambda self, lt: (pose("presentar" if lt < 3 else "pulgar_arriba", J(x=860), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "ordenador_a", 430, 1830, 1.0) if lt < 3.2 else None,
                                         lamina(ctx, lt, 1.0, 1.7, 430, lerp(900, 1830, ease(win(lt, 1.2, 2.4)))) if 1.2 < lt < 3.2 else None,
                                         sprite(ctx, "paquete_cerrado", 430, 1830, lerp(0.2, 1.4, back(win(lt, 3.0, 3.5)))) if lt > 3.0 else None)),
        # 7 · REVELACIÓN «Sí: el plástico de burbujas era papel pintado.» — la lámina se ilumina en la pared
        S("Sí:", "Y hoy", SALON,
          barrido=-1,
          cam=lambda self, lt: (lerp(480, 520, ease_out(min(1, lt / 1.8))), lerp(1300, 1200, ease_out(min(1, lt / 1.8))), lerp(1.7, 1.3, ease_out(min(1, lt / 1.8)))),
          jager=lambda self, lt: (pose("flipando" if lt > 1.3 else "pensando", J(x=820), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 1.35, 50)), ()),
          mid=lambda self, ctx, lt, jp: lamina(ctx, lt, 1 - ease(win(lt, 1.3, 1.7)), 1.8),
          fg=lambda self, ctx, lt: flash(ctx, lt, 1.35)),
        # 8 · «Y hoy no hay quien pare de explotarlo.» — bodegón: Jager revienta burbujas sin parar
        S("Y hoy", "¿Cuántas", BURB,
          barrido=1,
          cam=lambda self, lt: (lerp(560, 520, ease(lt / 2.5)), lerp(1100, 1150, ease(lt / 2.5)), 1.15),
          jager=lambda self, lt: (pose("senalar_abajo", JR(x=780, ground=1900, scale=2.1), expr="riendo", look_x=-1).copy(arm_r_up=28 + 10 * math.sin(lt * 14)), ()),
          fg=lambda self, ctx, lt: [burbuja_pop(ctx, 300 + (k * 137) % 500, 1300 + (k * 89) % 400, 1.2, lt, 0.2 + k * 0.22) for k in range(10)]),
        # 9 · «¿Cuántas has explotado hoy? Comenta.»
        S("¿Cuántas", "Así que,", BURB2,
          cam=lambda self, lt: (540, 1100, 1.1),
          jager=lambda self, lt: (pose("contar", JR(x=740, ground=1900, scale=2.1), expr="picaro", look_x=-1), ()),
          fg=lambda self, ctx, lt: [burbuja_pop(ctx, 260 + k * 110, 1450, 1.0, lt, 0.3 + k * 0.4) for k in range(5)]),
        # 10 · bucle «Así que, la próxima vez que lo explotes, piensa:» — vuelve a colgar la lámina (silueta)
        S("Así que,", tm.end + 1, SALON,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 3)), lerp(1150, 1160, ease(lt / 3)), 1.2),
          jager=lambda self, lt: (pose("pensando", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: lamina(ctx, lt, 1.0)),
    ]


def golpes(tm):
    return [tm.at("nadie."), tm.at("pintado.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En 1957,"), portada_st("SE INVENTÓ PARA", 300, 120)),
        (0.0, T("En 1957,"), portada_st("LA PARED", 450, 160, YEL, 3, None)),
        (T("En 1957,"), T("dos ingenieros"), st("1957", size=200)),
        (T("cortinas"), T("«Esto"), st("2 CORTINAS + AIRE", size=100, col=WHITE, rot=3, bg=(0.15, 0.35, 0.75))),
        (T("decoración"), T("No lo"), st("DECORACIÓN", size=130)),
        (T("nadie."), T("Lo probaron"), st("NADIE", size=190, col=WHITE, rot=-4, bg=RED)),
        (T("Tampoco."), T("Hasta que"), st("TAMPOCO", size=150)),
        (T("envíos."), T("Sí:"), st("¡PARA ENVÍOS!", size=120, col=WHITE, rot=3, bg=(0.15, 0.55, 0.3))),
        (T("pintado."), T("Y hoy"), st("¡PAPEL PINTADO!", size=120, col=WHITE, rot=-4, bg=RED)),
        (T("explotarlo."), T("¿Cuántas"), st("¡POP!", size=200)),
        (T("¿Cuántas"), T("Así que,"), lambda ctx, u: comment_card(ctx, ["¿CUÁNTAS HAS", "EXPLOTADO HOY?"], u)),
        (T("Así que,"), end, st("ERA PARA LA PARED", size=100, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.3, A_.whoosh(0.3), 0.3),
             (T("En 1957,") + 0.1, A_.whoosh(0.3), 0.3),
             (T("dos ingenieros") + 2.0, A_.pop(300, 180, 0.1), 0.3)]
            + [(T("dos ingenieros") + 2.1 + k * 0.15, A_.pop(800 + k * 100, 1400, 0.05), 0.25) for k in range(5)]
            + [(T("nadie.") + 0.3, A_.tick(), 0.2), (T("nadie.") + 0.7, A_.tick(), 0.2),
               (T("Tampoco."), A_.boom(0.3), 0.25),
               (T("Hasta que") + 3.0, A_.pop(260, 160, 0.12), 0.4),
               (T("pintado.") - 0.05, A_.boom(0.3), 0.35)]
            + [(T("Y hoy") + 0.2 + k * 0.22, A_.pop(700 + (k * 97) % 600, 1500, 0.05), 0.35) for k in range(10)]
            + [(T("¿Cuántas") + 0.3 + k * 0.4, A_.pop(900, 1500, 0.05), 0.3) for k in range(5)]
            + [(T("Así que,") + 0.1, A_.whoosh(0.25, False), 0.3)])
