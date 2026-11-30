"""Gancho del vídeo 1 (33 s) con INTERACCIÓN: Jager toca, empuja, coge y
reacciona a todo, y los demás personajes reaccionan a él.

Uso: python3 tools/gancho_v3.py [audio_voz] [salida.mp4]
"""
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jager import (Animador, Pose, Trayecto, draw_jager, mix_pose, pose, reach, run,  # noqa: E402
                   walk, walk_offset, walk_phase_for, world_joints)
from jager import fondos as F  # noqa: E402
from jager import props as P  # noqa: E402
from jager.anim import VideoWriter  # noqa: E402
from jager.extras import carry_box, draw_extra  # noqa: E402
from jager.fx import (GOLD, RED, back, camera, chip, coin, coins_arc, ease, ease_out, flash,  # noqa: E402
                      glitch, heart, lerp, pop_text, shake_offset, stamp, vignette, whip, win,
                      zoom_through)
from jager.voz import mouth_track  # noqa: E402
import gancho_v2 as V2  # noqa: E402  (reutiliza la mezcla de sonido)

ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
VOICE = ARGS[0] if ARGS else "salida/voz/gancho_manu_toma1.mp3"
OUT = ARGS[1] if len(ARGS) > 1 else "salida/gancho_v3.mp4"
W, H, FPS = 1920, 1080, 30
TOTAL = 33.4
TR = 0.32
ARM_R = ("arm_r_up", "arm_r_lo")
ARM_L = ("arm_l_up", "arm_l_lo")


def shadow(ctx, x, y, w=120, a=0.18):
    ctx.save(); ctx.translate(x, y); ctx.scale(w, w * 0.15)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, a); ctx.fill()


def hop(lt, t0, h=40, d=0.3):
    """Saltito de susto/alegría."""
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def blend(a, b, lt, t0, d=0.25):
    return mix_pose(a, b, ease(win(lt, t0, t0 + d)))


class Scene:
    t0 = t1 = 0.0
    trans = "whip"

    def cam(self, lt):
        return 960, 540, 1.0, (0.0, 0.0)

    def bg(self, ctx, lt): pass
    def mid(self, ctx, lt, jp): pass          # detrás de Jager
    def front(self, ctx, lt, jp): pass        # delante de Jager (objetos en su mano, escondites)
    def fg(self, ctx, lt): pass               # partículas
    def ui(self, ctx, lt, jp): pass           # rótulos en pantalla

    def jager(self, lt):
        """-> (pose objetivo, articulaciones que deben llegar exactas)"""
        return Pose(), ()


# =============================================================================
# 1. BOSTON — paga la multa en mano al puritano
# =============================================================================
class Boston(Scene):
    t0, t1, trans = 0.0, 5.85, "open"
    B = Pose(x=700, ground=860, scale=1.9)
    tr = Trayecto([(0.0, 250), (0.15, 250), (1.6, 700)])

    def puritan(self, lt):
        p = Pose(x=1560, ground=860, scale=1.75, facing=-1, expr="enfadado")
        if lt < 1.4:
            p = pose("jarras", p)
        elif lt < 2.5:                                 # señala el edicto
            p = reach(pose("jarras", p), "l", (1260, 300)).copy(hand_l="dedo")
        elif lt < 3.9:
            p = pose("jarras", p)
        elif lt < 4.95:                                # pide el dinero, palma arriba
            p = reach(p, "l", (1235, 610)).copy(hand_l="abierta")
        else:                                          # se lo guarda, satisfecho
            p = pose("jarras", p, expr="feliz")
        return p

    def jager(self, lt):
        stand = self.B.copy(expr="picaro")
        if lt < 1.6:
            return self.tr.pose(lt, stand), ()
        if lt < 2.4:
            return pose("senalar_arriba", self.B, look_x=0.6, expr="picaro"), ()
        if lt < 3.9:
            return pose("pensando", self.B, look_x=0.5, look_y=-0.9), ()
        if lt < 4.3:                                   # mano al bolsillo
            hip = world_joints(self.B)["hip"]
            return reach(self.B.copy(expr="triste"), "r", (hip[0] + 48, hip[1] - 4)), ARM_R
        if lt < 4.95:                                  # le da las monedas
            hand = world_joints(self.puritan(lt))["hand_l"]
            return reach(self.B.copy(expr="triste", hand_r="abierta", look_x=1), "r",
                         (hand[0] - 40, hand[1] - 15)), ARM_R
        return pose("encogerse", self.B, expr="triste"), ()

    def cam(self, lt):
        z = lerp(1.22, 1.0, ease_out(win(lt, 0, 0.5))) + 0.06 * ease(win(lt, 0.5, 5.8))
        sh = 7 * win(lt, 4.75, 4.8) * (1 - win(lt, 4.8, 5.1))
        return lerp(960, 1010, ease(win(lt, 0, 5.8))), 540, z, shake_offset(lt, sh)

    def bg(self, ctx, lt):
        F.boston(ctx, lt)
        F.edict(ctx, 1010, 95, win(lt, 1.5, 2.5), lt)

    def mid(self, ctx, lt, jp):
        pp = self.puritan(lt)
        draw_extra(ctx, pp, "puritano")

    def front(self, ctx, lt, jp):
        jj = world_joints(jp)
        ph = world_joints(self.puritan(lt))["hand_l"]
        if 4.3 < lt < 4.5:                             # monedas en la mano de Jager
            for k in range(3):
                coin(ctx, jj["hand_r"][0] + k * 6, jj["hand_r"][1] - 8 - k * 5, 14, lt * 10 + k)
        coins_arc(ctx, lt, 4.45, jj["hand_r"], ph, n=7, dur=0.45, height=110, r=14)
        if 4.9 < lt < 5.3:
            coin(ctx, ph[0], ph[1] - 10, 16, lt * 8)

    def fg(self, ctx, lt):
        F.boston_fg(ctx, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "BOSTON, 1659", "colonia de Massachusetts", 60, 60, win(lt, 0.2, 1.0))
        stamp(ctx, "MULTA", 1180, 860, win(lt, 4.75, 5.5), 110, RED, -9, "5 chelines")
        pop_text(ctx, "¡PAGA!", 1650, 330, win(lt, 3.95, 4.4) * (lt < 4.9), 60, (1, 1, 1), 9, 6)


