"""Reel T4-01 · «Este pingüino tiene más rango que tú» (Sir Nils Olav). D-087: fondos y contenido realistas (Blender,
fondos3d/t4_01_pinguino/<plano>/fondo.png + frente.png) y Jager 2D tal cual. Los gags (boina, medallas, rótulos) se
dibujan en 2D ENCIMA del pingüino real. Aquí las coordenadas son de pantalla (1080×1920): pies de Jager en y≈1560-1620,
subtítulos en 1150-1350 libres, rótulos arriba (250-500)."""
import math
import os

from jager import Pose, pose
from jager import audio as S
from jager import audio as A_
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, VScene, YEL, comment_card, sticker

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None                       # tanda nueva: no hay «parte 1»
MUSIC = "marcha_romana"
CLAVES = ["pingüino", "rango", "nils", "olav", "edimburgo", "general", "noruega", "caballero", "espada", "guardia",
          "revista", "tropas", "firme", "estatua", "bronce", "tú", "no"]
WHITE = (1, 1, 1)
INK = (0.06, 0.06, 0.07)
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fondos3d", "t4_01_pinguino")
PL = {k: f"{R}/{k}" for k in ("02", "03", "04", "05", "06", "07")}
PL["01"] = f"{R}/01_recinto"

# cabeza del pingüino protagonista en cada plano (x, y, escala del gag), medida sobre los renders
CAB = {"01": (800, 818, 1.0), "02": (560, 560, 2.6), "05": (540, 1000, 0.55)}


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def _rell(ctx, col, lw=5):
    ctx.set_source_rgb(*col); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()


def boina(ctx, x, y, s, u=1.0):
    """Boina roja de general, dibujada en 2D sobre la cabeza real; cae desde arriba con rebote."""
    k = back(min(1.0, max(0.0, u)))
    ctx.save(); ctx.translate(x, y - 260 * s * (1 - k)); ctx.scale(s, s); ctx.rotate(-0.12)
    ctx.move_to(-62, 4); ctx.curve_to(-70, -58, 70, -62, 66, 2); ctx.close_path(); _rell(ctx, (0.75, 0.1, 0.12))
    ctx.arc(-30, -24, 11, 0, 7); _rell(ctx, YEL, 4)
    ctx.restore()


def medallas(ctx, x, y, s, u=1.0):
    for k, c in enumerate([(0.9, 0.2, 0.2), (0.2, 0.4, 0.9), YEL]):
        uu = back(min(1.0, max(0.0, u * 3 - k)))
        if uu <= 0:
            continue
        ctx.save(); ctx.translate(x + (k - 1) * 26 * s, y); ctx.scale(s * uu, s * uu)
        ctx.rectangle(-9, 0, 18, 24); _rell(ctx, c, 3); ctx.arc(0, 37, 11, 0, 7); _rell(ctx, YEL, 3); ctx.restore()


def general(ctx, plano, u=1.0, med=True):
    x, y, s = CAB[plano]
    boina(ctx, x, y, s, u)
    if med:
        medallas(ctx, x - 28 * s, y + 157 * s, s, u - 0.3)


def anda_pinguino(lt, x, ground, scale):
    """Jager imitando el andar del pingüino: tieso, aletas pegadas y balanceo lateral."""
    w = math.sin(lt * 9)
    return Pose(x=x + 8 * w, ground=ground, scale=scale, torso=13 * w, head=-6 * w, arm_l_up=-22, arm_l_lo=-6, arm_r_up=22,
                arm_r_lo=6, leg_l_up=-3 + 5 * max(0, w), leg_r_up=3 - 5 * max(0, -w), expr="picaro", hip_lift=6 * abs(w))


