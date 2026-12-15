"""Short nativo 9 · El T. rex vivió más cerca de ti que del estegosaurio. Enlaza con el vídeo 8 (Prehistoria)."""
import math

from jager import Pose, draw_jager, pose
from jager import audio as S
from jager import fondos as F
from jager import v8 as V
from jager import v13 as E
from jager.fx import back, ease, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, VScene, YEL, comment_card, cta_pill, sticker

MUSIC = "tribal_hielo"
INK = (0.10, 0.10, 0.11)
SAND = (0.93, 0.80, 0.55)
GREY = (0.70, 0.70, 0.68)


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def desierto(ctx, lt, n=3):
    g = __import__("cairo").LinearGradient(0, 0, 0, 1080)
    g.add_color_stop_rgb(0, 0.98, 0.78, 0.45); g.add_color_stop_rgb(0.6, 0.99, 0.90, 0.70)
    ctx.set_source(g); ctx.paint()
    ctx.arc(1250, 260, 70, 0, 2 * math.pi); ctx.set_source_rgb(1.0, 0.95, 0.6); ctx.fill()
    for k, (x, w, h) in enumerate(((760, 420, 340), (1140, 560, 450), (1480, 360, 280))[:n]):
        ctx.move_to(x - w / 2, 860); ctx.line_to(x, 860 - h); ctx.line_to(x + w / 2, 860); ctx.close_path()
        ctx.set_source_rgb(0.90, 0.74, 0.45); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(x, 860 - h); ctx.line_to(x + w * 0.12, 860); ctx.line_to(x + w / 2, 860); ctx.close_path()
        ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    ctx.rectangle(0, 860, 1920, 220); ctx.set_source_rgb(*SAND); ctx.fill()


