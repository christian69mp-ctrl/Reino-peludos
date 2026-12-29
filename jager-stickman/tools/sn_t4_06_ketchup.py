"""Reel T4-06 · «Hace casi doscientos años, esto te lo recetaba el médico» (el kétchup vendido como medicina, 1830s).
Formato publicado + estilo nuevo: Jager 2D (de boticario) y todo lo demás 3D (Blender): botica de 1830 con tarros,
mostrador, frascos de píldoras (el bueno y las imitaciones), píldoras, tomate, botella, patatas y bodegones.
Sin stock ni tarjeta «?»: el ingrediente es una silueta hasta «Tomate.», que se ilumina."""
import math
import os

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (BOD, F3D, JL, JR, WHITE, en_cabeza, en_mano, escena_factory, flash, hop, portada_st, sprite, sprite_mov, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "minueto_moda"
CLAVES = ["doscientos", "médico", "1830", "ohio", "diarrea", "indigestión", "ictericia", "pastillas", "farmacia", "éxito",
          "imitadores", "ingrediente", "principal", "tomate", "kétchup", "patatas", "mayonesa"]
BOT = os.path.join(F3D, "t4_escenarios", "botica_a")
PASTI, KET, KET2 = f"{BOD}/pastillas_a", f"{BOD}/ketchup_a", f"{BOD}/ketchup_b"
MESA = 1080                       # tablero del mostrador en pantalla (botica)
JM = lambda **k: JR(**{**dict(x=760, ground=1960, scale=2.2), **k})


def pildoras(ctx, lt, t0, x, n=9, s=1.0):
    """Píldoras que caen del frasco y rebotan sobre el mostrador."""
    for k in range(n):
        u = lt - t0 - k * 0.07
        if u <= 0:
            continue
        xx = x + (k - n / 2) * 26 * s + u * 40 * ((k % 3) - 1)
        y = MESA - max(0.0, 240 * (1 - u * 2.2)) * (u < 0.45) - 30 * abs(math.sin(u * 9)) * math.exp(-u * 4) * (u >= 0.45)
        sprite(ctx, "pastilla_a", xx, min(MESA, y), 1.1 * s)


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · «Hace casi doscientos años, esto te lo recetaba el médico.» — el boticario Jager receta un frasco misterioso
        S(0.0, "En la", BOT,
          cam=lambda self, lt: (lerp(560, 500, ease(lt / 4.1)), lerp(1060, 1100, ease(lt / 4.1)), lerp(1.2, 1.32, ease(lt / 4.1))),
          jager=lambda self, lt: (pose("presentar" if lt < 2.2 else "explicar_uno", JM(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "frasco_ambar", 420, MESA, 1.5, sil=1.0, rot=0.03 * math.sin(lt * 3))),
        # 1 · «En la década de 1830,» — barrido por la botica
        S("En la", "un médico", BOT,
          barrido=1,
          cam=lambda self, lt: (lerp(380, 700, ease(lt / 2.2)), lerp(900, 980, ease(lt / 2.2)), 1.12),
          jager=lambda self, lt: (pose("presentar", JM(x=820), expr="feliz", look_x=-1), ())),
        # 2 · «un médico de Ohio aseguró que curaba la diarrea, la indigestión y hasta la ictericia.» — Jager enumera con los dedos
        S("un médico", "Se vendía", BOT,
          cam=lambda self, lt: (lerp(520, 600, ease(lt / 5.4)), 1060, lerp(1.25, 1.35, ease(lt / 5.4))),
          jager=lambda self, lt: (pose("contar" if lt > 1.2 else "explicar", JM(x=720), expr="feliz" if lt < 3.5 else "flipando", look_x=-1)
                                  .copy(hip_lift=hop(lt, 4.3, 40)), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "frasco_ambar", 400, MESA, 1.4, sil=1.0, aplasta=0.06 * math.sin(math.pi * win(lt, 4.3, 4.6)))),
        # 3 · «Se vendía en pastillas, en la farmacia.» — vuelca el frasco: llueven píldoras
        S("Se vendía", "Fue tal", PASTI,
          barrido=-1,
          cam=lambda self, lt: (lerp(560, 520, ease(lt / 2.4)), lerp(1150, 1200, ease(lt / 2.4)), 1.2),
          jager=lambda self, lt: (pose("senalar_abajo", JR(x=860, ground=1960, scale=2.1), expr="feliz", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: [sprite(ctx, "pastilla_a", 300 + k * 80 + 20 * math.sin(k), 1520 + lerp(-1100, 0, ease_out(min(1, max(0, lt - k * 0.08) / 0.4)))
                                                  - 40 * abs(math.sin(max(0, lt - k * 0.08) * 10)) * math.exp(-max(0, lt - k * 0.08) * 3), 3.2)
                                           for k in range(6)]),
        # 4 · «Fue tal éxito que salieron imitadores con pastillas que no llevaban ni el ingrediente principal.»
        S("Fue tal", "¿El ingrediente?", BOT,
          cam=lambda self, lt: (lerp(480, 560, ease(lt / 5.6)), 1080, 1.25),
          jager=lambda self, lt: (pose("facepalm" if lt > 3.0 else "sorpresa", JM(x=800), expr="enfadado" if lt > 3.0 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: ([sprite(ctx, "frasco_gris", lerp(-200, 260 + k * 130, back(win(lt, 1.0 + k * 0.3, 1.5 + k * 0.3))), MESA, 1.1) for k in range(4)]
                                         + [sprite(ctx, "frasco_ambar", 560, MESA, 1.4, sil=1.0)])),
        # 5 · REVELACIÓN «¿El ingrediente? Tomate.» — la silueta se ilumina: un tomate
        S("¿El ingrediente?", "Hoy lo", BOT,
          cam=lambda self, lt: (lerp(520, 500, ease_out(min(1, lt / 1.5))), lerp(1120, 1080, ease_out(min(1, lt / 1.5))), lerp(1.8, 1.45, ease_out(min(1, lt / 1.5)))),
          jager=lambda self, lt: (pose("flipando" if lt > 1.2 else "pensando", JM(x=720), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 1.2, 50)), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "tomate_a", 440, MESA, 1.8, sil=1 - ease(win(lt, 1.2, 1.5)), aplasta=0.15 * math.sin(math.pi * win(lt, 1.2, 1.45))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 1.22)),
        # 6 · «Hoy lo llamamos kétchup… y se lo echas a las patatas.» — bodegón de kétchup; Jager riega las patatas
        S("Hoy lo", "¿Kétchup o", KET,
          barrido=1,
          cam=lambda self, lt: (lerp(600, 520, ease(lt / 3.4)), lerp(1060, 1100, ease(lt / 3.4)), 1.15),
          jager=lambda self, lt: (pose("senalar_izq", JR(x=860, ground=1960, scale=2.1), expr="feliz", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: (sprite(ctx, "patatas_a", 560, 1720, 1.9) if lt > 1.5 else None,
                                           en_mano(ctx, jp, "botella_a", 1.0, lado="r", rot=-1.9 if lt > 1.5 else -0.3))),
        # 7 · «¿Kétchup o mayonesa? Comenta.»
        S("¿Kétchup o", "Porque,", KET2,
          cam=lambda self, lt: (540, lerp(1100, 1060, ease(lt / 2.5)), 1.1),
          jager=lambda self, lt: (pose("contar", JR(x=800, ground=1960, scale=2.1), expr="pensativo", look_x=-1), ())),
        # 8 · bucle «Porque, aunque no lo parezca:» — vuelve el boticario con el frasco misterioso
        S("Porque,", tm.end + 1, BOT,
          barrido=-1,
          cam=lambda self, lt: (lerp(580, 560, ease(lt / 2)), 1060, 1.2),
          jager=lambda self, lt: (pose("presentar", JM(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "frasco_ambar", 420, MESA, 1.5, sil=1.0)),
    ]


def golpes(tm):
    return [tm.at("ictericia."), tm.at("Tomate.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En la"), portada_st("TE LO RECETABA", 300, 120)),
        (0.0, T("En la"), portada_st("EL MÉDICO", 450, 150, YEL, 3, None)),
        (T("En la"), T("un médico"), st("1830", size=200)),
        (T("diarrea,"), T("la indigestión"), st("DIARREA", size=150, col=WHITE, rot=3, bg=RED)),
        (T("la indigestión"), T("y hasta"), st("INDIGESTIÓN", size=120, col=WHITE, rot=-3, bg=(0.15, 0.35, 0.75))),
        (T("ictericia."), T("Se vendía"), st("¡ICTERICIA!", size=130)),
        (T("farmacia."), T("Fue tal"), st("EN FARMACIA", size=120, col=WHITE, rot=3, bg=(0.15, 0.55, 0.3))),
        (T("imitadores"), T("¿El ingrediente?"), st("IMITACIONES", size=120)),
        (T("Tomate."), T("Hoy lo"), st("¡TOMATE!", size=170, col=WHITE, rot=-4, bg=RED)),
        (T("kétchup…"), T("¿Kétchup o"), st("KÉTCHUP", size=170)),
        (T("¿Kétchup o"), T("Porque,"), lambda ctx, u: comment_card(ctx, ["¿KÉTCHUP", "O MAYONESA?"], u)),
        (T("Porque,"), end, st("ERA MEDICINA", size=130, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(2.0, A_.pop(300, 180, 0.1), 0.3),
             (T("En la") + 0.1, A_.whoosh(0.3), 0.3),
             (T("diarrea,"), A_.tick(), 0.35), (T("la indigestión"), A_.tick(), 0.35), (T("ictericia."), A_.pop(500, 1200, 0.08), 0.4)]
            + [(T("Se vendía") + k * 0.08 + 0.4, A_.pop(1200 + k * 60, 1800, 0.04), 0.2) for k in range(6)]
            + [(T("Fue tal") + 1.0 + k * 0.3, A_.whoosh(0.2), 0.2) for k in range(4)]
            + [(T("Tomate.") - 0.05, A_.boom(0.3), 0.35),
               (T("Hoy lo") + 0.1, A_.whoosh(0.3), 0.3), (T("patatas.") - 0.1, A_.pop(200, 120, 0.15), 0.4),
               (T("Porque,") + 0.1, A_.whoosh(0.25, False), 0.3)])
