"""Reel T4-10 · «Hay un animal que, si lo molestas, te recuerda durante años» (cuervos de Seattle y la máscara de cavernícola).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): parque nublado, árboles, banco, farola,
cuervos (posado, graznando, en vuelo), máscara de cavernícola y caja-trampa.
Sin stock ni tarjeta «?»: hasta «El cuervo.» el animal solo se ve como sombra en el suelo y silueta a contraluz;
en el remate se posa en el banco, iluminado."""
import math
import os

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from jager.poses import run
from jager.rig import world_joints
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, en_cabeza, en_mano, escena_factory, flash, hop, portada_st, sprite, sprite_mov, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "vals_oscuro"
CLAVES = ["animal", "molestas", "años", "seattle", "científicos", "máscara", "cavernícola", "atrapar", "anillarlos",
          "soltarlos", "chillidos", "persecuciones", "atrapados", "visto", "contado", "cuervo", "tú"]
ES = os.path.join(F3D, "t4_escenarios")
PARQUE, CIELO = f"{ES}/parque_a", f"{ES}/parque_b"
BANCO = (1090, 1330)              # asiento del banco en pantalla (parque_a)


def vuelo(lt, k=0, vel=7):
    return "cuervo_vuela1" if int(lt * vel + k) % 2 == 0 else "cuervo_vuela2"


