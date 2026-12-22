"""Short c1 · ¿Por qué se te arrugan los dedos en el agua? (L1 cuerpo · Short A, mismo día que el largo).

Fórmula «puerta viral» (Muse, 22-12 15:00): UN SOLO MUNDO (el baño de Jager), 0 cortes de escena; solo se mueve la cámara.
Fotograma 0: la mano arrugada revienta del agua con salpicadura. Todo lo que se dice se ve en <0,3 s; las cifras se cuentan
en pantalla. El final vuelve a hundir la mano en la bañera, y el fotograma 0 la hace salir otra vez (bucle).
"""
import math

from jager import Pose, pose
from jager.fx import ease, lerp, text_center
from sn_cuerpo import R, CAM, DARK, MUSIC, RED, WHITE, YEL, S, V, cierre, esc, pop, st, win  # noqa: F401

FORMATO = "palabra"
MUSIC_GAIN = 0.18                    # puerta viral (Muse 22-12): música al 18 %, nunca tapa la voz

HX, HY = 1135, 440                   # la mano gigante, sobre la bañera
CAMP = (1120, 470, 1.75)             # cámara metida en la mano


def mundo(tm):
    T = R(tm)
    t_no, t_si, t_es, t_ci, t_en = T("No es"), T("si el"), T("Es tu"), T("cierra"), T("En dos")
    t_los, t_como, t_otro, t_dis = T("los dedos arrugados"), T("Como"), T("Otro"), T("¿Diseño")
    t_y, t_loop = T("Y mándaselo"), T(("por qué se te arrugan", 1))
    t_doce = T("un doce")
    end = tm.end

    def k(t, a, b):
        return ease(win(t, a, b))

    def cam(t):
        u = k(t, t_ci - 0.15, t_ci + 0.35) * (1 - k(t, t_en - 0.2, t_en + 0.3))
        return (lerp(CAM[0], CAMP[0], u), lerp(CAM[1], CAMP[1], u), lerp(CAM[2], CAMP[2], u))

    def bg(c, t):
        V.bano(c, t)
        V.tina(c, 1180, 900, 0.75, t)

    def jager(t):
        if t < t_no:
            name, ex = "sorpresa", "flipando"
        elif t < t_si:
            name, ex = "stop", "sorprendido"
        elif t < t_es:
            name, ex = "senalar", "sorprendido"
        elif t < t_en:
            name, ex = "senalar_arriba", "flipando"
        elif t < t_los:
            name, ex = "agachado", "pensativo"
        elif t < t_como:
            name, ex = "celebrar", "estrella"
        elif t < t_otro:
            name, ex = "mirar_lejos", "sorprendido"
        elif t < t_dis:
            name, ex = "encogerse", "pensativo"
        elif t < t_y:
            name, ex = "pensando", "pensativo"
        elif t < t_loop:
            name, ex = "senalar", "picaro"
        else:
            name, ex = "sorpresa", "flipando"
        return pose(name, Pose(x=840, ground=900, scale=1.45), expr=ex)

    def hand_y(t):
        # sale del agua en el fotograma 0 (rebote) y se vuelve a hundir al final para el bucle
        up = 1 - math.exp(-9 * t) * math.cos(10 * t) if t < 1.2 else 1.0
        down = k(t, end - 0.45, end + 0.25)
        return HY + 300 * (1 - up) + 380 * down

    def wrinkle(t):
        if t_si <= t < t_es:                      # nervio cortado: la piel se alisa
            return 1 - k(t, t_si + 0.9, t_si + 1.5)
        if t_es <= t < t_en:                      # la orden del cerebro la vuelve a arrugar
            return k(t, t_ci, t_ci + 2.0)
        return 1.0

    def splash(c, t, t0, n=14, spd=900):
        u = t - t0
        if not 0 <= u < 0.9:
            return
        for i in range(n):
            a = -math.pi / 2 + (i - n / 2) * 0.16
            x = HX + math.cos(a) * spd * u * (0.6 + 0.4 * (i % 3) / 2)
            y = 760 + math.sin(a) * spd * u + 1100 * u * u
            c.arc(x, y, max(2, 14 - 10 * u), 0, 6.3); c.set_source_rgba(*V.WATER, 1 - u); c.fill()

    def mid(c, t, jp):
        # canicas: del agua al cuenco, contadas
        if t_en <= t < t_otro:
            V.cuenco(c, 990, 880, 0.75, 3 + int(5 * k(t, t_en, t_como)))
            if t < t_como:
                for i in range(2):
                    u = ((t - t_en) * 0.9 + i / 2) % 1
                    V.canica(c, lerp(1150, 990, u), 800 - 160 * math.sin(math.pi * u), 20,
                             ((0.3, 0.6, 0.95), (0.95, 0.4, 0.3))[i])

    def front(c, t, jp):
        # lluvia dentro del baño (ruedas de lluvia)
        if t_como <= t < t_otro:
            for i in range(26):
                x = 730 + (i * 53) % 570; y = (i * 97 + t * 1400) % 1100
                c.move_to(x, y); c.line_to(x - 8, y + 40); c.set_source_rgba(0.6, 0.8, 1, 0.7); c.set_line_width(4); c.stroke()
            V.rueda(c, 910, 340, 0.5 * pop(t - t_como), t, 1.0)
        # la mano (el objeto del vídeo, siempre en pantalla)
        hy = hand_y(t)
        cut = k(t, t_si + 0.4, t_si + 0.8) if t_si <= t < t_es else 0.0
        V.mano(c, HX, hy, 0.6, wrinkle(t), -0.12, 1.0 if t_si <= t < t_es else 0.0, cut)
        splash(c, t, 0.0)
        splash(c, t, end - 0.35, 10, 600)
        # gotas que resbalan: «no es que se empapen»
        if t_no <= t < t_si:
            for i in range(5):
                u = ((t - t_no) * 1.2 + i / 5) % 1
                c.arc(HX - 90 + i * 45, hy - 120 + 300 * u, 10, 0, 6.3); c.set_source_rgba(*V.WATER, 1 - u); c.fill()
        # el cerebro manda la orden
        if t_es <= t < t_en:
            u = pop(t - t_es)
            V.cerebro(c, 860, 250, 0.42 * u)
            v = k(t, t_es + 0.3, t_ci)
            c.move_to(930, 270); c.line_to(lerp(930, HX - 20, v), lerp(270, hy - 60, v))
            c.set_source_rgb(1, 0.85, 0.2); c.set_line_width(10); c.stroke()
        # cifras contadas en pantalla
        if t_en <= t < t_los:
            n = int(lerp(1990, 2013, k(t, t_en, t_en + 0.7)))
            text_center(c, str(n), 910, 330, 110, WHITE, "Inter Display", outline=12)
        if t_doce - 0.1 <= t < t_dis and not (t_como <= t < t_otro):
            n = int(round(12 * k(t, t_doce - 0.1, t_doce + 0.6)))
            text_center(c, f"+{n} %", 910, 330, 110, YEL, "Inter Display", outline=12)
            if t >= t_otro:
                u = k(t, t_otro + 0.3, t_otro + 0.6)
                c.move_to(780, 270); c.line_to(780 + 260 * u, 270 + 110 * u)
                c.set_source_rgb(*RED); c.set_line_width(18); c.stroke()

    return mid, front, cam, bg, jager