# -----------------------------------------------------------------------------
def escenas(tm):
    T = tm.at

    class Hook(VScene):                      # «El tiranosaurio vivió más cerca de ti… que del estegosaurio.»
        t0, t1 = 0.0, T("En serio")

        def cam(self, lt):
            return 1040, 560, 1.0 + 0.04 * lt

        def jager(self, lt):
            return pose("miedo", Pose(x=850, ground=900, scale=1.3), expr="gritando", look_x=1.0).copy(
                hip_lift=hop(lt, 0.3, 40)), ()

        def bg(self, ctx, lt):
            V.tundra(ctx, lt, 0.2)

        def mid(self, ctx, lt, jp):
            V.trex(ctx, lerp(1500, 1170, ease_out(win(lt, 0, 0.5))), 920, 0.7, lt, -1)

        def sfx(self):
            return [(0.15, S.cat_growl(1.0), 0.8)]

    class Serio(VScene):                     # «En serio.»
        t0, t1 = T("En serio"), T("El estegosaurio vivió")

        def cam(self, lt):
            return 960, 450, 2.0

        def jager(self, lt):
            return pose("brazos_cruzados", Pose(x=960, ground=900, scale=2.0), expr="aburrido"), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.0)

    class Stego(VScene):                     # «El estegosaurio vivió hace unos ciento cincuenta millones de años.»
        t0, t1 = T("El estegosaurio vivió"), T("El tiranosaurio llegó")
        show_jager = False

        def cam(self, lt):
            return 960, 620, 1.05

        def bg(self, ctx, lt):
            V.tundra(ctx, lt, 0.0)

        def mid(self, ctx, lt, jp):
            V.stego(ctx, lerp(1250, 960, ease_out(win(lt, 0, 0.6))), 920, 0.62)

    class Trex(VScene):                      # «El tiranosaurio llegó ochenta millones de años después.»
        t0, t1 = T("El tiranosaurio llegó"), T("Y de él")
        show_jager = False

        def cam(self, lt):
            return 980, 600, 1.05

        def bg(self, ctx, lt):
            V.tundra(ctx, lt, 0.0)

        def mid(self, ctx, lt, jp):
            V.trex(ctx, lerp(700, 960, ease_out(win(lt, 0, 0.8))), 920, 0.72, lt, 1)

        def sfx(self):
            return [(0.3, S.cat_growl(0.8), 0.5)]

    class Tu(VScene):                        # «Y de él a ti hay sesenta y seis.»
        t0, t1 = T("Y de él"), T("O sea")

        def cam(self, lt):
            return 1000, 560, 1.0

        def jager(self, lt):
            return pose("saludo", Pose(x=1120, ground=900, scale=1.4), expr="feliz", look_x=-1.0), ()

        def bg(self, ctx, lt):
            V.tundra(ctx, lt, 0.2)

        def mid(self, ctx, lt, jp):
            V.trex(ctx, 760, 920, 0.8, lt, 1)

    class Linea(VScene):                     # «O sea: cuando nació el tiranosaurio, el estegosaurio ya era un fósil.»
        t0, t1 = T("O sea"), T("Y otra")
        show_jager = False

        def cam(self, lt):
            return 960, 540, 1.0

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.2)

        def mid(self, ctx, lt, jp):
            x, y0, y1 = 960, 110, 590
            ctx.move_to(x, y0); ctx.line_to(x, y1); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(10); ctx.stroke()
            ym = y0 + (150 - 68) / 150 * (y1 - y0)
            fossil = win(lt, 3.6, 4.2)
            marks = ((y0, "-150 M", lambda c: V.stego(c, 0, 0, 0.42, col=tuple(lerp(a, b, fossil) for a, b in
                                                                                  zip((0.55, 0.60, 0.35), GREY))), 0.1),
                     (ym, "-68 M", lambda c: V.trex(c, 0, 0, 0.34, lt, -1), 0.9),
                     (y1, "HOY", None, 1.6))
            for y, when, f, t in marks:
                u = back(win(lt, t, t + 0.4))
                if u <= 0:
                    continue
                ctx.arc(x, y, 18 * u, 0, 2 * math.pi); ctx.set_source_rgb(*(RED if f else YEL)); ctx.fill()
                text_center(ctx, when, x - 150, y + 14, 44, YEL, outline=6, alpha=min(1, u))
                if f:
                    ctx.save(); ctx.translate(x + 150, y + 50); ctx.scale(u, u); f(ctx); ctx.restore()
                else:
                    draw_jager(ctx, pose("saludo", Pose(x=x + 150, ground=y + 60, scale=0.5 * u)))

        def sfx(self):
            return [(0.1, S.pop(), 0.6), (0.9, S.pop(), 0.6), (1.6, S.pop(), 0.6), (3.6, S.stamp_hit(), 0.6)]

    class Cabeza(VScene):                    # «Y otra que te va a romper la cabeza:»
        t0, t1 = T("Y otra"), T("los mamuts")

        def cam(self, lt):
            return 960, 470, 1.8

        def jager(self, lt):
            return pose("flipando", Pose(x=960, ground=900, scale=2.0), expr="flipando").copy(
                hip_lift=abs(math.sin(lt * 9)) * 10), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.6)

        def sfx(self):
            return [(1.6, S.boom(0.6), 0.5)]

    class Piramides(VScene):                 # «los mamuts convivieron con las pirámides de Egipto.»
        t0, t1 = T("los mamuts"), T("Los últimos")
        show_jager = False

        def cam(self, lt):
            return lerp(1000, 1140, ease(lt / 3.3)), 600, 1.0

        def bg(self, ctx, lt):
            desierto(ctx, lt)

        def mid(self, ctx, lt, jp):
            V.mammoth(ctx, lerp(1450, 1120, ease_out(win(lt, 0, 0.9))), 930, 0.8, lt, -1, 1 - win(lt, 0.5, 0.9))

    class Isla(VScene):                      # «Los últimos murieron en una isla hace unos cuatro mil años,»
        t0, t1 = T("Los últimos"), T("cuando las")
        show_jager = False

        def cam(self, lt):
            return 980, 600, 1.05

        def bg(self, ctx, lt):
            V.tundra(ctx, lt, 0.8)

        def mid(self, ctx, lt, jp):
            V.mammoth(ctx, 1000, 920, 0.7, lt, 1, 0.3)

    class Construidas(VScene):               # «cuando las pirámides ya estaban construidas.»
        t0, t1 = T("cuando las"), T("Mamuts y")

        def cam(self, lt):
            return 1000, 560, 1.0

        def jager(self, lt):
            return pose("senalar_izq", Pose(x=1120, ground=900, scale=1.4), expr="hablando"), ()

        def bg(self, ctx, lt):
            desierto(ctx, lt)

    class Faraon(VScene):                    # «Mamuts y faraones. A la vez.»
        t0, t1 = T("Mamuts y"), T("¿Lo sabías")
        show_jager = False

        def cam(self, lt):
            return 1000, 560, 1.0 + 0.05 * lt

        def bg(self, ctx, lt):
            desierto(ctx, lt)

        def mid(self, ctx, lt, jp):
            V.mammoth(ctx, 1170, 930, 0.6, lt, -1)
            E.egyptian(ctx, 850, 920, lt, 1.4, 1, "riendo", "saludo", wig=True, collar=True)

    class Pregunta(VScene):                  # «¿Lo sabías? Dímelo en comentarios.»
        t0, t1 = T("¿Lo sabías"), T("Y lo más")

        def cam(self, lt):
            return 990, 560, 1.0

        def jager(self, lt):
            if lt < 1.0:
                return pose("pensando", Pose(x=860, ground=900, scale=1.5), expr="pensativo"), ()
            return pose("senalar", Pose(x=860, ground=900, scale=1.5), expr="picaro", arm_r_up=70, arm_r_lo=10), ()

        def bg(self, ctx, lt):
            V.tundra(ctx, lt, 0.3)

    class Final(VScene):                     # «Y lo más loco es que»
        t0, t1 = T("Y lo más"), tm.end + 1

        def cam(self, lt):
            return 1000, 560, 1.0 + 0.03 * lt

        def jager(self, lt):
            return pose("contar", Pose(x=820, ground=900, scale=1.4), expr="hablando", look_x=-0.3), ()

        def bg(self, ctx, lt):
            V.tundra(ctx, lt, 0.2)

        def mid(self, ctx, lt, jp):
            V.trex(ctx, lerp(1700, 1350, ease_out(win(lt, 0.6, 1.6))), 920, 0.95, lt, -1)

    return [Hook(), Serio(), Stego(), Trex(), Tu(), Linea(), Cabeza(), Piramides(), Isla(), Construidas(), Faraon(),
            Pregunta(), Final()]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("En serio"), st("EL T. REX", 540, 260, 130, RED, -4, (0.08, 0.08, 0.1))),
        (T("ti"), T("En serio"), st("ESTÁ MÁS CERCA DE TI", 540, 410, 80, (1, 1, 1), 3)),
        (T("estegosaurio"), T("En serio"), st("QUE DEL ESTEGOSAURIO", 540, 530, 76, YEL, -3)),
        (T("ciento cincuenta"), T("El tiranosaurio llegó"), st("HACE 150 MILLONES", 540, 300, 96, YEL, -3)),
        (T("ochenta millones"), T("Y de él"), st("+80 MILLONES", 540, 300, 120, RED, 4)),
        (T("sesenta y seis"), T("O sea"), st("66 MILLONES", 540, 300, 130, YEL, -4)),
        (T("fósil"), T("Y otra"), st("YA ERA FÓSIL", 540, 1500, 120, RED, -4)),
        (T("los mamuts"), T("Los últimos"), st("MAMUTS + PIRÁMIDES", 540, 300, 92, YEL, -3)),
        (T("cuatro mil"), T("cuando las"), st("HACE 4.000 AÑOS", 540, 300, 104, (1, 1, 1), 3, RED)),
        (T("construidas"), T("Mamuts y"), st("PIRÁMIDES: 4.500 AÑOS", 540, 300, 80, YEL, -3)),
        (T("Mamuts y"), T("¿Lo sabías"), st("A LA VEZ", 540, 300, 150, RED, -5)),
        (T("¿Lo sabías"), T("Y lo más"), lambda ctx, u: comment_card(ctx, ["¿LO SABÍAS?"], u)),
        (T("¿Lo sabías") + 0.4, T("Y lo más") + 0.6, lambda ctx, u: cta_pill(ctx, u)),
        (T("Y lo más"), end, st("LO MÁS LOCO…", 540, 300, 120, (1, 1, 1), -3)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("sesenta y seis"), S.stamp_hit(), 0.5), (T("Mamuts y"), S.boom(0.7), 0.5), (T("¿Lo sabías"), S.pop(), 0.7)]