def sombra_ave(ctx, x, y, s, lt, k=0, alpha=0.4):
    """Sombra de un pájaro en vuelo proyectada en el suelo (aplanada y negra)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.4)
    sprite(ctx, vuelo(lt, k), 0, 0, s, sil=1.0, alpha=alpha)
    ctx.restore()


def ojos(ctx, x, y, lt, s=1.0, t0=0.0):
    """Dos ojillos brillando en la oscuridad de una copa (parpadean)."""
    if lt < t0 or (lt * 1.3) % 2.1 < 0.12:
        return
    for dx in (-11, 11):
        ctx.arc(x + dx * s, y, 6 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.95, 0.75, 0.95); ctx.fill()
        ctx.arc(x + dx * s + 1, y + 1, 2.5 * s, 0, 2 * math.pi); ctx.set_source_rgba(0, 0, 0, 1); ctx.fill()


def bandada(ctx, lt, n=6, sil=1.0, y0=300, y1=900, vel=260):
    for k in range(n):
        prof = (k * 37 % 10) / 10
        s = lerp(0.25, 0.7, prof); x = (k * 211 + lt * vel * (0.6 + prof)) % 1500 - 200
        y = lerp(y0, y1, (k * 53 % 10) / 10) + math.sin(lt * 3 + k) * 30
        sprite_mov(ctx, vuelo(lt, k), x, y, s, vel * 2, False, sil)


def mascara(ctx, jp, u=1.0):
    if u > 0:
        en_cabeza(ctx, jp, "mascara_a", 0.95, dy=lerp(-500, 0, u))


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · «Hay un animal que, si lo molestas, te recuerda durante años.» — ojos en la copa; una sombra pasa sobre Jager
        S(0.0, "En Seattle,", PARQUE,
          cam=lambda self, lt: (lerp(560, 500, ease(lt / 4.3)), lerp(1000, 950, ease(lt / 4.3)), lerp(1.12, 1.22, ease(lt / 4.3))),
          jager=lambda self, lt: (pose("miedo" if lt > 1.6 else "mirar_lejos", JR(x=700, ground=1820, scale=2.0), expr="asustado" if lt > 1.6 else "pensativo",
                                       look_x=-1).copy(hip_lift=hop(lt, 1.6, 45)), ()),
          mid=lambda self, ctx, lt, jp: ojos(ctx, 260, 640, lt, 1.2),
          fg=lambda self, ctx, lt: sombra_ave(ctx, lerp(-300, 1400, win(lt, 1.2, 2.2)), 1880, 2.4, lt)),
        # 1 · «En Seattle, unos científicos se pusieron una máscara de cavernícola» — la máscara le cae a Jager en la cabeza
        S("En Seattle,", "para atrapar", PARQUE,
          barrido=1,
          cam=lambda self, lt: (lerp(640, 700, ease(lt / 3.6)), lerp(1150, 1050, ease(lt / 3.6)), lerp(1.45, 1.3, ease(lt / 3.6))),
          jager=lambda self, lt: (pose("senalarse" if lt > 2.6 else "presentar", JR(x=700, ground=1820, scale=2.0), expr="picaro", look_x=-1)
                                  .copy(hip_lift=hop(lt, 2.55, 25)), ()),
          front=lambda self, ctx, lt, jp: mascara(ctx, jp, back(win(lt, 2.2, 2.6)))),
        # 2 · «para atrapar a unos cuantos, anillarlos y soltarlos sin hacerles daño.» — caja-trampa que se agita y se suelta
        S("para atrapar", ("Durante años", 1), PARQUE,
          cam=lambda self, lt: (lerp(620, 720, ease(lt / 4.5)), 1180, 1.3),
          jager=lambda self, lt: (pose("agachado" if lt < 2.6 else "celebrar", JL(x=400, ground=1760, scale=2.0), expr="picaro" if lt < 2.6 else "feliz",
                                       look_x=1).copy(hip_lift=hop(lt, 2.6, 30)), ()),
          front=lambda self, ctx, lt, jp: (mascara(ctx, jp),
                                           sprite(ctx, "paquete_cerrado" if lt < 2.6 else "paquete_abierto", 760, 1700, 0.8,
                                                  rot=0.06 * math.sin(lt * 30) * (0.6 < lt < 2.6), aplasta=0.08 * math.sin(lt * 25) * (0.6 < lt < 2.6)),
                                           sprite_mov(ctx, vuelo(lt), 760 + (lt - 2.6) * 500, 1600 - (lt - 2.6) * 900, 0.9, 900, False, 1.0) if lt > 2.6 else None),
          fg=lambda self, ctx, lt: flash(ctx, lt, 2.6, 0.12, 0.4)),
        # 3 · «Durante años, quien saliera con esa máscara se llevaba chillidos y persecuciones.» — Jager huye, le caen en picado
        S(("Durante años", 1), "Y no solo", PARQUE,
          barrido=-1,
          cam=lambda self, lt: (lerp(500, 580, ease(lt / 4.9)), 1080, 1.18 + 0.03 * math.sin(lt * 9)),
          jager=lambda self, lt: (run(pose("reposo", JR(x=lerp(300, 780, (lt / 1.6) % 1), ground=1840, scale=2.0)), lt * 2.6, 1).copy(expr="gritando"), ()),
          front=lambda self, ctx, lt, jp: (mascara(ctx, jp),
                                           [sprite_mov(ctx, vuelo(lt, k), world_joints(jp)["head"][0] - 300 + ((lt * 1.2 + k / 3) % 1) * 700, world_joints(jp)["head"][1] - 150 + 200 * math.sin((lt * 1.2 + k / 3) % 1 * math.pi) - k * 60,
                                                       0.55, 900, False, 1.0) for k in range(3)]),
          fg=lambda self, ctx, lt: [sombra_ave(ctx, ((lt * 900 + k * 500) % 1700) - 300, 1890 + k * 15, 1.6, lt, k) for k in range(3)]),
        # 4 · «Y no solo de los atrapados: también de otros que ni lo habían visto.» — contrapicado, el cielo se llena
        S("Y no solo", "Se lo habían", CIELO,
          cam=lambda self, lt: (540, lerp(1000, 920, ease(lt / 3.9)), lerp(1.05, 1.15, ease(lt / 3.9))),
          jager=lambda self, lt: (pose("senalar_arriba", JL(x=300, ground=1860, scale=2.0), expr="asustado", look_x=1), ()),
          mid=lambda self, ctx, lt, jp: bandada(ctx, lt, int(3 + min(1, lt / 3) * 9), 1.0, 250, 1000),
          front=lambda self, ctx, lt, jp: mascara(ctx, jp)),
        # 5 · «Se lo habían contado entre ellos.» — dos siluetas en el respaldo del banco, cuchicheando
        S("Se lo habían", "¿El animal?", PARQUE,
          barrido=1,
          cam=lambda self, lt: (lerp(880, 920, ease(lt / 2.1)), 1300, 1.5),
          jager=lambda self, lt: (pose("pensando", JL(x=640, ground=1840, scale=2.0), expr="pensativo", look_x=1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "cuervo_grazna" if int(lt * 5) % 2 else "cuervo_pie", BANCO[0] - 130, BANCO[1] - 105, 0.42, sil=1.0),
                                         sprite(ctx, "cuervo_grazna" if int(lt * 5 + 1) % 2 else "cuervo_pie", BANCO[0] - 40, BANCO[1] - 105, 0.42, True, sil=1.0)),
          front=lambda self, ctx, lt, jp: en_mano(ctx, jp, "mascara_a", 0.6, lado="l")),
        # 6 · REVELACIÓN «¿El animal? El cuervo.» — se posa en el banco y se ilumina
        S("¿El animal?", "¿Tú has", PARQUE,
          cam=lambda self, lt: (lerp(680, 600, ease_out(min(1, lt / 1.5))), lerp(1450, 1350, ease_out(min(1, lt / 1.5))), lerp(1.9, 1.5, ease_out(min(1, lt / 1.5)))),
          jager=lambda self, lt: (pose("flipando" if lt > 1.3 else "mirar_lejos", JL(x=400, ground=1900, scale=2.0), expr="flipando", look_x=1)
                                  .copy(hip_lift=hop(lt, 1.3, 50)), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, ("cuervo_grazna" if int(lt * 4) % 2 else "cuervo_pie") if lt > 0.9 else vuelo(lt, 0, 9),
                                               lerp(1300, 640, ease_out(min(1, lt / 0.9))), lerp(900, 1880, ease_out(min(1, lt / 0.9))), 1.3, False,
                                               sil=1 - ease(win(lt, 1.25, 1.6))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 1.3)),
        # 7 · «¿Tú has molestado a alguno? Comenta.» — el cuervo se le posa en la cabeza
        S("¿Tú has", "Por si", PARQUE,
          cam=lambda self, lt: (lerp(560, 600, ease(lt / 2.4)), 1050, 1.15),
          jager=lambda self, lt: (pose("encogerse", JR(x=640, ground=1840, scale=2.0), expr="nervioso", look_x=0), ()),
          front=lambda self, ctx, lt, jp: en_cabeza(ctx, jp, "cuervo_grazna" if int(lt * 4) % 2 else "cuervo_pie", 0.95, dy=-30 + lerp(-600, 0, ease_out(min(1, lt / 0.5))))),
        # 8 · bucle «Por si acaso, recuerda:» — vuelta al plano de arranque, con los ojos en la copa
        S("Por si", tm.end + 1, PARQUE,
          cam=lambda self, lt: (lerp(600, 560, ease(lt / 1.6)), 1000, 1.12),
          jager=lambda self, lt: (pose("mirar_lejos", JR(x=700, ground=1820, scale=2.0), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: ojos(ctx, 260, 640, lt, 1.2, 0.5)),
    ]


def golpes(tm):
    return [tm.at("chillidos"), tm.at("cuervo.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En Seattle,"), portada_st("SI LO MOLESTAS", 300, 120)),
        (0.0, T("En Seattle,"), portada_st("TE RECUERDA AÑOS", 450, 120, YEL, 3, None)),
        (T("En Seattle,"), T("para atrapar"), st("SEATTLE", size=170)),
        (T("cavernícola"), T("para atrapar"), st("MÁSCARA", size=130, col=WHITE, rot=3, bg=RED, y=520)),
        (T("anillarlos"), T("Durante años", 1), st("SIN DAÑO", size=150, col=WHITE, rot=-3, bg=(0.15, 0.55, 0.3))),
        (T("chillidos"), T("Y no solo"), st("¡PERSECUCIONES!", size=104)),
        (T("también"), T("Se lo habían"), st("NI LO HABÍAN VISTO", size=96, col=WHITE, rot=3, bg=RED)),
        (T("Se lo habían"), T("¿El animal?"), st("SE LO CONTARON", size=110)),
        (T("cuervo."), T("¿Tú has"), st("¡EL CUERVO!", size=150, col=WHITE, rot=-4, bg=RED)),
        (T("¿Tú has"), T("Por si"), lambda ctx, u: comment_card(ctx, ["¿HAS MOLESTADO", "A ALGUNO?"], u)),
        (T("Por si"), end, st("TE RECUERDA", size=130, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(1.2, A_.whoosh(0.4), 0.35), (1.6, A_.pop(300, 180, 0.1), 0.3),
             (T("En Seattle,") + 2.2, A_.whoosh(0.25, False), 0.3), (T("En Seattle,") + 2.55, A_.pop(260, 160, 0.12), 0.4),
             (T("para atrapar") + 2.6, A_.whoosh(0.35), 0.4)]
            + [(T("Durante años", 1) + k * 0.8, A_.whoosh(0.3, k % 2 == 0), 0.3) for k in range(5)]
            + [(T("Y no solo") + 0.3, A_.riser(2.5), 0.2),
               (T("cuervo.") - 0.1, A_.boom(0.3), 0.35),
               (T("¿Tú has") + 0.4, A_.pop(500, 1200, 0.08), 0.4),
               (T("Por si") + 0.1, A_.whoosh(0.25, False), 0.3)])