def escenas(tm):
    mid, front, cam, bg, jager = mundo(tm)
    return [esc(tm, 0.0, tm.end + 1, cam, bg, jager, mid=mid, front=front,
                sfx=[(0.0, S.stamp_hit(), 0.6), (0.02, S.whoosh(0.4), 0.6)])]


def overlays(tm):
    T = R(tm)
    end = tm.end + 1
    return [
        (0.0, T("No es"), st("DEDOS DE PASA", 540, 280, 110, WHITE, -3, RED)),
        (T("No es"), T("si el"), st("NO ES EL AGUA", 540, 290, 100, YEL, 3, DARK)),
        (T("si el"), T("Es tu"), st("NERVIO CORTADO = SIN ARRUGAS", 540, 290, 58, WHITE, -3, RED)),
        (T("Es tu"), T("cierra"), st("ES UNA ORDEN", 540, 290, 100, YEL, 3, DARK)),
        (T("cierra"), T("En dos"), st("LA YEMA ENCOGE", 540, 290, 96, WHITE, -3, DARK)),
        (T("Como"), T("Otro"), st("RUEDAS DE LLUVIA", 540, 290, 96, YEL, 3, DARK)),
        (T("Otro"), T("¿Diseño"), st("OTRO ESTUDIO: NO SE REPITIÓ", 540, 290, 58, WHITE, -3, DARK)),
    ] + cierre(T, end, ["¿DISEÑO", "O CASUALIDAD?"], "¿Diseño", "Y mándaselo", ("por qué se te arrugan", 1), hoy=False) + [
        (T(("por qué se te arrugan", 1)), end, st("DEDOS DE PASA", 540, 280, 110, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Es tu"), S.pop(), 0.6), (T("En dos"), S.pop(), 0.6), (T("un doce"), S.pop(900, 1600), 0.6),
            (T("Otro"), S.stamp_hit(), 0.5), (T("¿Diseño"), S.pop(), 0.7), (tm.end - 0.4, S.whoosh(0.4), 0.5)]
