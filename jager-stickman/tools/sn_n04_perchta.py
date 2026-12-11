"""Short nativo 4 · Perchta, la señora que te abre la tripa. Enlaza con el vídeo 2 (Tradiciones terroríficas)."""
import math

from jager import Pose, pose, walk, world_joints
from jager import audio as S
from jager import fondos as F
from jager import props as P
from jager import v2 as V
from jager import v3 as V3
from jager.fx import back, coin, ease, ease_out, glow, lerp, text_center, win
from shorts_nativos import RED, VScene, YEL, comment_card, cta_pill, sticker

MUSIC = "vals_oscuro"
GREEN = (0.35, 0.85, 0.35)


def perchta(ctx, p, lt, fea=True, knife=True, knife_ang=None):
    V.draw_char(ctx, p, "perchta_fea" if fea else "perchta", lt)
    if knife:
        x, y, a = P.hand_frame(world_joints(p), "r")
        V3.knife(ctx, x, y, p.scale / 1.5, a if knife_ang is None else knife_ang)


def straw(ctx, hx, hy, lt, n=16):
    for k in range(n):
        u = (lt * 0.9 + k / n) % 1
        x = hx + (k - n / 2) * 14 + u * (k - n / 2) * 22
        y = hy - math.sin(math.pi * u) * 200
        if k % 3:
            ctx.move_to(x, y); ctx.line_to(x + 22, y - 8)
            ctx.set_source_rgba(0.95, 0.80, 0.35, 1 - u); ctx.set_line_width(6); ctx.stroke()
        else:
            ctx.arc(x, y, 10, 0, 2 * math.pi); ctx.set_source_rgba(0.55, 0.55, 0.58, 1 - u); ctx.fill()


def censor(ctx, jp):
    hx, hy = world_joints(jp)["hip"]
    ctx.set_source_rgb(0, 0, 0); ctx.rectangle(hx - 70, hy - 100, 140, 46); ctx.fill()
    text_center(ctx, "CENSURADO", hx, hy - 77, 24, (1, 1, 1), "Inter Display")
    return hx, hy - 77


def fish(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(70, 30); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.55, 0.65, 0.75); ctx.fill_preserve(); ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(62, 0); ctx.line_to(105, -26); ctx.line_to(105, 26); ctx.close_path()
    ctx.set_source_rgb(0.55, 0.65, 0.75); ctx.fill_preserve(); ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.stroke()
    ctx.arc(-40, -6, 6, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def bowl(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 60, 0, math.pi); ctx.close_path()
    ctx.set_source_rgb(0.85, 0.80, 0.70); ctx.fill_preserve(); ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); ctx.scale(60, 12); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.92, 0.88, 0.70); ctx.fill_preserve(); ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.stroke()
    ctx.restore()


