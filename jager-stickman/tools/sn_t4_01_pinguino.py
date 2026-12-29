"""Reel T4-01 · «Hay alguien en un zoo con más rango que tú» (Sir Nils Olav). Formato publicado (karaoke, rótulos,
remate con golpe, bucle) + estilo nuevo: Jager 2D animado y TODO lo demás 3D (Blender): recinto, Guardia Real, espada,
pasillo, pedestal y garita son renders; el pingüino, su estatua, la boina, las medallas y las plumas son sprites 3D con
alfa con los que Jager interactúa. Sin stock y sin «?»: el pingüino va a contraluz (silueta) hasta «Es un pingüino.»"""
import math
import os

from jager import Pose, pose
from jager import audio as A_
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, cima, escena_factory, flash, hop, polvo_luz, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "marcha_romana"
CLAVES = ["pingüino", "rango", "nils", "olav", "general", "noruega", "caballero", "espada", "guardia",
          "revista", "firmes", "estatua", "bronce", "plumas", "tú", "humano"]
P = os.path.join(F3D, "t4_01_pinguino")
REC, ESPADA, GUARDIA, PASILLO, PEDESTAL, GARITA = (f"{P}/01_recinto_vacio", f"{P}/04", f"{P}/03", f"{P}/05v", f"{P}/06v", f"{P}/07")


def pingu(ctx, lt, x, y, s, sil=0.0, anda=False, flip=False, nombre="pinguino_pie", alpha=1.0):
    """El pingüino: andares de pingüino (balanceo lateral y saltito) o respirando quieto."""
    if anda:
        w = math.sin(lt * 10)
        sprite(ctx, nombre, x, y - abs(w) * 10 * s, s, flip, sil, alpha, rot=0.11 * w)
    else:
        b = math.sin(lt * 2.4)
        sprite(ctx, nombre, x, y, s, flip, sil, alpha, aplasta=0.03 * b)


def boina(ctx, nombre, x, y, s, flip, u, aplasta=0.0):
    """La boina 3D cae sobre la cabeza del sprite (u 0→1) con rebote."""
    if u <= 0:
        return
    hx, hy = cima(nombre, x, y, s, flip)
    sprite(ctx, "boina_a", hx + 6 * s, hy + 52 * s - 420 * s * (1 - back(min(1.0, u))), 0.62 * s / 0.6, flip, aplasta=aplasta)


def medallas(ctx, nombre, x, y, s, flip, u):
    if u <= 0:
        return
    hx, hy = cima(nombre, x, y, s, flip)
    k = back(min(1.0, u))
    sprite(ctx, "medalla_a", hx + (55 if not flip else -55) * s, hy + 470 * s, 0.45 * s * k / 0.6)


def plumas(ctx, lt, x, y, n=7):
    """Plumón que se suelta y cae girando."""
    for k in range(n):
        f = (lt * 0.7 + k / n) % 1
        px = x + 160 * math.sin(k * 2.1 + f * 3) + (k - n / 2) * 30; py = y - 120 + f * 520
        sprite(ctx, "pluma_a", px, py, 0.9, k % 2 == 0, alpha=1 - f, rot=math.sin(lt * 3 + k) * 1.2)


def brillo_espada(ctx, lt, t0=0.3, d=0.8):
    """Destello que recorre la hoja de la espada."""
    u = win(lt, t0, t0 + d)
    if not 0 < u < 1:
        return
    x = lerp(300, 1150, u); y = lerp(1330, 930, u)
    import cairo
    g = cairo.RadialGradient(x, y, 0, x, y, 160)
    g.add_color_stop_rgba(0, 1, 1, 0.95, 0.9 * math.sin(math.pi * u)); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.set_source(g); ctx.arc(x, y, 160, 0, 7); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.set_source_rgba(1, 1, 1, 0.9 * math.sin(math.pi * u))
    for a in (0, math.pi / 2):
        ctx.save(); ctx.rotate(a + lt); ctx.scale(1, 0.08); ctx.arc(0, 0, 90, 0, 7); ctx.fill(); ctx.restore()
    ctx.restore()


