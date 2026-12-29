"""Reel T6-03 · «Hay un animal que no puede morir de viejo» (Turritopsis dohrnii, la medusa inmortal: vuelve a pólipo en 1-2 días).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): el fondo marino en penumbra y con luz, la medusa
translúcida (abierta, contraída y encogida), la colonia de pólipos y el reloj de arena que gira al revés. La medusa es una
silueta luminosa hasta «Una medusa»."""
import math
import os

import cairo

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "caja_musica"
CLAVES = ["morir", "viejo", "mayor", "enfermo", "hambre", "bebé", "encoge", "fondo", "días", "cero", "siempre",
          "laboratorio", "diez", "medusa", "diminuta", "uña"]
ES = os.path.join(F3D, "t4_escenarios")
LUZ, OSCURO, LAB = f"{ES}/mar_a", f"{ES}/mar_b", f"{ES}/lab_a"
J = lambda **k: JR(**{**dict(x=820, ground=1975, scale=1.9), **k})


def halo(ctx, x, y, r, a=0.5, col=(1.0, 0.55, 0.8)):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    ctx.save(); ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill(); ctx.restore()


def medusa(ctx, x, y, s, lt, sil=0.0, fr=None, alpha=1.0):
    """Nada latiendo (a/b); sil=1: silueta negra con halo rosa detrás."""
    f = fr or "ab"[int(lt * 2.2) % 2]
    yy = y - 30 * math.sin(lt * 2.2 * math.pi / 2) ** 2
    if sil > 0:
        halo(ctx, x, yy - 120 * s, 260 * s, 0.55 * sil)
    sprite(ctx, f"medusa_{f}", x, yy, s, sil=sil, alpha=alpha)


def reloj(ctx, x, y, s, giro):
    sprite(ctx, "reloj_arena_a", x, y, s, rot=giro)