# =============================================================================
# 2. ISLANDIA — el gato le ataca y Jager se esconde tras un muñeco de nieve
# =============================================================================
class Islandia(Scene):
    t0, t1, trans = 5.85, 10.4, "whip"
    B = Pose(x=880, ground=900, scale=1.9)
    tr_walk = Trayecto([(0.0, 640), (1.3, 880)])
    tr_run = Trayecto([(2.2, 880), (2.9, 395)], kind="run")

    def jager(self, lt):
        if lt < 1.3:
            return self.tr_walk.pose(lt, self.B.copy(expr="hablando")), ()
        if lt < 2.2:                                   # ve al gato: susto
            p = pose("miedo", self.B, look_x=1.0, facing=0)
            return p.copy(hip_lift=hop(lt, 1.45, 45)), ()
        if lt < 2.9:                                   # sale corriendo
            return self.tr_run.pose(lt, self.B.copy(x=395, expr="asustado")), ()
        crouch = pose("agachado", self.B.copy(x=395), expr="nervioso", look_x=0.8, torso=10, head=8)
        if lt < 3.3:
            return crouch, ()
        jj = world_joints(crouch)                      # se señala la camiseta escondido
        return reach(crouch.copy(hand_r="dedo", look_y=0.8, look_x=0.2), "r",
                     (jj["neck"][0] + 6, jj["neck"][1] + 45)), ARM_R

    def jx(self, lt):
        return world_joints(self.jager(lt)[0])["hip"][0]

    def cat(self, lt):
        rise = ease_out(win(lt, 0.3, 1.5))
        eyes = win(lt, 1.4, 1.6)
        if 3.75 < lt < 3.9:
            eyes = 0.1
        look = max(-1.0, min(1.0, (self.jx(lt) - 1280) / 500))
        lunge = back(win(lt, 2.2, 2.55)) * (1 - 0.7 * win(lt, 3.0, 4.0))
        return rise, eyes, -6 * lunge, 1 + 0.2 * lunge, look

    def paw_y(self, lt):
        down = ease_out(win(lt, 2.3, 2.55)) * (1 - ease(win(lt, 2.85, 3.3)))
        return lerp(-200, 760, down)

    def cam(self, lt):
        sh = 18 * win(lt, 2.5, 2.58) * (1 - win(lt, 2.58, 3.1)) + 6 * win(lt, 2.9, 2.95) * (1 - win(lt, 2.95, 3.2))
        return 960, 540, 1.0 + 0.05 * ease(win(lt, 0, 4.5)), shake_offset(lt, sh, 3)

    def bg(self, ctx, lt):
        F.islandia(ctx, lt, *self.cat(lt))

    def mid(self, ctx, lt, jp):
        if 2.25 < lt < 3.35:                           # zarpazo donde estaba Jager
            P.paw(ctx, 900, self.paw_y(lt), 1.0)
            P.sparks(ctx, 900, 860, win(lt, 2.55, 2.95), 14, 3, (0.9, 0.95, 1), 220)

    def front(self, ctx, lt, jp):
        P.snowman(ctx, 300, 905, 1.0, lt, win(lt, 2.9, 3.0) * (1 - win(lt, 3.0, 3.6)))

    def fg(self, ctx, lt):
        ctx.set_source_rgba(0.04, 0.06, 0.22, 0.22)
        ctx.paint()
        F.islandia_fg(ctx, lt)

    def ui(self, ctx, lt, jp):
        chip(ctx, "ISLANDIA", "Jólakötturinn · el Gato de Navidad", 60, 60, win(lt, 0.2, 1.0), 700)
        pop_text(ctx, "¡ÑAM!", 1250, 300, win(lt, 2.55, 3.2), 130, GOLD, 12, -8)
        pop_text(ctx, "¿ROPA NUEVA?", 640, 300, win(lt, 3.35, 4.0), 64, (1, 1, 1), 10, 4)


