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
PL["fijo"] = f"{R}/real_fijo"; PL["borroso"] = f"{R}/real_borroso"
PLACAS = os.path.join(os.path.dirname(R), "..", "placas")

# cabeza del pingüino protagonista en cada plano (x, y, escala del gag), medida sobre los renders
CAB = {"01": (800, 818, 1.0), "02": (585, 470, 2.4), "05": (540, 1000, 0.55), "fijo": (690, 500, 1.8)}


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
    if plano == "fijo":                    # placa real congelada: medallas sobre el pecho del pingüino
        if med:
            medallas(ctx, 540, 860, 1.7, u - 0.3)
        return
    if med:
        medallas(ctx, x - 28 * s, y + 157 * s, s, u - 0.3)


def anda_pinguino(lt, x, ground, scale):
    """Jager imitando el andar del pingüino: tieso, aletas pegadas y balanceo lateral."""
    w = math.sin(lt * 9)
    return Pose(x=x + 8 * w, ground=ground, scale=scale, torso=13 * w, head=-6 * w, arm_l_up=-22, arm_l_lo=-6, arm_r_up=22,
                arm_r_lo=6, leg_l_up=-3 + 5 * max(0, w), leg_r_up=3 - 5 * max(0, -w), expr="picaro", hip_lift=6 * abs(w))


TAPAS = {"borroso": (590, 1050, 440, 640), "01": (795, 990, 230, 440), "05": (540, 1000, 150, 320), "06": (495, 640, 240, 360)}


def tapa(ctx, plano, lt, quita=None):
    """«?» que tapa al protagonista hasta la revelación (guion v4: se desvela al final). quita = segundo en que salta."""
    x, y, w, h = TAPAS[plano]
    k = 1.0 if quita is None else 1 - back(min(1.0, max(0.0, (lt - quita) / 0.25)))
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y + (1 - k) * -80); ctx.rotate(0.04 * math.sin(lt * 5)); ctx.scale(k, k)
    from jager.fx import rounded
    rounded(ctx, -w / 2, -h / 2, w, h, 28); ctx.set_source_rgb(*INK); ctx.fill_preserve(); ctx.set_source_rgb(*YEL); ctx.set_line_width(8); ctx.stroke()
    ctx.select_font_face("Inter Display", 0, 1); ctx.set_font_size(min(w, h) * 0.85)
    e = ctx.text_extents("?"); ctx.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); ctx.set_source_rgb(*YEL); ctx.show_text("?")
    ctx.restore()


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
    rev = T("Es un")
    V = lambda f, t=0.0, **k: dict(src=os.path.join(PLACAS, f), t=t, **k)
    JR = lambda **k: Pose(**{**dict(x=840, ground=1800, scale=2.0), **k})          # en las placas reales: Jager abajo a la derecha
    return [
        # 0 · «Hay alguien en un zoo con más rango que tú. Y no es humano.» — placa real congelada y DESENFOCADA + «?»
        S_(0.0, "Lo nombraron", "borroso",
           cam=lambda self, lt: (560, 1000, 1.08 + 0.03 * lt),
           jager=lambda self, lt: (pose("pensando", JR(x=850), expr="pensativo", look_x=-1), ()),
           mid=lambda self, ctx, lt, jp: tapa(ctx, "borroso", lt)),
        # 1 · «Lo nombraron caballero, con una espada de verdad.» (Blender: la espada aguanta el primer plano)
        S_("Lo nombraron", "Cuando la", "04",
           cam=lambda self, lt: (540, 960, 1.0 + 0.06 * lt),
           jager=lambda self, lt: (pose("sorpresa", J(x=lerp(-120, 120, ease_out(win(lt, 0.0, 0.5))), ground=2350, scale=3.4), expr="flipando", look_x=1, look_y=0.3), ())),
        # 2 · «Cuando la Guardia Real noruega lo visita, los soldados se ponen firmes…»
        S_("Cuando la", "y él les", "03",
           cam=lambda self, lt: (lerp(480, 600, ease(lt / 2)), 860, 1.3),
           jager=lambda self, lt: (pose("saludo", J(x=700, ground=1500, scale=1.9), expr="neutral", look_x=-0.3), ())),
        # 3 · «… y él les pasa revista.» — pasillo, protagonista tapado; Jager imita su andar (pista)
        S_("y él les", "Tiene hasta", "05",
           cam=lambda self, lt: (540, 920, 1.3),
           jager=lambda self, lt: (anda_pinguino(lt, 330 + 50 * lt, 1500, 1.9), ()),
           mid=lambda self, ctx, lt, jp: tapa(ctx, "05", lt)),
        # 4 · «Tiene hasta una estatua de bronce.»
        S_("Tiene hasta", "Se llama", "06",
           cam=lambda self, lt: (600, 880 - 50 * ease(lt / 2.5), 1.25),
           jager=lambda self, lt: (pose("mirar_lejos", J(x=330, ground=1470), expr="flipando", look_x=1, look_y=-0.7), ()),
           mid=lambda self, ctx, lt, jp: tapa(ctx, "06", lt)),
        # 5 · «Se llama Sir Nils Olav y es general del ejército de Noruega.»
        S_("Se llama", "y es general", "07",
           cam=lambda self, lt: (560, 950, 1.25),
           jager=lambda self, lt: (pose("saludo", J(x=340, ground=1480, scale=2.2), expr="nervioso", look_x=0.4), ())),
        # 5b · «y es general del ejército de Noruega.» — la silueta desenfocada con la «?»… y la boina le cae encima
        S_("y es general", "Y tiene", "borroso",
           cam=lambda self, lt: (580, 900, 1.15 + 0.04 * lt),
           jager=lambda self, lt: (pose("saludo", JR(x=860), expr="nervioso", look_x=-1), ()),
           mid=lambda self, ctx, lt, jp: (tapa(ctx, "borroso", lt), boina(ctx, 600, 735, 2.2, win(lt, 0.1, 0.45)))),
        # 6 · (pausa) «Y tiene plumas.» — vídeo real: una cría de pingüino rey, toda pelusa, aleteando (gag)
        S_("Y tiene", "Es un", "borroso", video=V("pinguino_px115177.mp4", 1.0),
           cam=lambda self, lt: (540, 1050, 1.1),
           jager=lambda self, lt: (pose("sorpresa", JR(x=870), expr="sorprendido", look_x=-1), ())),
        # 7 · REVELACIÓN «Es un pingüino.» — placa real congelada y NÍTIDA: le cae la boina y le salen las medallas
        S_("Es un", "Comenta.", "fijo",
           cam=lambda self, lt: (600, 900, 1.0 + 0.04 * lt),
           jager=lambda self, lt: (pose("flipando", JR(), expr="flipando", look_x=-1, look_y=-0.5).copy(hip_lift=hop(lt, 0.0, 50)), ()),
           mid=lambda self, ctx, lt, jp: general(ctx, "fijo", win(lt, 0.05, 0.4))),
        # 8 · «Comenta.» — vídeo real de la colonia
        S_("Comenta.", "Así que", "borroso", video=V("pinguino_px114415.mp4", 2.0),
           cam=lambda self, lt: (540, 1000, 1.05),
           jager=lambda self, lt: (pose("senalar", JR(x=860), expr="feliz", look_x=-1), ())),
        # 9 · bucle «Así que la próxima vez que vayas al zoo, recuerda:» → vuelve el desenfoque y la «?»
        S_("Así que", tm.end + 1, "borroso",
           cam=lambda self, lt: (560, 1000, 1.08),
           jager=lambda self, lt: (pose("pensando", JR(x=850), expr="pensativo", look_x=-1), ()),
           mid=lambda self, ctx, lt, jp: tapa(ctx, "borroso", lt)),
    ]


