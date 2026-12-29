"""Reel T4-04 · «Hace cien años te podía llegar un paquete muy raro» (niños enviados por correo, EE. UU. 1913-1915).
Formato publicado + estilo nuevo: Jager 2D (de empleado de correos, con gorra 3D) y todo lo demás 3D: oficina de 1913,
paquete que se mueve solo, sellos, billete, balanza, tampón, vagón postal en el campo y la niña. Sin stock ni «?»:
el paquete tapa la sorpresa hasta «El paquete era una niña pequeña», y entonces se abre."""
import math
import os

from jager import pose
from jager import audio as A_
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, en_cabeza, escena_factory, flash, hop, lineas_velocidad, polvo_luz, portada_st,
                      punto, sprite, sprite_mov, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "ragtime_inventos"
CLAVES = ["paquete", "1913", "abuela", "correo", "billete", "tren", "sellos", "centavos", "cartero", "vagón", "kilómetros",
          "niña", "prohibió", "1915", "tú"]
ES = os.path.join(F3D, "t4_escenarios")
MOST, SALA, VIA = f"{ES}/correos_a", f"{ES}/correos_b", f"{ES}/via_a"
MESA_Y = 1250          # altura en pantalla del tablero del mostrador (correos_a)


def paquete(ctx, lt, x, y, s, nervio=1.0, nombre="paquete_cerrado"):
    """El paquete que se mueve solo: tiembla, da saltitos y se aplasta al caer."""
    ciclo = (lt * 1.6) % 1
    salto = 38 * s * math.sin(math.pi * win(ciclo, 0.0, 0.25)) * nervio
    apl = 0.5 * math.sin(math.pi * win(ciclo, 0.25, 0.38)) * nervio
    rot = 0.05 * math.sin(lt * 31) * nervio * (ciclo > 0.4)
    sprite(ctx, nombre, x, y - salto, s, rot=rot, aplasta=apl)


def gorra(ctx, jp):
    en_cabeza(ctx, jp, "gorra_a", 0.72, 6)


def balanza(ctx, x, y, s, ang):
    """Balanza: base + brazo que gira por su pivote + platillos colgando siempre verticales. ang > 0: baja el izquierdo."""
    sprite(ctx, "balanza_base", x, y, s)
    px, py = punto("balanza_base", "pivote", x, y, s)
    ax, ay = punto("balanza_brazo", "ancla", 0, 0, 1)            # ancla del brazo = misma que la base (mismo encuadre)
    ix, iy = punto("balanza_base", "izq", x, y, s); dx, dy = ix - px, iy - py
    for sg in (-1, 1):
        ex = px + (dx * sg) * math.cos(ang) - (dy) * math.sin(ang) * sg
        ey = py + (dx * sg) * math.sin(-ang) * -1 + dy
        ey = py + sg * -dx * math.sin(ang)
        ex = px + sg * dx * math.cos(ang)
        gx, gy = punto("balanza_platillo", "gancho", x, y, s)
        sprite(ctx, "balanza_platillo", x + (ex - gx), y + (ey - gy), s)
    ctx.save(); ctx.translate(px, py); ctx.rotate(-ang); ctx.translate(-px, -py)
    sprite(ctx, "balanza_brazo", x, y, s)
    ctx.restore()
    return [(px - dx * math.cos(ang), py + dx * math.sin(ang)), (px + dx * math.cos(ang), py - dx * math.sin(ang))]


def plato(ctx, x, y, s):
    """Posición de apoyo sobre el platillo cuyo gancho está en (x, y)."""
    gx, gy = punto("balanza_platillo", "gancho", 0, 0, s); qx, qy = punto("balanza_platillo", "plato", 0, 0, s)
    return x + (qx - gx), y + (qy - gy)


def sellos(ctx, lt, x, y, s, t0=0.0, n=4):
    """Sellos 3D que se pegan de uno en uno sobre el paquete (cada uno cae y se aplasta)."""
    for k in range(n):
        u = win(lt, t0 + k * 0.35, t0 + k * 0.35 + 0.2)
        if u <= 0:
            continue
        sx = x + (k - n / 2 + 0.5) * 70 * s; sy = y + (k % 2) * 40 * s
        sprite(ctx, "sello_rojo" if k % 2 == 0 else "sello_verde", sx, sy - 200 * (1 - back(u)), 0.42 * s,
               rot=(k - 1.5) * 0.12, aplasta=0.5 * math.sin(math.pi * win(lt, t0 + k * 0.35 + 0.2, t0 + k * 0.35 + 0.3)))