# =============================================================================
# 3. PAPÁ NOEL — choca la mano con Jager y luego le hace rayos X con un mando
# =============================================================================
class Santa(Scene):
    t0, t1, trans = 10.4, 12.7, "zoom"
    B = Pose(x=820, ground=900, scale=1.9)
    tr = Trayecto([(0.25, 640), (0.7, 820)])
    MEET = (1015, 470)

    def santa(self, lt):
        p = Pose(x=1250, ground=900, scale=2.0, facing=0, expr="feliz")
        if lt < 0.55:
            p = pose("saludo_doble", p)
            w = math.sin(lt * 12) * 18
            return p.copy(arm_r_lo=p.arm_r_lo + w, arm_l_lo=p.arm_l_lo - w)
        if lt < 1.2:
            return reach(pose("saludo", p), "l", self.MEET).copy(hip_lift=hop(lt, 0.8, 25, 0.25))
        if lt < 1.62:
            return pose("presentar", p)
        return pose("sorpresa", p)

    def jager(self, lt):
        if lt < 0.7:
            return self.tr.pose(lt, self.B.copy(x=640, expr="picaro")), ()
        if lt < 1.2:                                   # ¡choca esos cinco!
            p = reach(self.B.copy(expr="feliz", hand_r="abierta"), "r", self.MEET)
            return p.copy(hip_lift=hop(lt, 0.8, 25, 0.25)), ARM_R
        if lt < 1.65:                                  # saca el mando y apunta
            return pose("senalar", self.B, hand_r="puno", expr="picaro", look_x=1), ()
        return pose("flipando", self.B, look_x=0.8), ()

    def cam(self, lt):
        sh = 6 * win(lt, 0.85, 0.9) * (1 - win(lt, 0.9, 1.2))
        return lerp(960, 1040, ease(win(lt, 0, 2.3))), 540, 1.0 + 0.08 * ease(win(lt, 0, 2.3)), shake_offset(lt, sh)

    def bg(self, ctx, lt):
        F.escenario_rojo(ctx, lt)

    def mid(self, ctx, lt, jp):
        p = self.santa(lt)
        if lt > 1.65:
            ctx.set_source_rgba(0.1, 0.9, 0.6, 0.18 + 0.1 * math.sin(lt * 30))
            ctx.rectangle(1000, 300, 520, 620); ctx.fill()
            draw_extra(ctx, p, "esqueleto")
        else:
            draw_extra(ctx, p, "santa")

    def front(self, ctx, lt, jp):
        P.sparks(ctx, *self.MEET, win(lt, 0.85, 1.25), 14, 1, GOLD, 150)
        if 1.2 < lt < 2.3:
            x, y, a = P.hand_frame(world_joints(jp), "r")
            P.remote(ctx, x, y, a, 1.4, pressed=1.55 < lt < 1.75)
        if 1.6 < lt < 1.75:
            x, y, a = P.hand_frame(world_joints(jp), "r")
            ctx.move_to(x + 60, y); ctx.line_to(1250, 600)
            ctx.set_source_rgba(0.4, 1, 0.8, 0.8); ctx.set_line_width(8); ctx.stroke()

    def ui(self, ctx, lt, jp):
        chip(ctx, "PAPÁ NOEL", "el señor gordo de rojo", 60, 60, win(lt, 0.15, 0.9))
        pop_text(ctx, "¡CHOCA!", 1015, 300, win(lt, 0.85, 1.3) * (lt < 1.5), 80, GOLD, 10, -6)
        if lt > 1.65:
            pop_text(ctx, "RAYOS X", 1250, 230, win(lt, 1.65, 2.0), 64, (0.4, 1, 0.75), 10, -4)
        flash(ctx, W, H, 0.7 * (1 - win(lt, 1.62, 1.85)) * (lt > 1.62), (0.6, 1, 0.8))