def golpes(tm):
    return [tm.at("Se llama"), tm.at("Es un")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("Lo nombraron"), lambda ctx, u: sticker(ctx, "MÁS RANGO", 540, 300, u + 1, 150, WHITE, -3, RED)),   # fotograma 1 = portada
        (0.0, T("Lo nombraron"), lambda ctx, u: sticker(ctx, "QUE TÚ", 540, 470, u + 1, 150, YEL, 3)),
        (T("Lo nombraron"), T("Cuando la"), st("CABALLERO", 540, 320, 150, YEL, -3)),
        (T("Cuando la"), T("y él les"), st("GUARDIA REAL", 540, 320, 120, WHITE, 3, (0.15, 0.35, 0.75))),
        (T("y él les"), T("Tiene hasta"), st("PASA REVISTA", 540, 320, 130, YEL, -3)),
        (T("Tiene hasta"), T("Se llama"), st("SU ESTATUA", 540, 320, 140, WHITE, 3, RED)),
        (T("Se llama"), T("Y tiene"), st("GENERAL", 540, 320, 170, YEL, -3)),
        (T("Y tiene"), T("Es un"), st("¿PLUMAS?", 540, 320, 160, WHITE, 3, RED)),
        (T("Es un"), T("Comenta."), st("¡ES UN PINGÜINO!", 540, 320, 104, YEL, -3)),
        (T("Comenta."), T("Así que"), lambda ctx, u: comment_card(ctx, ["¿QUÉ RANGO LE DARÍAS", "A TU MASCOTA?"], u)),
        (T("Así que"), end, st("MÁS RANGO QUE TÚ", 540, 320, 104, WHITE, -3, RED)),
    ]


def sfx(tm):                       # cada efecto distinto y ligado a lo que pasa en pantalla
    T = tm.at
    r = T("Es un")
    return ([(T("Lo nombraron") + 0.2, A_.clink(3200, 0.5), 0.45),                                    # brillo de la espada
             (T("Cuando la") + 0.1, A_.boom(0.5), 0.35)]                                              # la Guardia
            + [(T("y él les") + 0.15 + k * 0.34, A_.tick(), 0.3) for k in range(4)]                  # pasitos
            + [(T("Y tiene") - 0.5, A_.riser(0.5), 0.3),                                             # tensión antes de desvelar
               (r + 0.05, A_.pop(500, 1400, 0.1), 0.55), (r + 0.25, A_.coins(3, 0.08), 0.3),         # salta la «?»
               (T("Así que") + 0.6, A_.whoosh(0.25, False), 0.3)])
