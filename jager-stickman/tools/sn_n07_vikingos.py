"""Short nativo 7 · El casco con cuernos nunca existió. Enlaza con el vídeo 6 (vikingos)."""
import math

from jager import Pose, pose, world_joints
from jager import audio as S
from jager import fondos as F
from jager import props as P
from jager import v3 as V3
from jager import v6 as V
from jager import v9 as V9
from jager.extras import draw_extra
from jager.fx import back, ease, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, VScene, YEL, comment_card, cta_pill, sticker

MUSIC = "saga_nordica"
WOOD = (0.48, 0.32, 0.18)


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def helmet_on(ctx, jp, crossed=0.0):
    hx, hy = world_joints(jp)["head"]
    r = 46 * jp.scale / 1.9 * 1.25
    V.horned_helmet(ctx, hx, hy - r * 0.2, r / 82, crossed)


def tub(ctx, x, ground, w=300, h=150, lt=0.0):
    ctx.save()
    ctx.move_to(x - w / 2, ground - h); ctx.line_to(x - w / 2 + 20, ground); ctx.line_to(x + w / 2 - 20, ground)
    ctx.line_to(x + w / 2, ground - h); ctx.close_path()
    ctx.set_source_rgb(*WOOD); ctx.fill_preserve(); ctx.set_source_rgb(0.1, 0.1, 0.11); ctx.set_line_width(5); ctx.stroke()
    for f in (0.3, 0.7):
        ctx.move_to(x - w / 2 + 6, ground - h * f); ctx.line_to(x + w / 2 - 6, ground - h * f)
        ctx.set_source_rgb(0.3, 0.3, 0.32); ctx.set_line_width(6); ctx.stroke()
    for k in range(9):
        bx = x - w / 2 + 25 + k * (w - 50) / 8
        by = ground - h - 10 - 18 * abs(math.sin(lt * 2 + k))
        ctx.arc(bx, by, 22 + 6 * math.sin(k * 3.1), 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(0.6, 0.75, 0.9); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


# -----------------------------------------------------------------------------
def escenas(tm):
    T = tm.at

    class Hook(VScene):                      # «El casco con cuernos de los vikingos… nunca existió.»
        t0, t1 = 0.0, T("Ni uno")

        def cam(self, lt):
            return 960, 500, 1.25 + 0.04 * lt

        def jager(self, lt):
            if lt < 2.5:
                return pose("biceps", Pose(x=960, ground=900, scale=1.7), expr="chulo"), ()
            return pose("sorpresa", Pose(x=960, ground=900, scale=1.7), expr="sorprendido").copy(hip_lift=hop(lt, 2.56, 30)), ()

        def bg(self, ctx, lt):
            V.fiordo(ctx, lt, 1.0)

        def front(self, ctx, lt, jp):
            helmet_on(ctx, jp, ease_out(win(lt, 2.56, 2.9)))

        def sfx(self):
            return [(2.56, S.stamp_hit(), 0.7)]

    class NiUno(VScene):                     # «Ni uno. No se ha encontrado ni un solo casco vikingo con cuernos.»
        t0, t1 = T("Ni uno"), T("Piénsalo")

        def cam(self, lt):
            return 1000, 600, 1.05

        def jager(self, lt):
            p = pose("senalar_abajo", Pose(x=850, ground=900, scale=1.45), expr="pensativo")
            return p, ()

        def bg(self, ctx, lt):
            V3.museo(ctx, lt)

        def mid(self, ctx, lt, jp):
            V3.glass_case(ctx, 1120, 900, 280, 300, lt)

        def front(self, ctx, lt, jp):
            x, y, _ = P.hand_frame(world_joints(jp), "r")
            P.magnifier(ctx, x, y, 0.8)

    class Batalla(VScene):                   # «Piénsalo: en plena batalla, cualquiera te agarra de los cuernos… y al suelo.»
        t0, t1 = T("Piénsalo"), T("El invento")

        def cam(self, lt):
            return 1030, 560, 1.0

        def jager(self, lt):
            if lt < 3.7:
                p = pose("miedo", Pose(x=900, ground=900, scale=1.45), expr="asustado")
                return p.copy(hip_lift=abs(math.sin(lt * 7)) * 12 if lt > 2.8 else 0), ()
            return pose("mareado", Pose(x=900, ground=900, scale=1.45, torso=70), expr="mareado"), ()

        def bg(self, ctx, lt):
            V.fiordo(ctx, lt, 0.6)

        def mid(self, ctx, lt, jp):
            x = lerp(1400, 1190, ease_out(win(lt, 0.8, 1.6)))
            V.viking(ctx, x, 900, lt, 1.6, -1, "riendo" if lt > 2.8 else "enfadado", "senalar_izq", helmet=True, shield=True)

        def front(self, ctx, lt, jp):
            helmet_on(ctx, jp)

        def sfx(self):
            return [(3.9, S.boom(0.7), 0.6)]

    class Opera(VScene):                     # «El invento es de 1876, de una ópera alemana, para que parecieran más salvajes.»
        t0, t1 = T("El invento"), T("Y lo más")
        show_jager = False

        def cam(self, lt):
            return lerp(900, 1000, ease(lt / 6)), 520, 1.1

        def bg(self, ctx, lt):
            V.opera(ctx, lt)

        def mid(self, ctx, lt, jp):
            V.viking(ctx, 960, 880, lt, 1.6, 1, "gritando", "celebrar", horns=True)

    class Gracioso(VScene):                  # «Y lo más gracioso es que de salvajes, poco:»
        t0, t1 = T("Y lo más"), T("se peinaban")

        def cam(self, lt):
            return 960, 470, 1.8

        def jager(self, lt):
            return pose("shh", Pose(x=960, ground=900, scale=2.0), expr="picaro"), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.4)

    class Peine(VScene):                     # «se peinaban todos los días»
        t0, t1 = T("se peinaban"), T("y se bañaban")
        show_jager = False

        def cam(self, lt):
            return 960, 520, 1.5

        def bg(self, ctx, lt):
            V.casa_larga(ctx, lt, 0.1, 0.4, 700)

        def mid(self, ctx, lt, jp):
            p = V.viking(ctx, 960, 900, lt, 1.7, 1, "feliz", "pensando")
            jj = world_joints(p)
            V.comb(ctx, jj["hand_r"][0], jj["hand_r"][1] + 10 * math.sin(lt * 12), 0.8, 80)

    class Bano(VScene):                      # «y se bañaban cada sábado.»
        t0, t1 = T("y se bañaban"), T("Tanto")
        show_jager = False

        def cam(self, lt):
            return 960, 640, 1.5

        def bg(self, ctx, lt):
            V.fiordo(ctx, lt, 1.0)

        def mid(self, ctx, lt, jp):
            V.viking(ctx, 960, 900, lt, 1.6, 1, "riendo", "celebrar")
            tub(ctx, 960, 900, 360, 230, lt)

        def sfx(self):
            return [(0.2, S.pop(300, 900, 0.15), 0.6), (0.6, S.pop(400, 1100, 0.12), 0.6)]

    class Cronista(VScene):                  # «Tanto, que un cronista inglés se quejaba de que así ligaban con las inglesas.»
        t0, t1 = T("Tanto"), T("En islandés")
        show_jager = False

        def cam(self, lt):
            return 1000, 560, 1.0

        def bg(self, ctx, lt):
            F.medieval(ctx, lt)

        def mid(self, ctx, lt, jp):
            p = Pose(x=830, ground=900, scale=1.4, facing=1, expr="enfadado")
            p = pose("contar" if lt < 2.5 else "jarras", p, expr="enfadado")
            draw_extra(ctx, p, "puritano")
            V.viking(ctx, 1140, 900, lt, 1.5, -1, "guino" if lt > 2.4 else "chulo", "chulo")
            if lt > 2.4:
                for k in range(3):
                    u = win(lt, 2.5 + 0.2 * k, 3.4 + 0.2 * k)
                    if 0 < u < 1:
                        text_center(ctx, "♥", 1200 + 40 * k, 520 - 160 * u, 60, RED, outline=4, alpha=1 - u)

    class Sabado(VScene):                    # «En islandés, el sábado todavía se llama el día del baño.»
        t0, t1 = T("En islandés"), T("¿Tú te")

        def cam(self, lt):
            return 990, 560, 1.05

        def jager(self, lt):
            return pose("senalar", Pose(x=840, ground=900, scale=1.45), expr="hablando"), ()

        def bg(self, ctx, lt):
            V.fiordo(ctx, lt, 0.8)

        def mid(self, ctx, lt, jp):
            V9.calendar(ctx, 1120, 560, 1.0, "ISLANDIA", "SÁB", back(win(lt, 0.3, 0.8)))

    class Pregunta(VScene):                  # «¿Tú te duchas más que un vikingo? Sé sincero en comentarios.»
        t0, t1 = T("¿Tú te"), T("Así que")

        def cam(self, lt):
            return 990, 560, 1.0

        def jager(self, lt):
            if lt < 1.9:
                return pose("rascarse", Pose(x=860, ground=900, scale=1.5)), ()
            return pose("senalar", Pose(x=860, ground=900, scale=1.5), expr="picaro", arm_r_up=70, arm_r_lo=10), ()

        def bg(self, ctx, lt):
            V.casa_larga(ctx, lt, 0.1, 0.4, 1200)

    class Final(VScene):                     # «Así que olvida el disfraz, porque»
        t0, t1 = T("Así que"), tm.end + 1

        def cam(self, lt):
            return 960, 500, 1.2 + 0.03 * lt

        def jager(self, lt):
            return pose("biceps", Pose(x=960, ground=900, scale=1.7), expr="chulo"), ()

        def bg(self, ctx, lt):
            V.fiordo(ctx, lt, 1.0)

        def front(self, ctx, lt, jp):
            helmet_on(ctx, jp)

    return [Hook(), NiUno(), Batalla(), Opera(), Gracioso(), Peine(), Bano(), Cronista(), Sabado(), Pregunta(), Final()]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("nunca existió"), st("CASCO CON CUERNOS", 540, 280, 88, (1, 1, 1), -3)),
        (T("nunca existió"), T("Ni uno"), st("MENTIRA", 540, 300, 170, RED, -5, (0.08, 0.08, 0.1))),
        (T("Ni uno"), T("Piénsalo"), st("0 ENCONTRADOS", 540, 300, 110, YEL, -4)),
        (T("en plena batalla"), T("y al suelo"), st("¡TE AGARRAN!", 540, 300, 110, YEL, 3)),
        (T("y al suelo"), T("El invento"), st("¡PUM!", 540, 300, 170, RED, -6)),
        (T("mil ochocientos"), T("Y lo más"), st("1876", 540, 280, 160, YEL, -4)),
        (T("ópera alemana"), T("Y lo más"), st("UNA ÓPERA", 540, 430, 110, (1, 1, 1), 3, RED)),
        (T("se peinaban"), T("y se bañaban"), st("PEINE A DIARIO", 540, 300, 100, YEL, -3)),
        (T("cada sábado"), T("Tanto"), st("BAÑO CADA SÁBADO", 540, 300, 88, (1, 1, 1), 3)),
        (T("cronista"), T("ligaban"), st("CRONISTA CELOSO", 540, 300, 96, YEL, -3)),
        (T("ligaban"), T("En islandés"), st("LIGABAN MÁS", 540, 300, 120, RED, 4)),
        (T("el día del baño"), T("¿Tú te"), st("LAUGARDAGUR", 540, 280, 100, YEL, -4)),
        (T("el día del baño"), T("¿Tú te"), st("= DÍA DEL BAÑO", 540, 410, 90, (1, 1, 1), 3)),
        (T("¿Tú te"), T("Así que"), lambda ctx, u: comment_card(ctx, ["¿TE DUCHAS MÁS", "QUE UN VIKINGO?"], u)),
        (T("¿Tú te") + 0.4, T("Así que") + 0.6, lambda ctx, u: cta_pill(ctx, u)),
        (T("Así que"), end, st("OLVIDA EL DISFRAZ", 540, 300, 96, (1, 1, 1), -3)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("mil ochocientos"), S.boom(0.7), 0.5), (T("ligaban"), S.pop(), 0.6), (T("¿Tú te"), S.pop(), 0.7),
            (T("el día del baño"), S.stamp_hit(), 0.5)]