# =============================================================================
# 4. MAPA — Jager, gigante sobre el mapa, empuja el barco de Myra a Bari
# =============================================================================
class Mapa(Scene):
    t0, t1, trans = 12.7, 14.7, "whip"
    B = Pose(x=1500, ground=1075, scale=2.1)

    def ship(self, lt):
        return F.route_at(ease(win(lt, 0.3, 1.8)))

    def jager(self, lt):
        sx, sy, _ = self.ship(lt)
        off = lerp(210, 150, win(lt, 0.3, 1.8))
        x0 = F.route_at(0)[0] + 210
        x = sx + off
        if lt < 1.85:
            ph = walk_phase_for(abs(x - x0), scale=self.B.scale)
            moving = 0.3 < lt < 1.8
            p = walk(self.B.copy(x=x, expr="hablando"), ph, -1) if moving else \
                self.B.copy(x=x, facing=-1, expr="picaro")
            return reach(p.copy(hand_l="dedo"), "l", (sx + 40, sy - 20)), ARM_L
        return pose("celebrar", self.B.copy(x=x), hip_lift=hop(lt, 1.85, 60, 0.35)), ()

    def bg(self, ctx, lt):
        F.mapa(ctx, lt, ease(win(lt, 0.3, 1.8)), (win(lt, 0.0, 0.6), win(lt, 1.6, 2.0)))

    def ui(self, ctx, lt, jp):
        chip(ctx, "DE MYRA A BARI", "los restos viajan en barco", 60, 60, win(lt, 0.1, 0.8))
        stamp(ctx, "1087", 1660, 200, win(lt, 0.5, 1.2), 100, RED, 8, "el gran robo")