def bebes(ctx, lt, t0=0.0):
    for k in range(5):
        u = lt - t0 - k * 0.3
        if u > 0:
            medusa(ctx, 250 + k * 70 + 25 * math.sin(u * 2 + k), 1650 - u * 170, 0.42, u + k, alpha=min(1, u * 2))


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · gancho: una silueta luminosa en la penumbra; un reloj de arena que gira al revés
        S(0.0, "Cuando", OSCURO,
          cam=lambda self, lt: (lerp(540, 520, ease(lt / 2.9)), lerp(1250, 1200, ease(lt / 2.9)), lerp(1.2, 1.12, ease(lt / 2.9))),
          jager=lambda self, lt: (pose("sorpresa", J(), expr="sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (medusa(ctx, 380, 1520, 1.9, lt, sil=1.0), reloj(ctx, 620, 1800, 0.9, -math.pi * ease(win(lt % 2.0, 1.2, 1.8))))),
        # 1 · «Cuando se hace mayor, o se pone enfermo, o pasa hambre,» — se encoge y se apaga
        S("Cuando", "en vez", OSCURO,
          barrido=1,
          cam=lambda self, lt: (540, lerp(1250, 1300, ease(lt / 3.8)), lerp(1.15, 1.22, ease(lt / 3.8))),
          jager=lambda self, lt: (pose("explicar" if lt < 1.8 else "contar", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: medusa(ctx, 380, 1520 + 100 * ease(win(lt, 0.5, 3.5)), 1.9 - 0.5 * ease(win(lt, 0.5, 3.5)), lt * (1 - 0.6 * win(lt, 0.5, 3.5)),
                                               sil=1.0, fr="c" if lt > 2.0 else None)),
        # 2 · «en vez de morir… vuelve a ser un bebé.» — el reloj se da la vuelta
        S("en vez", "Se encoge,", OSCURO,
          barrido=-1,
          cam=lambda self, lt: (lerp(540, 500, ease(lt / 2.7)), lerp(1300, 1400, ease(lt / 2.7)), lerp(1.22, 1.35, ease(lt / 2.7))),
          jager=lambda self, lt: (pose("pensando" if lt < 1.1 else "flipando", J(), expr="pensativo" if lt < 1.1 else "flipando", look_x=-1)
                                  .copy(hip_lift=hop(lt, 1.15, 45)), ()),
          mid=lambda self, ctx, lt, jp: (medusa(ctx, 380, 1570, 1.1, lt * 0.4, sil=1.0, fr="c"),
                                         reloj(ctx, 600, 1760, 1.1, math.pi * ease(win(lt, 1.0, 1.6)))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 1.1, 0.12, 0.5)),
        # 3 · «Se encoge, se pega al fondo del mar y, en uno o dos días,» — baja al fondo y brota la colonia de pólipos
        S("Se encoge,", "empieza", OSCURO,
          barrido=1,
          cam=lambda self, lt: (lerp(500, 460, ease(lt / 3.8)), lerp(1450, 1550, ease(lt / 3.8)), lerp(1.35, 1.5, ease(lt / 3.8))),
          jager=lambda self, lt: (pose("agachado", J(x=760), expr="sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (medusa(ctx, 400, lerp(1570, 1850, ease(win(lt, 0.0, 1.4))), max(0.05, 1.1 * (1 - ease(win(lt, 0.0, 1.6)))), lt, sil=1.0, fr="c")
                                         if lt < 1.6 else None,
                                         sprite(ctx, "polipo_a", 400, 1900, max(0.02, 1.3 * back(win(lt, 2.2, 2.8)))) if lt > 2.2 else None)),
        # 4 · «empieza su vida otra vez desde cero.» — de los pólipos salen medusitas
        S("empieza", "Y así,", OSCURO,
          cam=lambda self, lt: (lerp(460, 500, ease(lt / 2.5)), lerp(1550, 1450, ease(lt / 2.5)), lerp(1.5, 1.35, ease(lt / 2.5))),
          jager=lambda self, lt: (pose("celebrar", J(x=760), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "polipo_a", 400, 1900, 1.3), bebes(ctx, lt, 0.3))),
        # 5 · «Y así, en teoría, para siempre.» — el reloj gira y gira
        S("Y así,", "En el laboratorio", OSCURO,
          barrido=-1,
          cam=lambda self, lt: (540, 1300, lerp(1.2, 1.28, lt / 2.4)),
          jager=lambda self, lt: (pose("mareado" if lt > 0.6 else "pensando", J(), expr="mareado" if lt > 0.6 else "pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (reloj(ctx, 400, 1650, 1.5, lt * 4.0), medusa(ctx, 380, 1250, 0.6, lt, sil=1.0))),
        # 6 · «En el laboratorio lo han visto hacerlo diez veces seguidas.» — contador
        S("En el laboratorio", "¿El animal?", LAB,
          barrido=1,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 3.4)), 1250, lerp(1.18, 1.25, ease(lt / 3.4))),
          jager=lambda self, lt: (pose("contar", JR(x=820, ground=1950, scale=2.0), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: medusa(ctx, 400, 1400, 1.0, lt, sil=1.0)),
        # 7 · «¿El animal?» — la silueta, de cerca
        S("¿El animal?", "Una medusa", OSCURO,
          cam=lambda self, lt: (lerp(540, 430, ease(lt / 0.9)), lerp(1250, 1350, ease(lt / 0.9)), lerp(1.15, 1.4, ease(lt / 0.9))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: medusa(ctx, 400, 1560, 2.0, lt, sil=1.0)),
        # 8 · REVELACIÓN «Una medusa diminuta, más pequeña que una uña.» — se ilumina y luego encoge hasta caber en un dedo
        S("Una medusa", "¿Tú", LUZ,
          cam=lambda self, lt: (lerp(430, 540, ease_out(min(1, lt))), lerp(1350, 1300, ease_out(min(1, lt))), lerp(1.4, 1.2, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("flipando" if lt < 1.4 else "senalar_abajo", J(), expr="flipando" if lt < 1.4 else "sorprendido", look_x=-1)
                                  .copy(hip_lift=hop(lt, 0.02, 55)), ()),
          mid=lambda self, ctx, lt, jp: medusa(ctx, lerp(400, 560, ease(win(lt, 1.4, 2.4))), lerp(1560, 1560, ease(win(lt, 1.4, 2.4))),
                                               lerp(2.0, 0.14, ease(win(lt, 1.4, 2.4))), lt, sil=1 - ease(win(lt, 0.0, 0.3))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 9 · tarjeta «¿Tú volverías a empezar?»
        S("¿Tú", "Así que,", LUZ,
          cam=lambda self, lt: (540, 1300, lerp(1.2, 1.25, lt / 2.8)),
          jager=lambda self, lt: (pose("pensando", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: medusa(ctx, 380, 1520, 1.8, lt)),
        # 10 · bucle «Así que, cuando pienses que no se puede volver atrás:» — vuelve la silueta del gancho
        S("Así que,", tm.end + 1, OSCURO,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 540, lt), lerp(1300, 1250, ease(lt / 3.5)), lerp(1.25, 1.2, ease(lt / 3.5))),
          jager=lambda self, lt: (pose("senalar_izq" if lt < 1.6 else "sorpresa", J(), expr="picaro" if lt < 1.6 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (medusa(ctx, 380, 1520, 1.9, lt, sil=1.0), reloj(ctx, 620, 1800, 0.9, -math.pi * ease(win(lt % 2.0, 1.2, 1.8))))),
    ]


def golpes(tm):
    return [tm.at("bebé."), tm.at("Una medusa")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    lab = T("En el laboratorio")
    cuenta = [(lab + 0.9, lab + 1.4, st("×1", size=150)), (lab + 1.4, lab + 1.9, st("×5", size=160)),
              (lab + 1.9, T("¿El animal?"), st("¡×10!", size=180, col=WHITE, rot=-4, bg=RED))]
    return [
        (0.0, T("Cuando"), portada_st("NO PUEDE MORIR", 300, 125)),
        (0.0, T("Cuando"), portada_st("DE VIEJA", 450, 150, YEL, 3, None)),
        (T("mayor,"), T("o se"), st("¿MAYOR?", size=130)),
        (T("enfermo,"), T("o pasa"), st("¿ENFERMA?", size=130)),
        (T("hambre,"), T("en vez"), st("¿HAMBRE?", size=130)),
        (T("bebé."), T("Se encoge,"), st("¡VUELVE A SER BEBÉ!", size=100, col=WHITE, rot=-4, bg=RED)),
        (T("días,"), T("empieza"), st("1-2 DÍAS", size=150)),
        (T("cero."), T("Y así,"), st("DESDE CERO", size=130)),
        (T("siempre."), T("En el laboratorio"), st("¿PARA SIEMPRE?", size=120, col=WHITE, rot=3, bg=RED)),
        *cuenta,
        (T("medusa"), T("más"), st("¡UNA MEDUSA!", size=150, col=WHITE, rot=-4, bg=RED)),
        (T("uña."), T("¿Tú"), st("4,5 mm", size=160)),
        (T("¿Tú"), T("Así que,"), lambda ctx, u: comment_card(ctx, ["¿TÚ VOLVERÍAS", "A EMPEZAR?"], u)),
        (T("atrás:"), end, st("NO MUERE DE VIEJA", size=100, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    lab = T("En el laboratorio")
    return ([(0.2, A_.whoosh(0.5, False), 0.25),
             (T("Cuando") + 0.05, A_.whoosh(0.3), 0.3),
             (T("en vez") + 1.0, A_.whoosh(0.3, False), 0.35),
             (T("en vez") + 1.15, A_.boom(0.2), 0.3),
             (T("Se encoge,") + 0.05, A_.whoosh(0.3), 0.3),
             (T("Se encoge,") + 2.2, A_.pop(300, 700, 0.15), 0.35)]
            + [(T("empieza") + 0.3 + k * 0.3, A_.pop(600, 1000, 0.08), 0.25) for k in range(5)]
            + [(T("Y así,") + 0.05, A_.whoosh(0.3, False), 0.3),
               (lab + 0.05, A_.whoosh(0.3), 0.3)]
            + [(lab + 0.9 + k * 0.5, A_.pop(500, 900, 0.1), 0.35) for k in range(3)]
            + [(T("¿El animal?"), A_.whoosh(0.4, False), 0.3),
               (T("Una medusa") - 0.05, A_.boom(0.4), 0.4),
               (T("Una medusa") + 1.4, A_.whoosh(0.4), 0.3),
               (T("¿Tú") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Así que,") + 0.05, A_.whoosh(0.25, False), 0.3)])
