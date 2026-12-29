"""Reel T4-08 · «Antes de los despertadores, te despertaban de una forma muy rara» (los knocker-uppers de Londres).
Formato publicado + estilo nuevo: Jager 2D (con boina, de despertador humano) y todo lo demás 3D (Blender): calle
obrera de Londres de madrugada y de día (misma cámara), farola de gas, despertador, pértiga, cerbatana, guisantes
y el vecino en camisón que se asoma enfadado.
Sin stock ni tarjeta «?»: lo que dispara la cerbatana es un puntito a contraluz hasta «Guisantes secos.»."""
import math
import os

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from jager.poses import walk
from jager.rig import world_joints
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (BOD, F3D, JL, JR, WHITE, en_cabeza, en_mano, escena_factory, flash, hop, portada_st, sprite, sprite_mov, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "lofi_insomnio"
CLAVES = ["despertadores", "rara", "inglaterra", "trabajo", "madrugada", "obreros", "palo", "londres", "cerbatana",
          "disparaban", "guisantes", "secos", "ventana", "asomabas", "nadie", "día", "despertador"]
ES = os.path.join(F3D, "t4_escenarios")
NOCHE, DIA = f"{ES}/londres_noche", f"{ES}/londres_dia"
GUIS = f"{BOD}/guisantes_a"
VENTANA = (580, 610, 230, 290)    # ventana del primer piso (centro x, y, ancho, alto) en la placa
J = lambda **k: JR(**{**dict(x=640, ground=1830, scale=2.0), **k})


def boina(ctx, jp):
    en_cabeza(ctx, jp, "boina_a", 0.8, dy=6)


def vecino(ctx, lt, t0, enfadado=True):
    """El vecino se asoma tras el cristal de la ventana (recortado al marco)."""
    if lt < t0:
        return
    cx, cy, w, h = VENTANA
    ctx.save(); ctx.rectangle(cx - w / 2, cy - h / 2, w, h); ctx.clip()
    sprite(ctx, "vecino_enfadado" if enfadado else "vecino_a", cx, cy + h / 2 + lerp(300, 30, back(win(lt, t0, t0 + 0.35))), 0.95)
    ctx.restore()


def disparo(ctx, lt, t0, x0, y0, sil, d=0.35):
    """Un guisante de la cerbatana a la ventana (sil=1: puntito negro, sin desvelar)."""
    u = (lt - t0) / d
    if 0 <= u <= 1:
        x = lerp(x0, VENTANA[0], u); y = lerp(y0, VENTANA[1], u) - 120 * math.sin(math.pi * u)
        sprite(ctx, "guisante_a", x, y, 1.4, sil=sil)
    elif 1 < u < 1.8:                                   # rebote en el cristal
        v = (u - 1) / 0.8
        sprite(ctx, "guisante_a", VENTANA[0] + 60 * v, VENTANA[1] + 900 * v * v, 1.4, sil=sil)


def cerbatana(ctx, jp, lt, sopla=0.0):
    """Cerbatana en la boca, apuntando arriba a la ventana."""
    hx, hy = world_joints(jp)["head"]
    sprite(ctx, "cerbatana_a", hx - 40, hy + 10 - 8 * sopla, 1.0, True, rot=0.95)


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    tiros = [T("Contra") + k * 0.4 for k in range(5)]
    return [
        # 0 · «Antes de los despertadores, te despertaban de una forma muy rara.» — Jager aparta el despertador
        S(0.0, "En Inglaterra", NOCHE,
          cam=lambda self, lt: (lerp(560, 600, ease(lt / 4.1)), lerp(1300, 1250, ease(lt / 4.1)), lerp(1.35, 1.5, ease(lt / 4.1))),
          jager=lambda self, lt: (pose("stop" if lt > 1.4 else "sorpresa", J(x=760), expr="enfadado" if lt > 1.4 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "despertador_b" if int(lt * 16) % 2 and lt < 1.4 else "despertador_a",
                                               lerp(460, 300, ease(win(lt, 1.4, 1.8))) + (6 * math.sin(lt * 70) if lt < 1.4 else 0), 1830, 1.9,
                                               rot=lerp(0, -1.6, ease(win(lt, 1.4, 1.8))), alpha=1 - ease(win(lt, 1.9, 2.3)))),
        # 1 · «En Inglaterra había un trabajo: ir de madrugada casa por casa, despertando a los obreros.»
        S("En Inglaterra", "Unos golpeaban", NOCHE,
          barrido=1,
          cam=lambda self, lt: (lerp(380, 720, ease(lt / 5.6)), 1080, 1.12),
          jager=lambda self, lt: (walk(pose("reposo", J(x=lerp(220, 860, lt / 5.6))), lt * 1.2, 1).copy(expr="bostezo" if 2.5 < lt < 3.5 else "neutral"), ()),
          front=lambda self, ctx, lt, jp: boina(ctx, jp)),
        # 2 · «Unos golpeaban la ventana con un palo largo.» — toc, toc con la pértiga
        S("Unos golpeaban", "Pero otros,", NOCHE,
          cam=lambda self, lt: (lerp(560, 600, ease(lt / 2.6)), lerp(1000, 900, ease(lt / 2.6)), 1.12),
          jager=lambda self, lt: (pose("senalar_arriba", J(x=700), expr="picaro", look_x=-1).copy(arm_r_up=150 + 8 * math.sin(lt * 14)), ()),
          front=lambda self, ctx, lt, jp: (boina(ctx, jp), en_mano(ctx, jp, "palo_a", 1.05, rot=-0.13 + 0.03 * math.sin(lt * 14)))),
        # 3 · «Pero otros, en Londres, usaban una cerbatana.» — saca la cerbatana y apunta
        S("Pero otros,", "¿Y qué", NOCHE,
          barrido=-1,
          cam=lambda self, lt: (lerp(640, 600, ease(lt / 3.3)), lerp(1250, 1150, ease(lt / 3.3)), lerp(1.5, 1.35, ease(lt / 3.3))),
          jager=lambda self, lt: (pose("pensando" if lt < 1.6 else "chulo", J(x=700), expr="picaro", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: (boina(ctx, jp), cerbatana(ctx, jp, lt) if lt > 1.6 else None)),
        # 4 · «¿Y qué disparaban?» — sopla: un puntito oscuro vuela a la ventana
        S("¿Y qué", "Guisantes", NOCHE,
          cam=lambda self, lt: (lerp(620, 590, ease(lt / 1.25)), lerp(1100, 900, ease(lt / 1.25)), 1.2),
          jager=lambda self, lt: (pose("chulo", J(x=700), expr="hablando", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: (boina(ctx, jp), cerbatana(ctx, jp, lt, math.sin(math.pi * win(lt, 0.3, 0.5))),
                                           disparo(ctx, lt, 0.45, world_joints(jp)["head"][0] - 230, world_joints(jp)["head"][1] - 200, 1.0))),
        # 5 · REVELACIÓN «Guisantes secos.» — bodegón de guisantes; uno rebota iluminado
        S("Guisantes", "Contra", GUIS,
          cam=lambda self, lt: (lerp(560, 520, ease_out(min(1, lt / 1.5))), 1080, lerp(1.35, 1.15, ease_out(min(1, lt / 1.5)))),
          jager=lambda self, lt: (pose("flipando", JR(x=860, ground=1900, scale=2.0), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.0, 50)), ()),
          front=lambda self, ctx, lt, jp: sprite(ctx, "guisante_a", 470, 1250 - 300 * abs(math.sin(lt * 6)) * math.exp(-lt * 1.5), 5.0),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 6 · «Contra tu ventana, hasta que te asomabas.» — ráfaga de guisantes; el vecino se asoma furioso
        S("Contra", "¿Y a", NOCHE,
          barrido=1,
          cam=lambda self, lt: (lerp(560, 600, ease(lt / 2.5)), lerp(1000, 900, ease(lt / 2.5)), 1.15),
          jager=lambda self, lt: (pose("chulo" if lt < 1.8 else "encogerse", J(x=720), expr="picaro" if lt < 1.8 else "nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: vecino(ctx, lt, 1.6),
          front=lambda self, ctx, lt, jp: (boina(ctx, jp), cerbatana(ctx, jp, lt) if lt < 1.8 else None,
                                           [disparo(ctx, lt, t - self.t0, world_joints(jp)["head"][0] - 230, world_joints(jp)["head"][1] - 200, 0.0) for t in tiros])),
        # 7 · «¿Y a ellos quién los despertaba?» — Jager se rasca la cabeza bajo la farola
        S("¿Y a", "Nadie:", NOCHE,
          cam=lambda self, lt: (lerp(700, 740, ease(lt / 2)), lerp(1250, 1200, ease(lt / 2)), 1.4),
          jager=lambda self, lt: (pose("rascarse", J(x=780), expr="pensativo", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: boina(ctx, jp)),
        # 8 · «Nadie: dormían de día.» — la MISMA calle a pleno día; Jager durmiendo en el escalón
        S("Nadie:", "¿Guisantazo", DIA,
          barrido=-1,
          cam=lambda self, lt: (lerp(560, 520, ease(lt / 2)), lerp(1300, 1350, ease(lt / 2)), 1.4),
          jager=lambda self, lt: (pose("dormido", J(x=540, ground=1840), look_x=0), ()),
          front=lambda self, ctx, lt, jp: boina(ctx, jp),
          fg=lambda self, ctx, lt: SN_zzz(ctx, lt)),
        # 9 · «¿Guisantazo o despertador? Comenta.»
        S("¿Guisantazo", "Porque", DIA,
          cam=lambda self, lt: (540, 1150, 1.2),
          jager=lambda self, lt: (pose("contar", J(x=760), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "despertador_b" if int(lt * 14) % 2 else "despertador_a", 380, 1830, 1.7),
          front=lambda self, ctx, lt, jp: boina(ctx, jp)),
        # 10 · bucle «Porque sí:» — vuelve a la madrugada con el despertador sonando
        S("Porque", tm.end + 1, NOCHE,
          cam=lambda self, lt: (560, 1300, 1.35),
          jager=lambda self, lt: (pose("sorpresa", J(x=760), expr="sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "despertador_b" if int(lt * 16) % 2 else "despertador_a", 460 + 6 * math.sin(lt * 70), 1830, 1.9)),
    ]


def SN_zzz(ctx, lt):
    from t4_comun import zzz
    zzz(ctx, 620, 1350, lt, 1.4)


def golpes(tm):
    return [tm.at("cerbatana."), tm.at("Guisantes")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En Inglaterra"), portada_st("ASÍ TE", 300, 140)),
        (0.0, T("En Inglaterra"), portada_st("DESPERTABAN", 450, 140, YEL, 3, None)),
        (T("trabajo:"), T("Unos golpeaban"), st("DESPERTADOR HUMANO", size=90)),
        (T("palo"), T("Pero otros,"), st("¡TOC, TOC!", size=150, col=WHITE, rot=3, bg=(0.15, 0.35, 0.75))),
        (T("cerbatana."), T("¿Y qué"), st("¡CERBATANA!", size=130)),
        (T("Guisantes"), T("Contra"), st("¡GUISANTES!", size=150, col=WHITE, rot=-4, bg=RED)),
        (T("asomabas."), T("¿Y a"), st("¡YA VOY!", size=150)),
        (T("Nadie:"), T("¿Guisantazo"), st("DORMÍAN DE DÍA", size=110, col=WHITE, rot=3, bg=(0.15, 0.55, 0.3))),
        (T("¿Guisantazo"), T("Porque"), lambda ctx, u: comment_card(ctx, ["¿GUISANTAZO O", "DESPERTADOR?"], u)),
        (T("Porque"), end, st("NI DESPERTADOR", size=120, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(k * 0.12, A_.tick(), 0.25) for k in range(11)]                                          # despertador
            + [(1.4, A_.whoosh(0.3), 0.35),
               (T("En Inglaterra") + 0.1, A_.whoosh(0.3), 0.3)]
            + [(T("Unos golpeaban") + 0.3 + k * 0.45, A_.tick(), 0.45) for k in range(4)]             # toc toc
            + [(T("cerbatana.") - 0.1, A_.pop(300, 180, 0.1), 0.3),
               (T("¿Y qué") + 0.45, A_.pop(900, 400, 0.06), 0.4), (T("¿Y qué") + 0.8, A_.tick(), 0.5),
               (T("Guisantes") - 0.05, A_.boom(0.3), 0.35)]
            + [(T("Contra") + k * 0.4 + 0.35, A_.tick(), 0.5) for k in range(5)]
            + [(T("asomabas.") - 0.3, A_.whoosh(0.3, False), 0.3),
               (T("Nadie:") + 0.1, A_.whoosh(0.25, False), 0.3),
               (T("Porque") + 0.05, A_.whoosh(0.25, False), 0.3)])