def anda_jager(lt, x, ground, scale):
    """Jager imitando el andar del pingüino: tieso, brazos pegados y balanceo lateral."""
    w = math.sin(lt * 10)
    return Pose(x=x + 8 * w, ground=ground, scale=scale, torso=13 * w, head=-6 * w, arm_l_up=-22, arm_l_lo=-6, arm_r_up=22,
                arm_r_lo=6, leg_l_up=-3 + 5 * max(0, w), leg_r_up=3 - 5 * max(0, -w), expr="picaro", hip_lift=6 * abs(w))


# posición del pingüino protagonista en el recinto (pies), escala del sprite
PX, PY, PS = 430, 1640, 1.0


def escenas(tm):
    S = escena_factory(tm)
    return [
        # 0 · «Hay alguien en un zoo con más rango que tú. Y no es humano.» — llega andando, a contraluz
        S(0.0, "Lo nombraron", REC,
          cam=lambda self, lt: (lerp(620, 500, ease(lt / 4)), 1000, 1.04 + 0.08 * ease(lt / 4)),
          jager=lambda self, lt: (pose("senalar_izq" if lt > 2.6 else "pensando", JR(x=860), expr="nervioso" if lt > 2.6 else "pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: pingu(ctx, lt, lerp(-120, PX, ease_out(min(1, lt / 2.6))), PY, PS, 1.0, anda=lt < 2.6),
          fg=lambda self, ctx, lt: polvo_luz(ctx, lt, 22, (1, 1, 1))),
        # 1 · «Lo nombraron caballero, con una espada de verdad.» — Jager toca la espada y brilla
        S("Lo nombraron", "Cuando la", ESPADA,
          barrido=1,
          cam=lambda self, lt: (lerp(470, 620, ease(lt / 3)), lerp(1050, 950, ease(lt / 3)), 1.08 + 0.04 * lt),
          jager=lambda self, lt: (pose("senalar" if lt < 1.6 else "flipando", JL(x=360, ground=1800, scale=2.1), expr="flipando", look_x=1)
                                  .copy(hip_lift=hop(lt, 1.55, 40)), ()),
          fg=lambda self, ctx, lt: brillo_espada(ctx, lt, 1.5, 0.9)),
        # 2 · «Cuando la Guardia Real noruega lo visita, los soldados se ponen firmes…» — Jager se cuadra con ellos
        S("Cuando la", "y él les", GUARDIA,
          barrido=-1,
          cam=lambda self, lt: (lerp(420, 640, ease(lt / 4.4)), 920, 1.22 + 0.04 * ease(lt / 4.4)),
          jager=lambda self, lt: (pose("saludo" if lt > 3.4 else "reposo", JR(x=800, ground=1820, scale=2.0),
                                       expr="serio" if lt > 3.4 else "neutral", look_x=-0.4).copy(hip_lift=hop(lt, 3.3, 45, 0.25)), ())),
        # 3 · «… y él les pasa revista.» — por el pasillo viene la silueta andando; Jager le imita el andar
        S("y él les", "Tiene hasta", PASILLO,
          cam=lambda self, lt: (540, lerp(900, 980, ease(lt / 2)), 1.18 + 0.06 * lt),
          jager=lambda self, lt: (anda_jager(lt, lerp(760, 820, lt / 2), 1790, 1.9), ()),
          mid=lambda self, ctx, lt, jp: pingu(ctx, lt, 520, lerp(1330, 1520, lt / 2), lerp(0.42, 0.7, lt / 2), 1.0, anda=True)),
        # 4 · «Tiene hasta una estatua de bronce.» — la estatua, también a contraluz; la cámara sube por el pedestal
        S("Tiene hasta", "Se llama", PEDESTAL,
          barrido=1,
          cam=lambda self, lt: (560, lerp(1200, 960, ease(lt / 2)), lerp(1.25, 1.02, ease(lt / 2))),
          jager=lambda self, lt: (pose("mirar_lejos", JL(x=300, ground=1800, scale=2.0), expr="flipando", look_x=1, look_y=-0.7), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "pinguino_bronce", self.ped[0], self.ped[1], self.ped[2], False, 0.92),
          ped=(512, 800, 0.6)),
        # 5 · «Se llama Sir Nils Olav» — Jager, de centinela ante la garita, se cuadra
        S("Se llama", "y es general", GARITA,
          cam=lambda self, lt: (lerp(520, 600, ease(lt / 2)), 1000, lerp(1.04, 1.16, ease(lt / 2))),
          jager=lambda self, lt: (pose("saludo", JL(x=330, ground=1720, scale=2.0), expr="serio", look_x=0.4).copy(hip_lift=hop(lt, 0.05, 50, 0.25)), ())),
        # 6 · «y es general del ejército de Noruega.» — la silueta de cerca… y le cae la boina 3D y las medallas
        S("y es general", "Y tiene", REC,
          barrido=-1,
          cam=lambda self, lt: (lerp(480, 440, ease(lt / 2.4)), 1000, 1.2 + 0.05 * lt),
          jager=lambda self, lt: (pose("saludo", JR(x=860), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (pingu(ctx, lt, PX, PY + 120, 1.25, 1.0),
                                         boina(ctx, "pinguino_pie", PX, PY + 120, 1.25, False, win(lt, 0.15, 0.5),
                                               0.6 * math.sin(math.pi * win(lt, 0.5, 0.7))),
                                         medallas(ctx, "pinguino_pie", PX, PY + 120, 1.25, False, win(lt, 0.9, 1.3)))),
        # 7 · «Y tiene plumas.» — se sacude y suelta plumón; Jager da un respingo
        S("Y tiene", "Es un", REC,
          cam=lambda self, lt: (440 + 10 * math.sin(lt * 40) * win(lt, 0.3, 0.6) * (1 - win(lt, 0.8, 1.0)), 960, 1.32),
          jager=lambda self, lt: (pose("sorpresa" if lt < 0.7 else "encogerse", JR(x=880), expr="sorprendido", look_x=-1).copy(hip_lift=hop(lt, 0.7, 30)), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "pinguino_pie", PX, PY + 160, 1.4, False, 1.0, rot=0.08 * math.sin(lt * 38) * win(lt, 0.2, 0.4)),
                                         boina(ctx, "pinguino_pie", PX, PY + 160, 1.4, False, 1.0),
                                         medallas(ctx, "pinguino_pie", PX, PY + 160, 1.4, False, 1.0)),
          fg=lambda self, ctx, lt: plumas(ctx, lt, PX, 900)),
        # 8 · REVELACIÓN «Es un pingüino.» — se ilumina, aletea y lleva boina y medallas
        S("Es un", "¿Qué rango", REC,
          cam=lambda self, lt: (lerp(440, 520, ease_out(min(1, lt / 1.3))), 980, lerp(1.4, 1.08, ease_out(min(1, lt / 1.3)))),
          jager=lambda self, lt: (pose("flipando", JR(x=870), expr="flipando", look_x=-1, look_y=-0.4).copy(hip_lift=hop(lt, 0.0, 55)), ()),
          mid=lambda self, ctx, lt, jp: (
              (lambda nm: (pingu(ctx, lt, PX, PY + 100, 1.2, 1 - ease(win(lt, 0.0, 0.3)), nombre=nm),
                           boina(ctx, nm, PX, PY + 100, 1.2, False, 1.0),
                           medallas(ctx, nm, PX, PY + 100, 1.2, False, 1.0)))
              ("pinguino_aletea" if 0.35 < lt and int(lt * 7) % 2 == 0 else "pinguino_frente")),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.0)),
        # 9 · «¿Qué rango le darías a tu mascota? Comenta.» — el general le pasa revista a Jager, que se cuadra
        S("¿Qué rango", "Así que", REC,
          cam=lambda self, lt: (lerp(500, 600, ease(lt / 2.8)), 1000, 1.12),
          jager=lambda self, lt: (pose("saludo", JR(x=840), expr="serio" if lt < 1.8 else "feliz", look_x=-1).copy(hip_lift=hop(lt, 0.2, 40, 0.25)), ()),
          mid=lambda self, ctx, lt, jp: (lambda x: (pingu(ctx, lt, x, PY + 60, 1.0, 0.0, anda=lt < 2.2),
                                                    boina(ctx, "pinguino_pie", x, PY + 60, 1.0, False, 1.0),
                                                    medallas(ctx, "pinguino_pie", x, PY + 60, 1.0, False, 1.0)))(lerp(300, 600, ease(min(1, lt / 2.2))))),
        # 10 · bucle «Así que la próxima vez que vayas al zoo, recuerda:» → vuelve la silueta
        S("Así que", tm.end + 1, REC,
          barrido=1,
          cam=lambda self, lt: (lerp(560, 620, ease(lt / 3)), 1000, 1.04 + 0.03 * lt),
          jager=lambda self, lt: (pose("pensando", JR(x=860), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: pingu(ctx, lt, lerp(PX, -150, ease(win(lt, 1.6, 3.4))), PY, PS, ease(win(lt, 0.0, 0.5)), anda=lt > 1.6, flip=True),
          fg=lambda self, ctx, lt: polvo_luz(ctx, lt, 22, (1, 1, 1))),
    ]


def golpes(tm):
    return [tm.at("Se llama"), tm.at("Es un")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("Lo nombraron"), portada_st("MÁS RANGO", 300, 150)),
        (0.0, T("Lo nombraron"), portada_st("QUE TÚ", 470, 150, YEL, 3, None)),
        (T("Lo nombraron"), T("Cuando la"), st("CABALLERO", size=150)),
        (T("Cuando la"), T("y él les"), st("GUARDIA REAL", size=120, col=WHITE, rot=3, bg=(0.15, 0.35, 0.75))),
        (T("y él les"), T("Tiene hasta"), st("PASA REVISTA", size=130)),
        (T("Tiene hasta"), T("Se llama"), st("SU ESTATUA", y=1480, size=140, col=WHITE, rot=3, bg=RED)),
        (T("Se llama"), T("Y tiene"), st("GENERAL", size=170)),
        (T("Y tiene"), T("Es un"), st("¿PLUMAS?", size=160, col=WHITE, rot=3, bg=RED)),
        (T("Es un"), T("¿Qué rango"), st("¡ES UN PINGÜINO!", size=104)),
        (T("¿Qué rango"), T("Así que"), lambda ctx, u: comment_card(ctx, ["¿QUÉ RANGO LE DARÍAS", "A TU MASCOTA?"], u)),
        (T("Así que"), end, st("MÁS RANGO QUE TÚ", size=104, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    r = T("Es un")
    g = T("y es general")
    return ([(T("Lo nombraron") + 1.55, A_.clink(3200, 0.5), 0.45),                                  # Jager toca la espada
             (T("Cuando la") + 3.3, A_.boom(0.4), 0.35)]                                             # taconazo de firmes
            + [(T("y él les") + 0.1 + k * 0.32, A_.tick(), 0.3) for k in range(6)]                  # pasitos
            + [(g + 0.5, A_.pop(220, 140, 0.12), 0.45), (g + 0.95, A_.coins(3, 0.08), 0.3),          # boina / medallas
               (T("Y tiene") + 0.25, A_.whoosh(0.3), 0.3),                                           # sacudida
               (r - 0.45, A_.riser(0.45), 0.3),
               (r + 0.03, A_.pop(500, 1400, 0.1), 0.55),
               (T("¿Qué rango") + 0.2, A_.boom(0.3), 0.25),
               (T("Así que") + 0.1, A_.whoosh(0.25, False), 0.3)])
