"""Reel T3-10 · «Su dueña come niños» (Grýla). PARTE 2 de n01 (El Gato de Navidad). Serie «LO QUE NO TE CONTARON».
Estilo 2D mejorado (guiones/REELS_T3_propuesta.md): fotograma 1 = el dato en grande + Jager con la emoción;
un cambio cada 1-1,5 s; remate con pausa, punch-in y golpe; parallax; bucle; los niños nunca sufren (solo se ven sus manitas
saludando desde el saco, como gag)."""
import math

from jager import Pose, pose, world_joints, reach, walk
from jager import audio as S
from jager import fondos as F
from jager import props as P
from jager.extras import draw_extra
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, VScene, YEL, comment_card, sticker

T3 = True
FORMATO = "palabra"
MUSIC = "vals_oscuro"
CLAVES = ["gato", "peor", "dueña", "grýla", "ogresa", "niños", "saco", "guiso", "trece", "hijos", "salchichas",
          "cucharas", "1746", "ley", "prohibir"]
WHITE = (1, 1, 1)
J = Pose(x=1000, ground=900, scale=2.1)


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def saco(ctx, x, y, lt, s=1.0, manos=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, 120); ctx.curve_to(-130, 40, -100, -70, -30, -90); ctx.line_to(30, -90); ctx.curve_to(100, -70, 130, 40, 70, 120); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.40, 0.25); ctx.fill_preserve(); ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(6); ctx.stroke()
    if manos:                                       # tres manitas que saludan (gag, nadie sufre)
        for k in range(3):
            hx, hy = -40 + k * 40, -100 + math.sin(lt * 8 + k * 2) * 10
            ctx.arc(hx, hy, 15, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def montes(ctx, lt):                                # capa lejana (parallax 0.4): montañas nevadas
    F._mountains(ctx, 760, [(0, 520), (300, 380), (620, 470), (980, 330), (1320, 450), (1650, 360), (1920, 480)], (0.18, 0.22, 0.36))


def copos(ctx, lt):                                 # capa cercana (parallax 1.5): copos grandes desenfocados
    for k in range(14):
        x = (k * 263 + lt * 40) % 2200 - 140; y = (k * 177 + lt * 120) % 1200 - 60
        ctx.arc(x, y, 9 + (k % 3) * 5, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()


def escenas(tm):
    T = tm.at

    def S_(a, b, **kw):
        class E(VScene):
            t0, t1 = (T(a) if isinstance(a, str) else a), (T(b) if isinstance(b, str) else b)
        for k, v in kw.items():
            setattr(E, k, v)
        return E()

    gato = lambda self, ctx, lt: F.islandia(ctx, 3 + lt, cat_rise=1.0, cat_eyes=1.0, cat_scale=1.1, cat_look=-0.2)
    return [
        # 0 · «El gato no es lo peor.» — el gato enorme y Jager señalando a otra cosa
        S_(0.0, "El Gato de",
           cam=lambda self, lt: (1150, 540, 1.05 + 0.04 * lt),
           jager=lambda self, lt: (pose("senalar_izq", J.copy(x=1040), expr="asustado", look_x=-0.8), ()),
           bg=gato, cerca=[(1.5, copos)]),
        # 1 · «El Gato de Navidad tiene dueña:»
        S_("El Gato de", "Grýla,",
           cam=lambda self, lt: (1300, 520, 1.2),
           jager=lambda self, lt: (pose("pensando", J.copy(x=1120, scale=1.6), expr="pensativo", look_x=1), ()),
           bg=lambda self, ctx, lt: (gato(self, ctx, lt), None),
           mid=lambda self, ctx, lt, jp: (ctx.arc(1310, 610, 70, 0.2, math.pi - 0.2), ctx.set_source_rgb(0.85, 0.15, 0.15), ctx.set_line_width(16), ctx.stroke(),
                                         ctx.arc(1310, 690, 28, 0, 7), ctx.set_source_rgb(0.98, 0.8, 0.25), ctx.fill())),
        # 2 · «Grýla, una ogresa que baja de las montañas»
        S_("Grýla,", "a por",
           cam=lambda self, lt: (lerp(760, 900, ease(lt / 2)), 520, 1.05),
           jager=lambda self, lt: (pose("miedo", J.copy(x=1080, scale=1.7), expr="gritando", look_x=-1).copy(hip_lift=hop(lt, 0.5, 40)), ()),
           lejos=[(0.4, montes)],
           bg=lambda self, ctx, lt: F.islandia(ctx, lt, 0, 0),
           mid=lambda self, ctx, lt, jp: draw_extra(ctx, walk(Pose(x=lerp(560, 780, ease(lt / 2.2)), ground=900, scale=2.3, facing=1, expr="enfadado"), lt * 2.2, 1), "ogresa"),
           sfx=lambda self: [(0.2, S.boom(0.6), 0.5), (0.9, S.boom(0.6), 0.5)]),
        # 3 · «a por los niños que se portan mal»
        S_("a por", "y se",
           cam=lambda self, lt: (960, 560, 1.25),
           jager=lambda self, lt: (pose("senalarse", J.copy(x=960, scale=2.0), expr="nervioso"), ()),
           bg=lambda self, ctx, lt: F.casa_madera(ctx, lt, dark=0.35)),
        # 4 · «y se los lleva en un saco para el guiso.»
        S_("y se", "Y tiene",
           cam=lambda self, lt: (880, 560, 1.1),
           jager=lambda self, lt: (pose("facepalm", J.copy(x=1250, scale=1.7), expr="asco"), ()),
           bg=lambda self, ctx, lt: F.islandia(ctx, 6 + lt, 0, 0),
           mid=lambda self, ctx, lt, jp: (P.cauldron(ctx, 1010, 905, lt, 1.0), draw_extra(ctx, Pose(x=740, ground=900, scale=2.2, facing=1, expr="feliz"), "ogresa"),
                                         saco(ctx, 880, 560, lt, 1.0))),
        # 5 · «Y tiene trece hijos,» — desfile de duendes
        S_("Y tiene", "que se cuelan",
           cam=lambda self, lt: (960, 560, 1.0),
           jager=lambda self, lt: (pose("contar", Pose(x=1180, ground=980, scale=1.5), expr="flipando", look_x=-1), ()),
           bg=lambda self, ctx, lt: F.casa_madera(ctx, lt, 0.4),
           mid=lambda self, ctx, lt, jp: [draw_extra(ctx, walk(Pose(x=420 + lt * 600 - k * 130, ground=900, scale=1.0, expr="picaro"), lt * 1.4 + k * 0.3, 1), "duende")
                                          for k in range(13) if -150 < 420 + lt * 600 - k * 130 < 1350]),
        # 6 · «que se cuelan en las casas a robar salchichas y lamer cucharas.»
        S_("que se cuelan", "Asustaba",
           cam=lambda self, lt: (960 if lt < 1.4 else 1180, 540, 1.35),
           jager=lambda self, lt: (pose("flipando", Pose(x=1500, ground=900, scale=1.6), expr="flipando", look_x=-1), ()),
           bg=lambda self, ctx, lt: F.casa_madera(ctx, lt, 0.4),
           mid=lambda self, ctx, lt, jp: _duendes_gag(ctx, lt)),
        # 7 · (pausa) «Asustaba tanto que, según cuentan, en 1746»
        S_("Asustaba", "hubo",
           cam=lambda self, lt: (960, 520, 1.3 + 0.06 * lt),
           jager=lambda self, lt: (pose("pensando", J.copy(x=760, scale=1.9), expr="pensativo"), ()),
           bg=lambda self, ctx, lt: F.fondo_oscuro(ctx, lt, 0.3),
           mid=lambda self, ctx, lt, jp: P.old_book(ctx, 1180, 560, 1.4, ease_out(win(lt, 0.2, 0.8)))),
        # 8 · REMATE «hubo que prohibir por ley asustar a los niños con ella.»
        S_("hubo", "Una ogresa, trece",
           cam=lambda self, lt: (960, 540, 1.15),
           jager=lambda self, lt: (pose("victoria", J.copy(x=850, scale=2.0), expr="estrella").copy(hip_lift=hop(lt, 0.9, 60, 0.4)), ()),
           bg=lambda self, ctx, lt: F.fondo_oscuro(ctx, lt, 0.0),
           mid=lambda self, ctx, lt, jp: (P.rubber_stamp(ctx, 1110, 560 - 300 * (1 - back(win(lt, 0.8, 1.05))), 1.6), None)),
        # 9 · «Una ogresa, trece hijos y un gato.» — los tres en fila
        S_("Una ogresa, trece", "Y aun",
           cam=lambda self, lt: (960, 560, 1.0),
           jager=lambda self, lt: (pose("encogerse", Pose(x=1230, ground=900, scale=1.5), expr="nervioso", look_x=-1), ()),
           bg=lambda self, ctx, lt: F.islandia(ctx, 9 + lt, cat_rise=win(lt, 1.6, 2.2), cat_eyes=win(lt, 1.6, 2.2), cat_scale=0.9, cat_look=0.3),
           mid=lambda self, ctx, lt, jp: (draw_extra(ctx, Pose(x=760, ground=900, scale=2.2 * back(win(lt, 0.0, 0.3)) + 0.01, expr="enfadado"), "ogresa"),
                                         [draw_extra(ctx, Pose(x=930 + k * 55, ground=900, scale=0.85 * back(win(lt, 0.7 + k * 0.05, 1.0 + k * 0.05)) + 0.01, expr="picaro"), "duende") for k in range(6)])),
        # 10 · bucle: «Y aun así… el gato no es lo peor.»
        S_("Y aun", tm.end + 1,
           cam=lambda self, lt: (1150, 540, 1.05 + 0.03 * lt),
           jager=lambda self, lt: (pose("senalar_izq", J.copy(x=1040), expr="asustado", look_x=-0.8), ()),
           bg=gato, cerca=[(1.5, copos)]),
    ]


def _duendes_gag(ctx, lt):
    d = pose("celebrar", Pose(x=640, ground=900, scale=1.3, expr="picaro")).copy(hip_lift=hop(lt % 0.5, 0, 25, 0.5))
    draw_extra(ctx, d, "duende"); j = world_joints(d)
    P.sausages(ctx, [(j["hand_r"][0] + 10 + i * 6, j["hand_r"][1] + 22 + i * 26) for i in range(5)])
    e = reach(Pose(x=1080, ground=900, scale=1.3, expr="picaro"), "r", (1120, 900 - 260 + math.sin(lt * 10) * 12))
    draw_extra(ctx, e, "duende"); hx, hy = world_joints(e)["hand_r"]; P.spoon(ctx, hx, hy, -150, 1.2)


def golpes(tm):                                    # remates: punch-in + golpe (la pausa ya va en los tiempos)
    return [tm.at("hubo"), tm.at("Una ogresa, trece")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("El Gato de"), lambda ctx, u: sticker(ctx, "SU DUEÑA", 540, 300, u + 1, 150, WHITE, -3, RED)),   # fotograma 1 = la portada, ya entera
        (0.0, T("El Gato de"), lambda ctx, u: sticker(ctx, "COME NIÑOS", 540, 470, u + 1, 150, YEL, 3)),
        (T("Grýla,"), T("a por"), st("GRÝLA", 540, 320, 170, WHITE, -4, RED)),
        (T("y se"), T("Y tiene"), st("AL GUISO", 540, 320, 140, YEL, 3)),
        (T("Y tiene"), T("que se cuelan"), st("13 HIJOS", 540, 320, 170, YEL, -3)),
        (T("que se cuelan"), T("Asustaba"), st("ROBAN SALCHICHAS", 540, 320, 90, WHITE, 3, (0.15, 0.35, 0.75))),
        (T("en 1746"), T("hubo"), st("1746", 540, 320, 190, YEL, -3)),
        (T("hubo"), T("Una ogresa, trece"), st("PROHIBIDA POR LEY", 540, 320, 96, WHITE, 3, RED)),
        (T("Una ogresa, trece"), T("Y aun"), lambda ctx, u: comment_card(ctx, ["¿QUIÉN DA MÁS MIEDO?", "¿GRÝLA O EL GATO?"], u)),
        (T("Y aun"), end, st("EL GATO NO ES LO PEOR", 540, 320, 84, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Grýla,"), S.stamp_hit(), 0.6), (T("Y tiene"), S.pop(), 0.6), (T("salchichas"), S.pop(), 0.6),
            (T("cucharas."), S.pop(), 0.6), (T("Asustaba") - 0.5, S.riser(0.5), 0.3), (T("Una ogresa, trece"), S.cat_growl(0.6), 0.5)]