def table(ctx, x, ground):
    ctx.rectangle(x - 200, ground - 190, 400, 26); ctx.set_source_rgb(0.45, 0.28, 0.14); ctx.fill_preserve()
    ctx.set_source_rgb(0.06, 0.06, 0.07); ctx.set_line_width(4); ctx.stroke()
    for dx in (-170, 150):
        ctx.rectangle(x + dx, ground - 164, 20, 164); ctx.set_source_rgb(0.40, 0.24, 0.12); ctx.fill()


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def escenas(tm):
    T = tm.at

    class Hook(VScene):                      # «Hay una señora que en Navidad entra en tu casa…»
        t0, t1 = 0.0, T("y te abre")

        def cam(self, lt):
            return 1060, 540, 1.0 + 0.04 * lt

        def jager(self, lt):
            return pose("miedo", Pose(x=870, ground=900, scale=1.45), expr="asustado", look_x=1.0), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.7)
            P.door(ctx, 1180, 900, 1.0)
            glow(ctx, 1180, 650, 260, (0.4, 0.5, 1.0), 0.25)

        def mid(self, ctx, lt, jp):
            x = lerp(1260, 1170, ease_out(win(lt, 0, 0.6)))
            perchta(ctx, pose("reposo", Pose(x=x, ground=900, scale=1.7, facing=-1, expr="enfadado"),
                              arm_r_up=60, arm_r_lo=60), lt)

        def sfx(self):
            return [(0.0, S.stamp_hit(), 0.5)]

    class Tripa(VScene):                     # «y te abre la tripa.»
        t0, t1 = T("y te abre"), T("Se llama")

        def cam(self, lt):
            return 1030, 470, 1.45 + 0.1 * lt

        def jager(self, lt):
            return pose("miedo", Pose(x=880, ground=900, scale=1.5), expr="gritando", look_x=1.0).copy(hip_lift=hop(lt, 0.4, 30)), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 1.0)

        def mid(self, ctx, lt, jp):
            up = ease_out(win(lt, 0.0, 0.5))
            perchta(ctx, pose("reposo", Pose(x=1150, ground=900, scale=1.75, facing=-1, expr="gritando"),
                              arm_r_up=60 + 100 * up, arm_r_lo=60 - 40 * up), lt, knife_ang=-60 - 40 * up)

        def sfx(self):
            return [(0.3, S.clink(3000, 0.5), 0.7)]

    class Alpes(VScene):                     # «Se llama Perchta, y viene de los Alpes.»
        t0, t1 = T("Se llama"), T("Durante")
        show_jager = False

        def cam(self, lt):
            return lerp(880, 1060, ease(lt / 2.8)), 540, 1.0

        def bg(self, ctx, lt):
            F.alpes(ctx, lt, 0.3)

        def mid(self, ctx, lt, jp):
            perchta(ctx, walk(Pose(x=lerp(880, 1000, lt / 2.8), ground=900, scale=1.7, facing=1, expr="enfadado"),
                              lt * 1.8, 1).copy(expr="enfadado"), lt)

    class Revisa(VScene):                    # «Durante los doce días de Navidad revisa si has trabajado bien.»
        t0, t1 = T("Durante"), T("Si sí")

        def cam(self, lt):
            return 1010, 540, 1.0

        def jager(self, lt):
            return pose("encogerse", Pose(x=860, ground=900, scale=1.4), expr="nervioso", look_x=1.0), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.3)

        def mid(self, ctx, lt, jp):
            perchta(ctx, pose("senalar_izq", Pose(x=1150, ground=900, scale=1.65, facing=-1, expr="enfadado")), lt, knife=False)

    class Moneda(VScene):                    # «Si sí, te deja una moneda de plata.»
        t0, t1 = T("Si sí"), T("Si has sido")

        def cam(self, lt):
            return 1010, 540, 1.0

        def jager(self, lt):
            return pose("celebrar", Pose(x=860, ground=900, scale=1.4), expr="estrella").copy(hip_lift=hop(lt, 1.0, 60, 0.4)), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.0)

        def mid(self, ctx, lt, jp):
            perchta(ctx, pose("saludo", Pose(x=1160, ground=900, scale=1.6, facing=-1, expr="feliz")), lt, fea=False, knife=False)

        def front(self, ctx, lt, jp):
            u = win(lt, 0.6, 1.2)
            if u > 0:
                y = lerp(500, 380, ease_out(u))
                glow(ctx, 1010, y, 90, (1, 1, 1), 0.5)
                coin(ctx, 1010, y, 46, lt * 3)

        def sfx(self):
            return [(0.8, S.coins(), 0.6)]

    class Vago(VScene):                      # «Si has sido un vago,»
        t0, t1 = T("Si has sido"), T("te abre la barriga")

        def cam(self, lt):
            return 960, 600, 1.2

        def jager(self, lt):
            return pose("dormido", Pose(x=960, ground=900, scale=1.6)), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.4)

    class Barriga(VScene):                   # «te abre la barriga, te saca las tripas… y te la rellena de paja y piedras.»
        t0, t1 = T("te abre la barriga"), T("Y encima")

        def cam(self, lt):
            return 1020, 520, 1.15

        def jager(self, lt):
            return pose("flipando", Pose(x=880, ground=900, scale=1.5), expr="gritando").copy(
                hip_lift=abs(math.sin(lt * 5)) * 20), ()

        def bg(self, ctx, lt):
            F.fondo_oscuro(ctx, lt, 0.9)

        def mid(self, ctx, lt, jp):
            perchta(ctx, pose("reposo", Pose(x=1170, ground=900, scale=1.7, facing=-1, expr="enfadado"),
                              arm_r_up=70 + 20 * math.sin(lt * 7), arm_r_lo=50), lt)

        def front(self, ctx, lt, jp):
            if lt > 0.4:
                hx, hy = censor(ctx, jp)
                if lt > T("y te la rellena") - T("te abre la barriga"):
                    straw(ctx, hx, hy, lt)

        def sfx(self):
            return [(0.4, S.glitch_sfx(0.5), 0.6), (0.5, S.stamp_hit(), 0.6)]

    class Cena(VScene):                      # «Y encima, en su noche, tocaba cenar pescado y gachas.»
        t0, t1 = T("Y encima"), T("Si te pillaba")
        show_jager = False

        def cam(self, lt):
            return 960, 620, 1.3

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.2)

        def mid(self, ctx, lt, jp):
            table(ctx, 960, 900)
            u = back(win(lt, 1.8, 2.1)); v = back(win(lt, 2.7, 3.0))
            if u > 0:
                fish(ctx, 890, 690, 0.9 * u)
            if v > 0:
                bowl(ctx, 1050, 700, 0.9 * v)

    class Pillada(VScene):                   # «Si te pillaba comiendo otra cosa… adivina.»
        t0, t1 = T("Si te pillaba"), T("Hoy")

        def cam(self, lt):
            return 1020, 540, 1.0 + 0.05 * win(lt, 2.2, 3.2)

        def jager(self, lt):
            if lt < 2.3:
                p = pose("reposo", Pose(x=870, ground=900, scale=1.45), expr="feliz", arm_r_up=40, arm_r_lo=120)
            else:
                p = pose("miedo", Pose(x=870, ground=900, scale=1.45), expr="asustado", look_x=1.0)
            return p, ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.3 + 0.4 * win(lt, 2.2, 2.6))

        def mid(self, ctx, lt, jp):
            x = lerp(1450, 1160, ease_out(win(lt, 2.2, 2.7)))
            perchta(ctx, pose("jarras", Pose(x=x, ground=900, scale=1.65, facing=-1, expr="enfadado")), lt, knife_ang=-90)

        def front(self, ctx, lt, jp):
            if lt < 2.3:
                x, y, a = P.hand_frame(world_joints(jp), "r")
                V.drumstick(ctx, x, y - 10, 1.2, 20)

        def sfx(self):
            return [(2.25, S.boom(0.7), 0.6)]

    class Mascara(VScene):                   # «Hoy, en Austria, todavía salen desfiles con máscaras como esta.»
        t0, t1 = T("Hoy"), T("¿Tú te")
        show_jager = False

        def cam(self, lt):
            return 960, 500, 1.0 + 0.12 * lt

        def bg(self, ctx, lt):
            F.calle_fiesta(ctx, lt, 0.6)
            ctx.set_source_rgba(0, 0, 0, 0.35); ctx.paint()

        def mid(self, ctx, lt, jp):
            for k, x in enumerate((760, 1160)):
                perchta(ctx, walk(Pose(x=x + lt * 30, ground=900, scale=1.3, facing=1, expr="enfadado"), lt * 2 + k, 1)
                        .copy(expr="enfadado"), lt, knife=False)
            V.perchta_mask(ctx, 960, 480, 1.3 * back(win(lt, 2.2, 2.6)), True, lt)

    class Pregunta(VScene):
        t0, t1 = T("¿Tú te"), T("Así que")

        def cam(self, lt):
            return 960, 540, 1.0

        def jager(self, lt):
            return pose("senalar", Pose(x=880, ground=900, scale=1.5), expr="picaro", arm_r_up=70, arm_r_lo=10), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.2)

    class Final(VScene):                     # «Así que cuidado, porque»
        t0, t1 = T("Así que"), tm.end + 1

        def cam(self, lt):
            return 1060, 540, 1.0 + 0.02 * lt

        def jager(self, lt):
            return pose("shh", Pose(x=880, ground=900, scale=1.45), expr="picaro"), ()

        def bg(self, ctx, lt):
            F.casa_madera(ctx, lt, 0.6)
            P.door(ctx, 1180, 900, ease(win(lt, 0.6, 2.0)))
            glow(ctx, 1180, 650, 260, (0.4, 0.5, 1.0), 0.25 * win(lt, 0.6, 2.0))

        def mid(self, ctx, lt, jp):
            if lt > 1.4:
                x = lerp(1330, 1260, ease_out(win(lt, 1.4, 2.0)))
                perchta(ctx, pose("reposo", Pose(x=x, ground=900, scale=1.7, facing=-1, expr="enfadado"),
                                  arm_r_up=60, arm_r_lo=60), lt)

    return [Hook(), Tripa(), Alpes(), Revisa(), Moneda(), Vago(), Barriga(), Cena(), Pillada(), Mascara(), Pregunta(),
            Final()]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    st = lambda s, x, y, size=110, col=YEL, rot=-4, bg=None: (lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg))
    return [
        (0.0, T("y te abre"), st("ENTRA EN TU CASA…", 540, 300, 92, (1, 1, 1), -3)),
        (T("y te abre"), T("Se llama"), st("Y TE ABRE", 540, 280, 130, (1, 1, 1), -3)),
        (T("y te abre"), T("Se llama"), st("LA TRIPA", 540, 430, 160, RED, 3)),
        (T("Perchta"), T("Durante"), st("PERCHTA", 540, 300, 150, RED, -4, (0.08, 0.08, 0.1))),
        (T("los Alpes"), T("Durante"), st("LOS ALPES", 540, 460, 100, (1, 1, 1), 3)),
        (T("doce días"), T("revisa"), st("12 DÍAS", 540, 330, 140, YEL, -3)),
        (T("revisa"), T("Si sí"), st("¿HAS TRABAJADO?", 540, 330, 96, (1, 1, 1), 3)),
        (T("moneda de plata"), T("Si has sido"), st("MONEDA DE PLATA", 540, 330, 96, GREEN, -3)),
        (T("un vago"), T("te abre la barriga"), st("VAGO", 540, 330, 170, RED, 4)),
        (T("te saca"), T("y te la rellena"), st("FUERA TRIPAS", 540, 330, 120, RED, -3)),
        (T("y te la rellena"), T("Y encima"), st("PAJA Y PIEDRAS", 540, 330, 110, YEL, 3)),
        (T("pescado"), T("Si te pillaba"), st("PESCADO Y GACHAS", 540, 330, 96, (1, 1, 1), -3, (0.15, 0.35, 0.75))),
        (T("adivina"), T("Hoy"), st("ADIVINA", 540, 330, 150, RED, -5)),
        (T("en Austria"), T("¿Tú te"), st("AUSTRIA · HOY", 540, 330, 104, YEL, -3, (0.08, 0.08, 0.1))),
        (T("¿Tú te"), T("Así que"), lambda ctx, u: comment_card(ctx, ["¿TE SALVAS O", "ACABAS DE PAJA?"], u)),
        (T("¿Tú te") + 0.4, T("Así que") + 0.6, lambda ctx, u: cta_pill(ctx, u)),
        (T("cuidado"), end, st("CUIDADO…", 540, 330, 130, (1, 1, 1), -3)),
    ]


def sfx(tm):
    T = tm.at
    return [(T("Perchta"), S.boom(0.7), 0.5), (T("un vago"), S.stamp_hit(), 0.6), (T("adivina"), S.stamp_hit(), 0.6),
            (T("¿Tú te"), S.pop(), 0.7)]