# =============================================================================
# 5. CRIPTA — Jager espía, grita, los marineros huyen y él recoge el hueso
# =============================================================================
class Cripta(Scene):
    t0, t1, trans = 14.7, 18.05, "whip"
    B = Pose(x=700, ground=870, scale=1.9)
    tr_out = Trayecto([(0.8, 430), (1.3, 700)])
    tr_bone = Trayecto([(1.85, 700), (2.15, 830)])
    BONE_LAND = (960, 852)
    box_pos = (1150, 760)

    def sailors(self, lt):
        if lt < 1.35:                                  # se escabullen con el cofre
            ph = lt * 0.9
            x = 1500 - walk_offset(ph, scale=1.6)
            f = walk(Pose(x=x, ground=870, scale=1.6), ph, -1)
            b = walk(Pose(x=x + 230, ground=870, scale=1.6), ph + 0.5, -1)
            f = f.copy(arm_l_up=40, arm_l_lo=10, arm_r_up=40, arm_r_lo=10)
            b = b.copy(arm_l_up=-40, arm_l_lo=-10, arm_r_up=-40, arm_r_lo=-10)
            return f, b, True
        x0 = 1500 - walk_offset(1.35 * 0.9, scale=1.6)
        if lt < 1.65:                                  # se quedan de piedra
            f = pose("sorpresa", Pose(x=x0, ground=870, scale=1.6, facing=0, expr="sorprendido"))
            b = pose("sorpresa", Pose(x=x0 + 230, ground=870, scale=1.6, expr="sorprendido"))
            return f, b, False
        ph = (lt - 1.65) * 1.6                         # huyen corriendo
        d = walk_offset(ph, "run", scale=1.6)
        f = run(Pose(x=x0 + d, ground=870, scale=1.6, expr="asustado"), ph, 1)
        b = run(Pose(x=x0 + 230 + d, ground=870, scale=1.6, expr="asustado"), ph + 0.5, 1)
        return f, b, False

    def jager(self, lt):
        if lt < 0.8:                                   # espía detrás de la columna
            return Pose(x=430, ground=870, scale=1.9, torso=12, head=12, look_x=1.0,
                        expr="flipando"), ()
        if lt < 1.3:
            return self.tr_out.pose(lt, self.B.copy(expr="enfadado")), ()
        if lt < 1.85:
            return pose("llamar", self.B), ()
        if lt < 2.15:
            return self.tr_bone.pose(lt, self.B.copy(x=830, expr="picaro")), ()
        if lt < 2.37:                                  # se agacha a cogerlo
            p = pose("agachado", self.B.copy(x=830), expr="picaro", look_y=0.9)
            return reach(p, "r", (self.BONE_LAND[0] - 20, self.BONE_LAND[1] - 8)), ARM_R
        p = self.B.copy(x=830, expr="chulo")           # lo levanta: «literal»
        hy = world_joints(p)["head"][1]
        return reach(p, "r", (900, hy - 40)), ARM_R

    def bone_flight(self, lt):
        """Hueso que sale volando del cofre al soltarlo."""
        u = win(lt, 1.6, 1.95)
        x0, y0 = self.box_pos
        x = lerp(x0, self.BONE_LAND[0], u)
        y = lerp(y0, self.BONE_LAND[1], u) - math.sin(math.pi * u) * 160
        return x, y, u * 540

    def cam(self, lt):
        z = 1.0 + 0.04 * ease(win(lt, 0, 2.3))
        if lt > 2.37:
            k = ease_out(win(lt, 2.37, 2.55))
            j = world_joints(self.jager(lt)[0])["head"]
            return lerp(960, j[0] + 100, k), lerp(540, j[1] + 40, k), lerp(z, 1.7, k), \
                shake_offset(lt, 8 * (1 - win(lt, 2.4, 2.8)))
        return 960, 540, z, (0, 0)

    def bg(self, ctx, lt):
        F.cripta(ctx, lt, 1.0)

    def mid(self, ctx, lt, jp):
        f, b, carrying = self.sailors(lt)
        jf, jb = world_joints(f), world_joints(b)
        draw_extra(ctx, b, "marinero2")
        if carrying or lt < 1.6:
            self.box_pos = ((jf["hand_r"][0] + jb["hand_l"][0]) / 2, jf["hand_r"][1] - 40)
            carry_box(ctx, jf["hand_r"], jb["hand_l"])
        else:                                          # cofre caído en el suelo
            bx = getattr(self, "box_pos", (1200, 700))[0]
            carry_box(ctx, (bx - 70, 840), (bx + 70, 840))
        draw_extra(ctx, f, "marinero")
        if 1.6 < lt < 2.3:
            x, y, a = self.bone_flight(lt)
            P.bone(ctx, x, y, a, 1.1)

    def front(self, ctx, lt, jp):
        P.column(ctx, 430, 140, 880, 120)
        if lt >= 2.3:
            P.bone_en_mano(ctx, world_joints(jp), "r", 1.2)

    def ui(self, ctx, lt, jp):
        chip(ctx, "BARI, ITALIA", "basílica de San Nicolás", 60, 60, win(lt, 0.15, 0.9))
        pop_text(ctx, "shhh...", 1300, 420, win(lt, 0.3, 0.9) * (lt < 1.3), 54, (1, 1, 1), 8, -6)
        pop_text(ctx, "¡EH!", 700, 220, win(lt, 1.35, 1.7) * (lt < 2.0), 110, GOLD, 12, -8)
        stamp(ctx, "LITERAL.", 1350, 560, win(lt, 2.4, 3.0), 120, RED, -6)


# =============================================================================
# 6. MÓVIL — Jager toca la pantalla: corazones y «me gusta»
# =============================================================================
TAPS = [(0.45, (1260, 520)), (1.05, (1180, 650)), (1.65, (1300, 430))]


class Insta(Scene):
    t0, t1, trans = 18.05, 21.95, "whip_left"
    B = Pose(x=990, ground=900, scale=1.9)

    def jager(self, lt):
        for t0, pt in TAPS:
            if t0 - 0.15 < lt < t0 + 0.2:              # estira el dedo y toca
                rest = pose("presentar", self.B, expr="feliz", look_x=0.9)
                k = ease(win(lt, t0 - 0.15, t0)) * (1 - ease(win(lt, t0 + 0.05, t0 + 0.2)))
                tap = reach(self.B.copy(hand_r="dedo", expr="feliz", look_x=0.9), "r", pt)
                return mix_pose(rest, tap, k).copy(hand_r="dedo"), ARM_R
        if lt < 2.4:
            return pose("presentar", self.B, expr="feliz", look_x=0.9), ()
        return pose("encogerse", self.B, expr="picaro"), ()

    def likes(self, lt):
        return int(1200 + sum(3100 * ease(win(lt, t0, t0 + 0.4)) for t0, _ in TAPS) + 300 * lt)

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 0)
        F.phone(ctx, lt, 0, likes=self.likes(lt))

    def mid(self, ctx, lt, jp):
        for t0, (x, y) in TAPS:
            P.tap_ripple(ctx, x, y, win(lt, t0, t0 + 0.5))
            u = win(lt, t0, t0 + 1.0)
            if 0 < u < 1:
                for k in range(5):
                    a = -math.pi / 2 + (k - 2) * 0.45
                    heart(ctx, x + math.cos(a) * 160 * u, y + math.sin(a) * 200 * u - 40 * u,
                          16 + 8 * (1 - u), alpha=1 - u)

    def ui(self, ctx, lt, jp):
        chip(ctx, "LA NAVIDAD «PERFECTA»", "con filtro", 60, 60, win(lt, 0.15, 0.9), 720)