def escenas(tm):
    T = tm.at

    def S_(a, b, capas, **kw):
        class E(VScene):
            t0, t1 = (T(a) if isinstance(a, str) else a), (T(b) if isinstance(b, str) else b)
        E.capas = PL[capas]
        for k, v in kw.items():
            setattr(E, k, v)
        return E()

    J = lambda **k: Pose(**{**dict(x=330, ground=1600, scale=2.1), **k})
    return [
        # 0 · «Este pingüino tiene más rango que tú.» — el recinto; Jager señala al pingüino real (ya con la boina: fotograma 1 = portada)
        S_(0.0, "Se llama", "01",
           cam=lambda self, lt: (700, 800, 1.3 + 0.02 * lt),
           jager=lambda self, lt: (pose("senalar", J(x=430, ground=1450), expr="nervioso", look_x=1), ()),
           mid=lambda self, ctx, lt, jp: general(ctx, "01", 1.0)),
        # 1 · «Se llama Sir Nils Olav, vive en el zoo de Edimburgo» — contrapicado: el pingüino domina; Jager pequeño y tímido
        S_("Se llama", "y es general", "02",
           cam=lambda self, lt: (540, 900, 1.0 + 0.05 * lt),
           jager=lambda self, lt: (pose("saludo", J(x=200, ground=1700, scale=1.6), expr="nervioso", look_x=1, look_y=-0.6), ())),
        # 2 · «y es general del ejército de Noruega. Sí, general.» — la boina cae sobre el pingüino real; golpe en «Sí, general»
        S_("y es general", "Lo nombraron", "01",
           cam=lambda self, lt: (720, 820, 1.45),
           jager=lambda self, lt: (pose("flipando", J(x=520, ground=1440), expr="flipando", look_x=1).copy(hip_lift=hop(lt, 1.2, 50)), ()),
           mid=lambda self, ctx, lt, jp: general(ctx, "01", win(lt, 0.15, 0.55))),
        # 3 · «Lo nombraron caballero con una espada de verdad,» — detalle de la espada; Jager asoma enorme por el borde
        S_("Lo nombraron", "y cada vez", "04",
           cam=lambda self, lt: (540, 960, 1.0 + 0.06 * lt),
           jager=lambda self, lt: (pose("sorpresa", J(x=lerp(-120, 120, ease_out(win(lt, 0.0, 0.5))), ground=2350, scale=3.4), expr="flipando", look_x=1, look_y=0.3), ())),
        # 4 · «y cada vez que la Guardia Real visita el zoo,» — patio de armas; Jager se cuadra delante de la fila
        S_("y cada vez", "él pasa", "03",
           cam=lambda self, lt: (lerp(480, 600, ease(lt / 2)), 860, 1.3),
           jager=lambda self, lt: (pose("saludo", J(x=700, ground=1500, scale=1.9), expr="neutral", look_x=-0.3), ())),
        # 5 · «él pasa revista a las tropas.» — pasillo entre las filas: el pingüino real avanza hacia cámara
        S_("él pasa", "La Guardia Real, firme", "05",
           cam=lambda self, lt: (540, 900, 1.25 + 0.08 * lt),
           jager=lambda self, lt: (pose("saludo", J(x=270, ground=1520, scale=1.7), expr="nervioso", look_x=1), ()),
           mid=lambda self, ctx, lt, jp: general(ctx, "05", 1.0)),
        # 6 · «La Guardia Real, firme… mientras un pingüino la inspecciona andando así.» — Jager imita el andar del pingüino
        S_("La Guardia Real, firme", "Y en el zoo", "05",
           cam=lambda self, lt: (540, 920, 1.35),
           jager=lambda self, lt: (anda_pinguino(lt, 360 + 50 * lt, 1500, 1.9), ()),
           mid=lambda self, ctx, lt, jp: general(ctx, "05", 1.0)),
        # 7 · «Y en el zoo tiene una estatua de bronce en su honor.» — la estatua; Jager la mira de abajo arriba
        S_("Y en el zoo", "Tú no.", "06",
           cam=lambda self, lt: (600, 880 - 50 * ease(lt / 2.5), 1.25),
           jager=lambda self, lt: (pose("mirar_lejos", J(x=330, ground=1470), expr="flipando", look_x=1, look_y=-0.7), ())),
        # 8 · REMATE «Tú no.» — garita vacía; Jager señala a cámara, punch-in y golpe
        S_("Tú no.", "Porque este", "07",
           cam=lambda self, lt: (560, 950, 1.25),
           jager=lambda self, lt: (pose("senalar", J(x=340, ground=1480, scale=2.2), expr="picaro", look_x=0).copy(hip_lift=hop(lt, 0.0, 30)), ())),
        # 9 · bucle: «Porque este pingüino tiene más rango que tú.» = plano 01 (el 08 de la lista)
        S_("Porque este", tm.end + 1, "01",
           cam=lambda self, lt: (700, 800, 1.3 + 0.02 * lt),
           jager=lambda self, lt: (pose("senalar", J(x=430, ground=1450), expr="nervioso", look_x=1), ()),
           mid=lambda self, ctx, lt, jp: general(ctx, "01", 1.0)),
    ]


