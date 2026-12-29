"""Reel T4-02 · «Australia perdió una guerra… contra emús» (Gran Guerra del Emú, 1932).
Formato publicado (karaoke, rótulos, remate con golpe, bucle) + estilo nuevo: Jager 2D animado y TODO lo demás 3D
(Blender, motor de texturas): trigal al atardecer, emú, camión de 1932, cartuchos y sombrero son renders/sprites.
Sin imágenes de stock y sin tarjeta «?»: el emú sale a contraluz (silueta) hasta «Emús.» y entonces se ilumina."""
import math
import os

from jager import pose
from jager import audio as A_
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (BOD, F3D, JL, JR, WHITE, bandera_blanca, emu_corre, escena_factory, flash, hop, polvo_luz, portada_st,
                      sprite, sprite_mov, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "western_banjo"
CLAVES = ["australia", "guerra", "1932", "ejército", "ametralladoras", "veinte", "mil", "enemigos", "cincuenta", "balas",
          "camión", "retiró", "emús", "pájaros", "vuelan", "tú"]
ES = os.path.join(F3D, "t4_escenarios")
CAMPO, CAMINO = f"{ES}/trigal_a", f"{ES}/trigal_b"


def emu_quieto(ctx, lt, x, y, s, sil, flip=False):
    sprite(ctx, "emu_pie", x, y + math.sin(lt * 2.2) * 4, s, flip, sil, aplasta=0.04 * math.sin(lt * 2.2))


def horda(ctx, lt, sil=1.0):
    """«Veinte mil enemigos»: emús pequeños cruzando el trigal a distintas distancias."""
    for k in sorted(range(14), key=lambda k: (k * 37 % 10)):
        prof = (k * 37 % 10) / 10
        s = lerp(0.12, 0.34, prof); y = lerp(1250, 1420, prof); vel = lerp(90, 260, prof)
        x = (k * 173 + lt * vel) % 1500 - 200
        sprite_mov(ctx, emu_corre(lt + k * 0.07, 14), x, y, s, vel * 2, False, sil)


def escenas(tm):
    S = escena_factory(tm)
    camion_x = lambda lt: lerp(-200, 330, ease_out(win(lt, 0, 1.2)))
    traq = lambda lt: abs(math.sin(lt * 18)) * 8
    return [
        # 0 · «Australia perdió una guerra. Y no contra otro país.» — el enemigo, a contraluz
        S(0.0, "En 1932", CAMPO,
          cam=lambda self, lt: (lerp(600, 480, ease(lt / 3.5)), 1000, 1.02 + 0.07 * ease(lt / 3.5)),
          jager=lambda self, lt: (pose("senalar_izq" if lt > 1.0 else "pensando", JR(x=lerp(840, 860, ease(lt / 3))), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, emu_corre(lt, 5) if lt < 2.4 else "emu_pie", lerp(250, 360, ease_out(min(1, lt / 2.4))),
                                               lerp(1640, 1720, min(1, lt / 2.4)), lerp(0.85, 1.05, min(1, lt / 2.4)), False, 1.0),
          fg=lambda self, ctx, lt: polvo_luz(ctx, lt)),
        # 1 · «En 1932 mandó al ejército, con ametralladoras,» — Jager da un toque a los cartuchos y tintinean
        S("En 1932", "contra veinte", f"{BOD}/balas_a",
          barrido=1,
          cam=lambda self, lt: (lerp(420, 680, ease(lt / 2.6)), 980, 1.12 + 0.04 * lt),
          jager=lambda self, lt: (pose("senalar", JL(x=200, ground=1880, scale=2.2), expr="neutral", look_x=1).copy(hip_lift=hop(lt, 0.9, 25)), ())),
        # 2 · «contra veinte mil enemigos que arrasaban sus cosechas.» — la horda cruza el trigal
        S("contra veinte", "El enemigo", CAMPO,
          cam=lambda self, lt: (lerp(460, 640, ease(lt / 2.4)), lerp(1060, 1000, ease(lt / 2.4)), 1.15),
          fg=lambda self, ctx, lt: polvo_luz(ctx, lt, 40, (0.95, 0.8, 0.6)),
          jager=lambda self, lt: (pose("miedo", JR(x=820), expr="gritando", look_x=-1).copy(hip_lift=hop(lt % 0.6, 0, 18, 0.3)), ()),
          mid=lambda self, ctx, lt, jp: horda(ctx, lt)),
        # 3 · «El enemigo se separaba en grupos, corría a cincuenta por hora…» — le pasan rozando y Jager gira mareado
        S("El enemigo", "Montaron", CAMINO,
          barrido=-1,
          cam=lambda self, lt: (540 + 30 * math.sin(lt * 1.3), 1000, 1.08 + 0.04 * lt),
          jager=lambda self, lt: (pose("mareado" if lt > 2.2 else "sorpresa", JR(x=640, ground=1760, scale=2.1),
                                       expr="mareado" if lt > 2.2 else "flipando").copy(torso=10 * math.sin(lt * 9) * win(lt, 0.4, 0.8)), ()),
          mid=lambda self, ctx, lt, jp: [sprite_mov(ctx, emu_corre(lt + k * 0.1, 18), lerp(-400, 1500, (lt * 0.55 + k * 0.33) % 1.2), 1700 - k * 30,
                                                    0.62 - k * 0.08, 1900 * 0.55, False, 1.0) for k in range(2, -1, -1)]),
        # 4 · «Montaron una ametralladora en un camión: el camión no los alcanzaba.» — Jager subido al camión, que traquetea
        S("Montaron", "Al mes", CAMINO,
          cam=lambda self, lt: (lerp(380, 700, ease(lt / 3.2)), 1020, 1.2),
          jager=lambda self, lt: (pose("facepalm" if lt > 2.3 else "senalar", JL(x=camion_x(lt) + 40, ground=1600 - traq(lt), scale=1.5),
                                       expr="triste" if lt > 2.3 else "chulo", look_x=1), ()),
          mid=lambda self, ctx, lt, jp: (
              [sprite_mov(ctx, emu_corre(lt + k * 0.13, 16), 700 + lt * 220 + k * 160, 1650 - k * 25, 0.42, 900, False, 1.0) for k in range(3)],
              sprite(ctx, "camion_lado", camion_x(lt) + 120, 1760 - traq(lt), 0.75))),
        # 5 · «Al mes, el ejército se retiró.» — Jager ondea la bandera blanca en el trigal
        S("Al mes", ("El enemigo", 1), CAMPO,
          barrido=1,
          cam=lambda self, lt: (lerp(620, 560, ease(lt / 2.5)), 1040, 1.08 + 0.08 * ease(lt / 2.5)),
          fg=lambda self, ctx, lt: polvo_luz(ctx, lt),
          jager=lambda self, lt: (pose("saludo", JR(x=520), expr="triste", look_x=1), ()),
          front=lambda self, ctx, lt, jp: bandera_blanca(ctx, 680, 1380, 1.7, lt, win(lt, 0.3, 0.6))),
        # 6 · «¿El enemigo?» — la silueta muy cerca
        S(("El enemigo", 1), "Emús.", CAMPO,
          cam=lambda self, lt: (lerp(560, 430, ease(lt / 0.9)), lerp(1000, 880, ease(lt / 0.9)), 1.1 + 0.25 * ease(lt / 0.9)),
          jager=lambda self, lt: (pose("miedo", JR(x=880), expr="nervioso", look_x=-1).copy(hip_lift=hop(lt, 0.3, 30)), ()),
          mid=lambda self, ctx, lt, jp: emu_quieto(ctx, lt, 420, 1800, 1.35, 1.0)),
        # 7 · REVELACIÓN «Emús. Pájaros que ni siquiera vuelan.» — se ilumina y le cae el sombrero de soldado
        S("Emús.", "¿Contra cuántos", CAMPO,
          cam=lambda self, lt: (lerp(470, 560, ease_out(min(1, lt / 2))), 960, lerp(1.3, 1.04, ease_out(min(1, lt / 2)))),
          jager=lambda self, lt: (pose("flipando", JR(x=870), expr="flipando", look_x=-1, look_y=-0.4).copy(hip_lift=hop(lt, 0.0, 50)), ()),
          mid=lambda self, ctx, lt, jp: (
              emu_quieto(ctx, lt, 380, 1760, 1.15, 1 - ease(win(lt, 0.0, 0.3))),
              sprite(ctx, "sombrero_x", 380 + (700 - 520) * 1.15, 1760 - (1050 - 352) * 1.15 - 330 * (1 - back(win(lt, 0.25, 0.6))),
                     0.75, False, 0.0, aplasta=0.6 * math.sin(math.pi * win(lt, 0.6, 0.8)))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.0)),
        # 8 · «¿Contra cuántos emús ganarías tú? Comenta.» — el emú le picotea la cabeza a Jager
        S("¿Contra cuántos", "Porque sí", CAMPO,
          cam=lambda self, lt: (560 + (8 * math.sin(lt * 70) if (lt * 2.5) % 1 < 0.12 else 0), 1000, 1.08 + 0.03 * lt),
          jager=lambda self, lt: (pose("sorpresa" if (lt * 2.5) % 1 < 0.45 else "encogerse", JR(x=700), expr="gritando" if (lt * 2.5) % 1 < 0.45 else "nervioso", look_x=-1)
                                  .copy(hip_lift=hop((lt * 2.5) % 1, 0.12, 70, 0.35)), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "emu_picotea" if (lt * 2.5) % 1 < 0.3 else "emu_pie", 330, 1780, 1.1)),
        # 9 · bucle «Porque sí, aunque suene a chiste:» → «Australia perdió una guerra…»
        S("Porque sí", tm.end + 1, CAMPO,
          barrido=-1,
          cam=lambda self, lt: (lerp(600, 540, ease(lt / 2)), 1000, 1.02 + 0.03 * lt),
          fg=lambda self, ctx, lt: polvo_luz(ctx, lt),
          jager=lambda self, lt: (pose("pensando", JR(x=860), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: emu_quieto(ctx, lt, 360, 1720, 1.05, ease(win(lt, 0.0, 0.4)))),
    ]


def golpes(tm):
    return [tm.at("Al mes"), tm.at("Emús.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En 1932"), portada_st("AUSTRALIA PERDIÓ", 300, 92)),
        (0.0, T("En 1932"), portada_st("UNA GUERRA", 450, 140, YEL, 3, None)),
        (T("En 1932"), T("contra veinte"), st("1932", size=190)),
        (T("contra veinte"), T("El enemigo"), st("20.000 ENEMIGOS", size=110, col=WHITE, rot=3, bg=RED)),
        (T("El enemigo"), T("Montaron"), st("50 KM/H", size=170)),
        (T("Montaron"), T("Al mes"), st("NI CON UN CAMIÓN", size=110, col=WHITE, rot=3, bg=(0.15, 0.35, 0.75))),
        (T("Al mes"), T("El enemigo", 1), st("SE RETIRARON", size=120, col=WHITE, rot=-3, bg=RED)),
        (T("El enemigo", 1), T("Emús."), st("¿EL ENEMIGO?", size=140)),
        (T("Emús."), T("¿Contra cuántos"), st("¡EMÚS!", x=600, y=300, size=190)),
        (T("¿Contra cuántos"), T("Porque sí"), lambda ctx, u: comment_card(ctx, ["¿CONTRA CUÁNTOS", "EMÚS GANARÍAS?"], u)),
        (T("Porque sí"), end, st("PERDIÓ UNA GUERRA", size=100, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    r = T("Emús.")
    q = T("¿Contra cuántos")
    return ([(T("En 1932") + 0.95, A_.clink(2600, 0.5), 0.45),               # Jager toca los cartuchos
             (T("contra veinte") + 0.1, A_.boom(0.6), 0.3)]
            + [(T("El enemigo") + 0.25 + k * 0.7, A_.whoosh(0.3), 0.4) for k in range(3)]   # le pasan rozando
            + [(T("Montaron") + 0.2, A_.boom(0.4), 0.25),
               (T("Al mes") + 0.35, A_.pop(260, 180, 0.2), 0.35),            # bandera blanca
               (r - 0.5, A_.riser(0.5), 0.3),
               (r + 0.03, A_.pop(500, 1400, 0.1), 0.55), (r + 0.62, A_.pop(200, 120, 0.12), 0.45)]   # se ilumina / cae el sombrero
            + [(q + k / 2.5, A_.tick(), 0.35) for k in range(5)]                          # picotazos
            + [(T("Porque sí") + 0.4, A_.whoosh(0.25, False), 0.3)])