class InstaReal(Scene):
    t0, t1, trans = 21.95, 23.65, "glitch"
    B = Pose(x=990, ground=900, scale=1.9)

    def jager(self, lt):
        if lt < 0.3:                                   # puñetazo al móvil
            return reach(self.B.copy(hand_r="puno", expr="enfadado"), "r", (1170, 520)), ARM_R
        p = reach(self.B.copy(hand_r="dedo", expr="picaro", look_x=-0.3), "r", (1150, 470))
        return p, ARM_R

    def cam(self, lt):
        return 960, 540, 1.05, shake_offset(lt, 9 * (1 - win(lt, 0, 0.6)), 9)

    def bg(self, ctx, lt):
        F.salon(ctx, lt, 1)
        ctx.save()
        ctx.translate(*shake_offset(lt, 14 * (1 - win(lt, 0.05, 0.5)), 2))
        F.phone(ctx, lt, 1, likes=0)
        ctx.restore()

    def front(self, ctx, lt, jp):
        P.sparks(ctx, 1170, 520, win(lt, 0.15, 0.55), 12, 4, (1, 0.4, 0.4), 160)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "LA DE VERDAD", 560, 170, win(lt, 0.15, 0.6), 96, RED, 12, -5)


# =============================================================================
# 7. PLATÓ — Jager baja una palanca y empuja el turbiómetro hasta reventarlo
# =============================================================================
class Plato(Scene):
    t0, t1, trans = 23.65, 27.45, "whip"
    B = Pose(x=560, ground=900, scale=2.0)
    LEVER = (470, 690, 0.75)
    METER = (1000, 560, 820, 70)
    tr = Trayecto([(0.85, 560), (1.5, 880)])

    def lever_ang(self, lt):
        return 90 * ease(win(lt, 0.3, 0.65)) * (1 - ease(win(lt, 1.2, 1.6)))

    def fill(self, lt):
        return ease(win(lt, 1.55, 3.4))

    def knob(self, lt):
        x, y, s = self.LEVER
        r = math.radians(-60 + self.lever_ang(lt) * 1.2)
        return x + math.sin(r) * 170 * s, y - math.cos(r) * 170 * s

    def number(self, lt):
        return 10 - int(9 * win(lt, 0.5, 2.0) - 1e-6) if lt > 0.5 else 10

    def jager(self, lt):
        if lt < 0.85:                                  # agarra la palanca
            k = ease(win(lt, 0.05, 0.3))
            rest = pose("contar", self.B, expr="hablando")
            grab = reach(self.B.copy(hand_l="puno", expr="hablando", look_x=-0.6), "l",
                         self.knob(lt))
            return mix_pose(rest, grab, k).copy(hand_l="puno"), ARM_L
        if lt < 1.5:
            return self.tr.pose(lt, self.B.copy(x=880, expr="hablando")), ()
        if lt < 3.45:                                  # empuja la barra
            x0, y0, w, h = self.METER
            fx = x0 + w * self.fill(lt)
            ph = walk_phase_for(max(0, fx - 120 - 880), scale=self.B.scale)
            moving = 1.6 < lt < 3.35
            base = self.B.copy(x=max(880, fx - 120), expr="hablando")
            p = walk(base, ph, 1) if moving else base.copy(facing=1)
            return reach(p.copy(hand_r="abierta"), "r", (fx + 10, y0 + h / 2)), ARM_R
        x0, y0, w, h = self.METER                      # ¡revienta! salta hacia atrás
        p = pose("miedo", self.B.copy(x=x0 + w - 120), look_x=0.9)
        return p.copy(hip_lift=hop(lt, 3.45, 45, 0.35)), ()

    def cam(self, lt):
        sh = 10 * win(lt, 3.42, 3.5) * (1 - win(lt, 3.5, 3.8)) + 4 * win(lt, 0.6, 0.65) * (1 - win(lt, 0.65, 0.9))
        return 960, 540, 1.0 + 0.05 * ease(win(lt, 0, 3.8)), shake_offset(lt, sh, 4)

    def bg(self, ctx, lt):
        F.plato(ctx, lt, 0.0, self.number(lt))
        x, y, w, h = self.METER
        ctx.save()
        ctx.rectangle(0, 700, W, 200)                  # tapa el medidor del fondo
        ctx.set_source_rgb(0.12, 0.06, 0.15); ctx.fill()
        ctx.restore()
        from jager.fx import rounded, text_center
        rounded(ctx, x, y, w, h, 35); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.fill()
        u = self.fill(lt)
        if u > 0:
            g = cairo.LinearGradient(x, 0, x + w, 0)
            g.add_color_stop_rgb(0, 0.3, 0.85, 0.45)
            g.add_color_stop_rgb(0.5, 0.98, 0.80, 0.25)
            g.add_color_stop_rgb(1, 0.90, 0.12, 0.15)
            ctx.save(); rounded(ctx, x, y, w, h, 35); ctx.clip()
            ctx.rectangle(x, y, w * u, h); ctx.set_source(g); ctx.fill(); ctx.restore()
        rounded(ctx, x, y, w, h, 35); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(4); ctx.stroke()
        text_center(ctx, "TURBIÓMETRO", x + w / 2, y - 40, 38, (1, 1, 1), "Inter Display")
        text_center(ctx, "menos turbio", x + 110, y + h + 34, 28, (0.75, 0.95, 0.8), bold=False)
        text_center(ctx, "más heavy", x + w - 90, y + h + 34, 28, (1, 0.6, 0.6), bold=False)
        lx, ly, s = self.LEVER
        P.lever(ctx, lx, ly, self.lever_ang(lt), lt, s)

    def front(self, ctx, lt, jp):
        x, y, w, h = self.METER
        P.sparks(ctx, x + w, y + h / 2, win(lt, 3.4, 3.9), 18, 5, (1, 0.5, 0.2), 230)
        P.sparks(ctx, *self.knob(lt), win(lt, 0.6, 0.9), 8, 6, GOLD, 90)

    def ui(self, ctx, lt, jp):
        pop_text(ctx, "10 SECRETOS OSCUROS", 960, 140, win(lt, 0.15, 0.6), 96, GOLD, 12, -2)
        pop_text(ctx, "¡BOOM!", 1700, 400, win(lt, 3.45, 3.9), 110, RED, 12, 8)