def golpes(tm):
    return [tm.at("Sí,"), tm.at("Tú no.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("Se llama"), lambda ctx, u: sticker(ctx, "MÁS RANGO", 540, 300, u + 1, 150, WHITE, -3, RED)),   # fotograma 1 = portada
        (0.0, T("Se llama"), lambda ctx, u: sticker(ctx, "QUE TÚ", 540, 470, u + 1, 150, YEL, 3)),
        (T("Se llama"), T("y es general"), st("SIR NILS OLAV", 540, 320, 110, WHITE, -3, (0.15, 0.35, 0.75))),
        (T("y es general"), T("Sí,"), st("GENERAL", 540, 320, 170, YEL, -3)),
        (T("Sí,"), T("Lo nombraron"), st("¡GENERAL!", 540, 320, 170, WHITE, 3, RED)),
        (T("Lo nombraron"), T("y cada vez"), st("CABALLERO", 540, 320, 150, YEL, -3)),
        (T("y cada vez"), T("él pasa"), st("GUARDIA REAL", 540, 320, 120, WHITE, 3, (0.15, 0.35, 0.75))),
        (T("él pasa"), T("La Guardia Real, firme"), st("PASA REVISTA", 540, 320, 130, YEL, -3)),
        (T("La Guardia Real, firme"), T("Y en el zoo"), st("ANDANDO ASÍ", 540, 320, 130, WHITE, 3, RED)),
        (T("Y en el zoo"), T("Tú no."), st("ESTATUA DE BRONCE", 540, 320, 96, YEL, -3)),
        (T("Tú no."), T("Porque este"), st("TÚ NO.", 540, 320, 190, WHITE, 3, RED)),
        (T("Porque este"), end, lambda ctx, u: comment_card(ctx, ["¿QUÉ RANGO TENDRÍA", "TU MASCOTA?"], u)),
    ]


def sfx(tm):                       # cada efecto distinto y ligado a lo que pasa en pantalla
    T = tm.at
    g = T("La Guardia Real, firme")
    return ([(T("y es general") + 0.3, A_.whoosh(0.35, False), 0.35), (T("y es general") + 0.55, A_.pop(900, 400, 0.12), 0.5),   # cae la boina
             (T("y es general") + 0.9, A_.coins(3, 0.09), 0.35),                                                              # medallas
             (T("Lo nombraron") + 0.2, A_.clink(3200, 0.5), 0.45),                                                            # brillo de la espada
             (T("y cada vez") + 0.1, A_.boom(0.5), 0.35)]                                                                     # la Guardia
            + [(g + 0.3 + k * 0.34, A_.tick(), 0.3) for k in range(5)]                                                     # pasitos de pingüino
            + [(T("Y en el zoo") - 0.4, A_.riser(0.4), 0.25)])
