"""Short c1 · ¿Por qué se te arrugan los dedos en el agua? (L1 cuerpo · Short A, mismo día que el largo)."""
from jager.fx import ease, lerp, text_center
from sn_cuerpo import R, CAM, CAMC, DARK, MUSIC, RED, WHITE, YEL, S, V, cierre, esc, j, lab, pop, share, st, win  # noqa: F401

FORMATO = "palabra"


def escenas(tm):
    def hook_bg(c, lt):
        V.bano(c, lt)
        V.tina(c, 1180, 900, 0.75, lt)

    def mano_grande(c, lt, jp):
        V.mano(c, 1135, 440, 0.6, ease(win(lt, 0.2, 1.4)), -0.12)

    hook = dict(cam=CAM, bg=hook_bg, jag=j("senalarse", 840, 900, 1.45, "sorprendido"), front=mano_grande)

    def no_agua(c, lt, jp):
        V.mano(c, 1010, 430, 0.8, 1.0)
        for k in range(5):
            u = (lt * 0.8 + k / 5) % 1
            c.arc(860 + k * 75, 160 + 380 * u, 9, 0, 6.3); c.set_source_rgba(*V.WATER, 1 - u); c.fill()

    def nervio(c, lt, jp):
        V.mano(c, 1010, 430, 0.8, 0.0, 0, 1.0, win(lt, 0.8, 1.2))

    def cerebro(c, lt, jp):
        V.cerebro(c, 1150, 330, 0.55 * pop(lt))
        u = win(lt, 0.4, 1.4)
        c.move_to(1150, 400); c.line_to(1150, 400 + 260 * u); c.set_source_rgb(1, 0.85, 0.2); c.set_line_width(10); c.stroke()

    def yema(c, lt, jp):
        V.yema(c, 1010, 440, 0.95, ease(win(lt, 0.3, 2.0)), lt)

    def canicas(c, lt, jp):
        V.cuenco(c, 1010, 520, 1.2, 8)
        text_center(c, "2013", 1010, 390, 140 * pop(lt) + 1, WHITE, "Inter Display", outline=12)

    def rapido(c, lt, jp):
        V.mano(c, 900, 430, 0.55, 1.0, -0.2)
        for k in range(3):
            x = lerp(980, 1250, ((lt * 1.6) + k / 3) % 1)
            V.canica(c, x, 520 - 60 * k, 26, ((0.3, 0.6, 0.95), (0.95, 0.4, 0.3), (0.4, 0.85, 0.4))[k])

    def rueda(c, lt, jp):
        V.rueda(c, 1010, 430, 1.4, lt, 1.0)

    def tachado(c, lt, jp):
        text_center(c, "+12 %", 1150, 400, 120, WHITE, "Inter Display", outline=12)
        u = win(lt, 0.3, 0.6)
        c.move_to(1040, 320); c.line_to(1040 + 220 * u, 320 + 160 * u); c.set_source_rgb(*RED); c.set_line_width(18); c.stroke()

    def dilema(c, lt, jp):
        V.mano(c, 1150, 520, 0.45, 1.0, 0.2)

    return [
        esc(tm, 0.0, "No es", **hook, sfx=[(0.0, S.stamp_hit(), 0.6)]),
        esc(tm, "No es", "si el", CAMC, lab, None, mid=no_agua),
        esc(tm, "si el", "Es tu", CAMC, lab, None, mid=nervio, sfx=[(0.9, S.stamp_hit(), 0.5)]),
        esc(tm, "Es tu", "cierra", CAM, lab, j("senalar_arriba", 860, 900, 1.45, "flipando"), mid=cerebro),
        esc(tm, "cierra", "En dos", CAMC, lab, None, mid=yema),
        esc(tm, "En dos", "los dedos arrugados", CAM, lambda c, lt: V.cocina(c, lt), None, mid=canicas),
        esc(tm, "los dedos arrugados", "Como", CAM, lambda c, lt: V.cocina(c, lt), None, mid=rapido),
        esc(tm, "Como", "Otro", CAMC, lab, None, mid=rueda),
        esc(tm, "Otro", "¿Diseño", CAM, lab, j("encogerse", 860, 900, 1.45, "pensativo"), mid=tachado, sfx=[(0.3, S.stamp_hit(), 0.5)]),
        esc(tm, "¿Diseño", ("por qué se te arrugan", 1), CAM, lambda c, lt: V.bano(c, lt), j("pensando", 840, 900, 1.45, "pensativo"), mid=dilema),
        esc(tm, ("por qué se te arrugan", 1), tm.end + 1, **hook),
    ]


def overlays(tm):
    T = R(tm)
    end = tm.end + 1
    return [
        (0.0, T("No es"), st("DEDOS DE PASA", 540, 280, 110, WHITE, -3, RED)),
        (T("No es"), T("si el"), st("NO ES EL AGUA", 540, 290, 100, YEL, 3, DARK)),
        (T("si el"), T("Es tu"), st("NERVIO CORTADO = SIN ARRUGAS", 540, 290, 58, WHITE, -3, RED)),
        (T("Es tu"), T("cierra"), st("ES UNA ORDEN", 540, 290, 100, YEL, 3, DARK)),
        (T("cierra"), T("En dos"), st("LA YEMA ENCOGE", 540, 290, 96, WHITE, -3, DARK)),
        (T("En dos"), T("los dedos arrugados"), st("CANICAS MOJADAS", 540, 290, 96, YEL, 3, DARK)),
        (T("los dedos arrugados"), T("Como"), st("+12 % MÁS RÁPIDO", 540, 290, 104, WHITE, -3, RED)),
        (T("Como"), T("Otro"), st("RUEDAS DE LLUVIA", 540, 290, 96, YEL, 3, DARK)),
        (T("Otro"), T("¿Diseño"), st("OTRO ESTUDIO: NO SE REPITIÓ", 540, 290, 58, WHITE, -3, DARK)),
    ] + cierre(T, end, ["¿DISEÑO", "O CASUALIDAD?"], "¿Diseño", "Y mándaselo", ("por qué se te arrugan", 1), hoy=True) + [
        share(T, "Y mándaselo", ("por qué se te arrugan", 1), "MÁNDASELO A QUIEN VIVE EN LA DUCHA"),
        (T("por qué se te arrugan", 1), end, st("DEDOS DE PASA", 540, 280, 110, WHITE, -3, RED)),
    ]


def sfx(tm):
    T = R(tm)
    return [(T("Es tu"), S.pop(), 0.6), (T("En dos"), S.pop(), 0.6), (T("los dedos arrugados"), S.whoosh(0.4), 0.5),
            (T("¿Diseño"), S.pop(), 0.7)]