# =============================================================================
# 8. CALENDARIO — cae a su lado, lo rodea con rotulador y lo agrieta
# =============================================================================
class Calendario(Scene):
    t0, t1, trans = 27.45, TOTAL, "flash"
    B = Pose(x=1000, ground=900, scale=2.2)
    CAL = (1300, 470, 0.65)
    MS = 1.5                                            # tamaño del rotulador

    def cal_y(self, lt):
        return lerp(-520, self.CAL[1], back(win(lt, 0.95, 1.5), 1.3))

    def circle_pt(self, u):
        x, y, s = self.CAL
        a = -2.2 + 2 * math.pi * 1.08 * ease(u)
        return x + math.cos(a) * 190 * s, y + 70 * s + math.sin(a) * 150 * s

    def jager(self, lt):
        if lt < 1.5:
            return pose("senalar_arriba", self.B, expr="picaro", look_y=-1), ()
        if lt < 1.85:                                   # susto cuando cae
            return pose("miedo", self.B, look_x=1).copy(hip_lift=hop(lt, 1.5, 50, 0.3)), ()
        if lt < 2.85:                                   # dibuja el círculo
            u = win(lt, 1.9, 2.7)
            return reach(self.B.copy(hand_r="puno", expr="hablando", look_x=1), "r",
                         self.circle_pt(u), tool=P.MARKER_TIP * self.MS / self.B.scale), ARM_R
        if lt < 3.55:
            return pose("explicar", self.B, expr="hablando"), ()
        if lt < 3.8:                                    # toca el 25 con el rotulador
            x, y, s = self.CAL
            return reach(self.B.copy(hand_r="puno", expr="picaro", look_x=1), "r",
                         (x - 30, y + 30), tool=P.MARKER_TIP * self.MS / self.B.scale), ARM_R
        return pose("chulo", self.B), ()

    def cam(self, lt):
        if lt > 4.4:
            k = ease(win(lt, 4.4, 5.6))
            j = world_joints(self.jager(lt)[0])["head"]
            return lerp(960, j[0] + 60, k), lerp(540, j[1] + 40, k), lerp(1.0, 2.2, k), (0, 0)
        sh = 12 * win(lt, 1.45, 1.55) * (1 - win(lt, 1.55, 2.0)) + 10 * win(lt, 3.65, 3.75) * (1 - win(lt, 3.75, 4.3))
        return 960, 540, 1.0, shake_offset(lt, sh, 5)

    def bg(self, ctx, lt):
        F.fondo_oscuro(ctx, lt, win(lt, 3.6, 4.4))
        x, _, s = self.CAL
        F.calendar(ctx, x, self.cal_y(lt), s, lt, win(lt, 1.9, 2.7), win(lt, 3.65, 4.3))

    def front(self, ctx, lt, jp):
        if 1.85 < lt < 4.4:                             # rotulador apuntando a la punta
            jj = world_joints(jp)
            hx, hy, _ = P.hand_frame(jj, "r")
            if lt < 2.85:
                tx, ty = self.circle_pt(win(lt, 1.9, 2.7))
            elif 3.55 < lt < 3.8:
                tx, ty = self.CAL[0] - 30, self.CAL[1] + 30
            else:
                tx, ty = hx + 80, hy - 40
            P.marker(ctx, hx, hy, math.degrees(math.atan2(ty - hy, tx - hx)), self.MS)
        P.sparks(ctx, self.CAL[0], self.CAL[1] + 30, win(lt, 3.65, 4.0), 12, 8, (1, 1, 1), 160)

    def ui(self, ctx, lt, jp):
        stamp(ctx, "Nº 1", 1640, 160, win(lt, 2.0, 2.6), 90, RED, 10)
        vignette(ctx, W, H, 0.35 + 0.5 * win(lt, 3.6, 5.4))
        if lt > 5.55:
            ctx.set_source_rgba(0, 0, 0, win(lt, 5.55, 5.75)); ctx.paint()
            pop_text(ctx, "NO TE VA A GUSTAR...", 960, 540, win(lt, 5.6, 5.9), 92, RED, 0)