def tampon(ctx, lt, x, y, t0):
    """El tampón baja de golpe y deja la tinta «PROHIBIDO»."""
    u = win(lt, t0, t0 + 0.18)
    yy = y - 520 * (1 - u * u)
    if lt > t0 + 0.18:
        import cairo
        k = back(min(1.0, (lt - t0 - 0.18) / 0.15))
        ctx.save(); ctx.translate(x, y - 40); ctx.rotate(-0.12); ctx.scale(k, k)
        ctx.select_font_face("Inter Display", 0, 1); ctx.set_font_size(110)
        e = ctx.text_extents("PROHIBIDO")
        ctx.set_line_width(12); ctx.set_source_rgba(0.75, 0.08, 0.1, 0.9)
        ctx.rectangle(-e.width / 2 - 30, -e.height / 2 - 30, e.width + 60, e.height + 60); ctx.stroke()
        ctx.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); ctx.show_text("PROHIBIDO")
        ctx.restore()
        yy = y - 520 * ease(win(lt, t0 + 0.4, t0 + 0.7))
    sprite(ctx, "tampon_a", x, yy, 1.5, aplasta=0.5 * math.sin(math.pi * win(lt, t0 + 0.18, t0 + 0.3)))


def escenas(tm):
    S0 = escena_factory(tm)
    S = lambda *a, **k: S0(*a, **{"par_frente": 1.0, **k})      # el mostrador va pegado a lo que hay encima
    T = tm.at
    JM = lambda **k: JR(**{**dict(x=820, ground=1390, scale=2.0), **k})       # Jager tras el mostrador
    return [
        # 0 · «Hace cien años, a la abuela le podía llegar un paquete muy raro.» — el paquete se mueve solo
        S(0.0, "En 1913", MOST,
          cam=lambda self, lt: (lerp(500, 460, ease(lt / 4)), lerp(1000, 1060, ease(lt / 4)), 1.06 + 0.1 * ease(lt / 4)),
          jager=lambda self, lt: (pose("sorpresa" if lt > 1.2 else "reposo", JM(), expr="flipando" if lt > 1.2 else "neutral", look_x=-1)
                                  .copy(hip_lift=hop(lt, 1.2, 40)), ()),
          front=lambda self, ctx, lt, jp: gorra(ctx, jp),
          fg=lambda self, ctx, lt: paquete(ctx, lt, 380, MESA_Y, 0.95, min(1.0, lt / 1.2))),
        # 1 · «En 1913, Estados Unidos abrió la paquetería postal,» — paquetes deslizándose por el mostrador
        S("En 1913", "y hubo", MOST,
          barrido=1,
          cam=lambda self, lt: (lerp(400, 680, ease(lt / 4)), 1020, 1.12),
          jager=lambda self, lt: (pose("presentar", JM(x=560), expr="feliz", look_x=1), ()),
          front=lambda self, ctx, lt, jp: gorra(ctx, jp),
          fg=lambda self, ctx, lt: [sprite_mov(ctx, "paquete_cerrado", (-300 + lt * 420 + k * 330) % 1500 - 200, MESA_Y, 0.55 + 0.1 * (k % 2), 420)
                                    for k in range(4)]),
        # 2 · «y hubo padres que echaron cuentas: sale más barato que el billete de tren.» — la balanza: paquete vs billete
        S("y hubo", "Le pegaban", SALA,
          cam=lambda self, lt: (lerp(580, 520, ease(lt / 4)), 1200, 1.08 + 0.03 * lt),
          jager=lambda self, lt: (pose("contar" if lt < 2.2 else "senalar_izq", JR(x=880, ground=1800, scale=1.8), expr="pensativo" if lt < 2.2 else "chulo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (lambda ang: (lambda ex: (
              sprite(ctx, "billete_a", *plato(ctx, *ex[1], 0.9), 0.8),
              sprite(ctx, "paquete_cerrado", *plato(ctx, *ex[0], 0.9), 0.36)))(balanza(ctx, 500, 1640, 0.9, ang)))
              (0.25 * ease_out(win(lt, 2.2, 2.7)) + 0.04 * math.sin(lt * 6) * (1 - win(lt, 2.2, 2.7)))),
        # 3 · «Le pegaban los sellos encima, cincuenta y tres centavos,» — Jager estampa sellos uno a uno
        S("Le pegaban", "y el cartero", MOST,
          barrido=-1,
          cam=lambda self, lt: (420, lerp(1150, 1100, ease(lt / 3)), lerp(1.35, 1.45, ease(lt / 3))),
          jager=lambda self, lt: (pose("senalar_abajo", JM(x=700), expr="concentrado" if False else "picaro", look_x=-1, look_y=0.6)
                                  .copy(hip_lift=hop((lt * 2.85) % 1, 0.0, 18, 0.2)), ()),
          front=lambda self, ctx, lt, jp: gorra(ctx, jp),
          fg=lambda self, ctx, lt: (paquete(ctx, lt, 400, MESA_Y, 1.1, 0.25), sellos(ctx, lt, 400, MESA_Y - 170, 1.1, 0.2))),
        # 4 · «y el cartero se lo llevaba en el vagón del correo, más de cien kilómetros.» — el vagón cruza el campo
        S("y el cartero", "Pocos casos", VIA,
          cam=lambda self, lt: (lerp(380, 700, lt / 4.4), 1060, 1.1),
          jager=lambda self, lt: (pose("saludo", JL(x=0, ground=0, scale=0.95)
                                       .copy(x=self.vx(lt) + 138, ground=self.vy(lt) - 105), expr="feliz", look_x=-1), ()),
          vx=lambda self, lt: lerp(200, 880, lt / 4.4), vy=lambda self, lt: 1368 - abs(math.sin(lt * 14)) * 4,
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "vagon_a", self.vx(lt), self.vy(lt), 0.62),
                                         sprite(ctx, "paquete_cerrado", self.vx(lt) + 60, self.vy(lt) - 105, 0.22, aplasta=0.2 * math.sin(lt * 9))),
          front=lambda self, ctx, lt, jp: gorra(ctx, jp),
          fg=lambda self, ctx, lt: lineas_velocidad(ctx, lt, 1340, 1600, 5)),
        # 5 · «Pocos casos, pero pasó.» — el paquete, de cerca, se agita más que nunca; Jager arrima la oreja
        S("Pocos casos", "El paquete", MOST,
          cam=lambda self, lt: (430, 1120, 1.4 + 0.08 * lt),
          jager=lambda self, lt: (pose("pensando", JM(x=640), expr="pensativo", look_x=-1, look_y=0.5).copy(torso=-14), ()),
          front=lambda self, ctx, lt, jp: gorra(ctx, jp),
          fg=lambda self, ctx, lt: paquete(ctx, lt * 1.6, 400, MESA_Y, 1.1, 1.3)),
        # 6 · REVELACIÓN «El paquete era una niña pequeña.» — se abre y sale la niña con sus sellos
        S("El paquete", "Correos", MOST,
          cam=lambda self, lt: (lerp(430, 500, ease_out(min(1, lt / 1.2))), 1080, lerp(1.4, 1.1, ease_out(min(1, lt / 1.2)))),
          jager=lambda self, lt: (pose("flipando" if lt > 1.00 else "pensando", JM(x=780), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 1.00, 60)), ()),
          front=lambda self, ctx, lt, jp: gorra(ctx, jp),
          fg=lambda self, ctx, lt: (
              sprite(ctx, "paquete_cerrado" if lt < 1.00 else "paquete_abierto", 400, MESA_Y, 1.0,
                     aplasta=0.6 * math.sin(math.pi * win(lt, 0.95, 1.10))),
              sprite(ctx, "nina_brazos" if int(lt * 3) % 2 == 0 else "nina_pie", 400, MESA_Y - 120 - 160 * back(win(lt, 1.05, 1.40)),
                     0.62, aplasta=-0.4 * math.sin(math.pi * win(lt, 1.05, 1.25))) if lt > 1.05 else None,
              sprite(ctx, "paquete_abierto", 400, MESA_Y, 1.0) if lt > 1.05 else None,
              flash(ctx, lt, 1.03))),
        # 7 · «Correos lo prohibió en 1915.» — ¡tampón de PROHIBIDO!
        S("Correos", "¿A quién", MOST,
          barrido=1,
          cam=lambda self, lt: (lerp(520, 470, ease(lt / 2.8)), 1060, 1.12),
          jager=lambda self, lt: (pose("stop" if lt < 1.0 else "facepalm", JM(x=820), expr="enfadado" if lt < 1.0 else "triste", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: gorra(ctx, jp),
          fg=lambda self, ctx, lt: (sprite(ctx, "nina_pie", 330, MESA_Y + 10, 0.62), sprite(ctx, "paquete_abierto", 540, MESA_Y + 30, 0.75),
                                    tampon(ctx, lt, 560, MESA_Y - 120, 0.75))),
        # 8 · «¿A quién mandarías tú por correo? Comenta.» — Jager se mete en la caja y asoma
        S("¿A quién", "Porque sí", MOST,
          cam=lambda self, lt: (lerp(470, 520, ease(lt / 2.7)), 930, 1.04 + 0.02 * lt),
          jager=lambda self, lt: (pose("saludo", JM(x=470, ground=lerp(1650, 1180, back(win(lt, 0.2, 0.6))), scale=1.6), expr="picaro", look_x=1), ()),
          front=lambda self, ctx, lt, jp: (gorra(ctx, jp), sprite(ctx, "paquete_abierto", 470, MESA_Y + 60, 1.0))),
        # 9 · bucle «Porque sí, aunque no te lo creas:» → el paquete vuelve a moverse
        S("Porque sí", tm.end + 1, MOST,
          barrido=-1,
          cam=lambda self, lt: (lerp(520, 480, ease(lt / 2)), 1020, 1.06),
          jager=lambda self, lt: (pose("pensando", JM(), expr="pensativo", look_x=-1), ()),
          front=lambda self, ctx, lt, jp: gorra(ctx, jp),
          fg=lambda self, ctx, lt: paquete(ctx, lt, 380, MESA_Y, 0.95, ease(win(lt, 0.4, 1.2)))),
    ]


def golpes(tm):
    return [tm.at("cuentas:"), tm.at("El paquete")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En 1913"), portada_st("UN PAQUETE", 300, 150)),
        (0.0, T("En 1913"), portada_st("MUY RARO", 470, 150, YEL, 3, None)),
        (T("En 1913"), T("y hubo"), st("1913", size=190)),
        (T("y hubo"), T("Le pegaban"), st("MÁS BARATO", size=140, col=WHITE, rot=3, bg=(0.15, 0.35, 0.75))),
        (T("Le pegaban"), T("y el cartero"), st("53 CENTAVOS", size=130)),
        (T("y el cartero"), T("Pocos casos"), st("+100 KM", size=170, col=WHITE, rot=-3, bg=RED)),
        (T("Pocos casos"), T("El paquete"), st("PERO PASÓ", size=150)),
        (T("una niña"), T("Correos"), st("¡UNA NIÑA!", size=170)),
        (T("Correos"), T("¿A quién"), st("1915", size=190, col=WHITE, rot=3, bg=RED)),
        (T("¿A quién"), T("Porque sí"), lambda ctx, u: comment_card(ctx, ["¿A QUIÉN MANDARÍAS", "TÚ POR CORREO?"], u)),
        (T("Porque sí"), end, st("UN PAQUETE MUY RARO", size=96, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    r = T("El paquete")
    s3 = T("Le pegaban")
    return ([(0.4 + k * 0.625, A_.tick(), 0.3) for k in range(6)]                                   # el paquete bota
            + [(T("En 1913") + 0.1, A_.whoosh(0.3), 0.3),
               (T("y hubo") + 2.3, A_.coins(3, 0.08), 0.35)]                                       # la balanza se decide
            + [(s3 + 0.4 + k * 0.35, A_.pop(300 + k * 60, 200, 0.06), 0.4) for k in range(4)]        # sellos
            + [(T("y el cartero") + 0.1, A_.boom(0.5), 0.25),
               (T("Pocos casos") + 0.2, A_.riser(1.6), 0.25),
               (T("una niña") - 0.05, A_.pop(500, 1400, 0.1), 0.55),
               (T("Correos") + 0.93, A_.boom(0.3), 0.5),                                             # tampón
               (T("Porque sí") + 0.1, A_.whoosh(0.25, False), 0.3)])