SCENES = [Boston(), Islandia(), Santa(), Mapa(), Cripta(), Insta(), InstaReal(), Plato(),
          Calendario()]


# =============================================================================
def scene_at(t):
    for i, s in enumerate(SCENES):
        if s.t0 <= t < s.t1:
            return i
    return len(SCENES) - 1


def render(sc, lt, jp, surf):
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    cx, cy, z, sh = sc.cam(lt)
    ctx.save()
    camera(ctx, W, H, cx, cy, z, 0, sh)
    sc.bg(ctx, lt)
    sc.mid(ctx, lt, jp)
    shadow(ctx, world_joints(jp)["hip"][0], jp.ground + 4,
           120 * jp.scale / 1.9 / (1 + jp.hip_lift / 150))
    draw_jager(ctx, jp)
    sc.front(ctx, lt, jp)
    sc.fg(ctx, lt)
    ctx.restore()
    sc.ui(ctx, lt, jp)


def main():
    wav = os.path.splitext(OUT)[0] + "_mezcla.wav"
    V2.VOICE = VOICE
    V2.build_audio(wav)
    track = mouth_track(VOICE, FPS)
    anim = Animador()
    last = {}
    cur = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    prev = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    vw = VideoWriter(OUT, W, H, FPS, audio=wav)
    last_i = -1
    for f in range(int(TOTAL * FPS)):
        t = f / FPS
        i = scene_at(t)
        sc = SCENES[i]
        lt = t - sc.t0
        if i != last_i:
            anim.cut()
            last_i = i
        target, exact = sc.jager(lt)
        m = float(track[f]) if f < len(track) else 0.0
        jp = anim.step(target.copy(mouth_open=m), 1 / FPS, exact)
        last[i] = jp
        render(sc, lt, jp, cur)
        out = vw.context()
        if lt < TR and sc.trans != "open" and i > 0:
            ps = SCENES[i - 1]
            render(ps, t - ps.t0, last.get(i - 1, jp), prev)
            u = lt / TR
            if sc.trans == "whip":
                whip(out, prev, cur, u, W, 1)
            elif sc.trans == "whip_left":
                whip(out, prev, cur, u, W, -1)
            elif sc.trans == "zoom":
                zoom_through(out, prev, cur, u, W, H)
            elif sc.trans == "glitch":
                glitch(out, cur if u > 0.5 else prev, t, 1 - abs(u - 0.5) * 2 + 0.3, W, H, f)
            elif sc.trans == "flash":
                out.set_source_surface(cur if u > 0.5 else prev, 0, 0); out.paint()
                flash(out, W, H, 1 - abs(u - 0.5) * 2)
        else:
            out.set_source_surface(cur, 0, 0)
            out.paint()
            if sc.trans == "open" and lt < 0.25:
                out.set_source_rgba(0, 0, 0, 1 - lt / 0.25); out.paint()
        vw.write()
    vw.close()
    print("ok", OUT)


if __name__ == "__main__":
    main()
