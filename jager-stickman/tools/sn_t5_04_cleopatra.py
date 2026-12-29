"""Reel T5-04 · «Esta reina vivió más cerca de ti que de las pirámides» (Cleopatra: 69 a. C.; Gran Pirámide c. 2560 a. C.;
Apolo 11, 1969). Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): Guiza al atardecer, la Luna,
la Gran Pirámide de cerca, el cohete, la columna griega y el busto de la reina, que es una silueta hasta «Cleopatra.».
La línea del tiempo se dibuja en 2D con las piezas 3D encima."""
import math
import os

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card, sticker
from t4_comun import (F3D, JL, JR, WHITE, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "arena_egipto"
CLAVES = ["reina", "ti", "pirámides", "Gran", "Pirámide", "quinientos", "años", "antigua", "nosotros", "Luna", "construcción",
          "Egipto", "egipcia", "griega", "Cleopatra", "recuerda"]
ES = os.path.join(F3D, "t4_escenarios")
DES, LUNA = f"{ES}/desierto_a", f"{ES}/luna_a"
J = lambda **k: JR(**{**dict(x=800, ground=1930, scale=1.9), **k})
FIJO = lambda f: (lambda ctx, u: f(ctx, 1.0))


def reina(ctx, x=330, y=1700, s=1.6, sil=1.0, alpha=1.0):
    sprite(ctx, "reina_a", x, y + 6 * math.sin(x * 0.01), s, sil=sil, alpha=alpha)


def linea(ctx, lt, u_cohete=0.0, prog=1.0):
    """Línea del tiempo: pirámide (2560 a. C.) — reina (69 a. C.) — Luna (1969) — hoy. Las distancias son a escala."""
    x0, x1, y = 90, 990, 860
    años = (-2560, -69, 1969, 2026)
    X = [lerp(x0, x1, (a - años[0]) / (años[-1] - años[0])) for a in años]
    ctx.save(); ctx.set_line_width(14); ctx.set_source_rgba(1, 1, 1, 0.95)
    ctx.move_to(x0, y); ctx.line_to(lerp(x0, x1, prog), y); ctx.stroke()
    for k, x in enumerate(X):
        if lerp(x0, x1, prog) >= x - 1:
            ctx.arc(x, y, 20, 0, 2 * math.pi); ctx.set_source_rgb(*(YEL if k != 3 else WHITE)); ctx.fill()
    ctx.restore()
    if prog > 0.0:
        sprite(ctx, "piramide_a", X[0] + 40, y - 30, 0.55)
    if prog > 0.88:
        reina(ctx, X[1], y - 30, 0.65, sil=1.0)
    if prog > 0.99:
        sprite(ctx, "cohete_a", X[2] - 10, y - 30 - 500 * u_cohete, 0.42)
    return X


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · gancho: la silueta de la reina y las pirámides al fondo; Jager se señala («de ti»)
        S(0.0, "Cuando", DES,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 3.4)), lerp(1250, 1150, ease(lt / 3.4)), lerp(1.25, 1.12, ease(lt / 3.4))),
          jager=lambda self, lt: (pose("senalarse" if lt < 2.2 else "senalar_izq", J(), expr="picaro" if lt < 2.2 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: reina(ctx, 330, 1760, 1.35)),
        # 1 · «Cuando nació, la Gran Pirámide ya tenía casi 2.500 años.» — la pirámide de cerca
        S("Cuando", "Para", DES,
          barrido=1,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 4.4)), lerp(1200, 1280, ease(lt / 4.4)), lerp(1.15, 1.3, ease(lt / 4.4))),
          jager=lambda self, lt: (pose("explicar" if lt < 2.2 else "flipando", J(), expr="hablando" if lt < 2.2 else "flipando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "piramide_a", 380, 1650, max(0.02, 1.6 * back(win(lt, 0.8, 1.4))))),
        # 2 · «Para ella era más antigua de lo que ella es para nosotros.» — línea del tiempo
        S("Para", "De hecho,", DES,
          barrido=-1,
          cam=lambda self, lt: (540, 1150, 1.1),
          jager=lambda self, lt: (pose("senalar_izq" if lt < 1.8 else "senalarse", JR(x=830, ground=1960, scale=1.6), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: linea(ctx, lt, 0.0, min(0.95, ease(lt / 1.6)))),
        # 3 · «De hecho, vivió más cerca de la llegada del hombre a la…» — la línea llega a 1969 y despega el cohete
        S("De hecho,", "Luna", DES,
          cam=lambda self, lt: (540, 1150, lerp(1.1, 1.15, lt / 2.8)),
          jager=lambda self, lt: (pose("senalar_arriba", JR(x=830, ground=1960, scale=1.6), expr="sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: linea(ctx, lt, ease(win(lt, 1.6, 2.8)), lerp(0.95, 1.0, ease(win(lt, 0.0, 0.8))))),
        # 3b · «…Luna que de la construcción de la pirámide.» — en la Luna, saltos a cámara lenta
        S("Luna", "Gobernó", LUNA,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 2.5)), lerp(1150, 1250, ease(lt / 2.5)), lerp(1.1, 1.25, ease(lt / 2.5))),
          jager=lambda self, lt: (pose("celebrar", J(x=760), expr="feliz", look_x=-1).copy(hip_lift=120 * abs(math.sin(lt * 1.6))), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "cohete_a", 300, 1700, 1.3)),
        # 4 · «Gobernó Egipto… pero ni siquiera era egipcia: su familia era griega.» — suben columnas griegas
        S("Gobernó", "¿La reina?", DES,
          barrido=-1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 5)), 1200, lerp(1.12, 1.22, ease(lt / 5))),
          jager=lambda self, lt: (pose("presentar" if lt < 1.3 else ("sorpresa" if lt < 4.0 else "flipando"), J(), expr="hablando" if lt < 1.3 else "flipando", look_x=-1)
                                  .copy(hip_lift=hop(lt, 4.15, 45)), ()),
          mid=lambda self, ctx, lt, jp: ([sprite(ctx, "columna_a", x, 1700 + 500 * (1 - ease_out(win(lt, 4.0 + k * 0.15, 4.5 + k * 0.15))), 1.1)
                                          for k, x in enumerate((110, 560))],
                                         reina(ctx, 330, 1760, 1.3))),
        # 5 · «¿La reina?» — la silueta se acerca
        S("¿La reina?", "Cleopatra.", DES,
          cam=lambda self, lt: (lerp(540, 420, ease(lt / 0.85)), lerp(1150, 1350, ease(lt / 0.85)), lerp(1.12, 1.4, ease(lt / 0.85))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: reina(ctx, 330, 1760, 1.35)),
        # 6 · REVELACIÓN «Cleopatra.» — se ilumina; Jager hace una reverencia
        S("Cleopatra.", "¿Te", DES,
          cam=lambda self, lt: (lerp(420, 540, ease_out(min(1, lt))), lerp(1350, 1180, ease_out(min(1, lt))), lerp(1.4, 1.15, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("flipando" if lt < 0.4 else "reverencia", J(), expr="flipando" if lt < 0.4 else "feliz", look_x=-1).copy(hip_lift=hop(lt, 0.02, 50)), ()),
          mid=lambda self, ctx, lt, jp: reina(ctx, 330, 1760, 1.35, sil=1 - ease(win(lt, 0.0, 0.3))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 7 · tarjeta «¿Te lo esperabas?»
        S("¿Te", "Así que,", DES,
          cam=lambda self, lt: (540, 1180, lerp(1.15, 1.2, lt / 1.8)),
          jager=lambda self, lt: (pose("pulgar_arriba", J(), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: reina(ctx, 330, 1760, 1.35, sil=0.0)),
        # 8 · bucle «Así que, cuando pienses en el antiguo Egipto, recuerda:» — vuelve la silueta y el gesto del gancho
        S("Así que,", tm.end + 1, DES,
          barrido=1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 3.4)), lerp(1150, 1250, ease(lt / 3.4)), lerp(1.12, 1.25, ease(lt / 3.4))),
          jager=lambda self, lt: (pose("pensando" if lt < 2.2 else "senalarse", J(), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: reina(ctx, 330, 1760, 1.35, sil=ease(win(lt, 0.0, 1.0)))),
    ]


def golpes(tm):
    return [tm.at("Luna"), tm.at("Cleopatra.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    cuenta = [(T("dos") + k * 0.3, T("dos") + (k + 1) * 0.3 if k < 4 else T("Para"), FIJO(st(f"{c} AÑOS", size=140)))
              for k, c in enumerate(["500", "1.000", "1.500", "2.000", "2.500"])]
    etiquetas = lambda ctx, u: [sticker(ctx, t, x, 950, u, 50, WHITE, 0, None) for t, x in
                                (("2560 a. C.", 150), ("69 a. C.", 620), ("1969", 900))]
    return ([
        (0.0, T("Cuando"), portada_st("VIVIÓ MÁS CERCA", 300, 120)),
        (0.0, T("Cuando"), portada_st("DE TI QUE DE ESTO", 450, 120, YEL, 3, None)),
        (T("Para"), T("Gobernó"), etiquetas),
        (T("antigua"), T("De hecho,"), st("¡YA ERA ANTIGUA!", size=105, y=420)),
        (T("hombre"), T("Gobernó"), st("MÁS CERCA DE LA LUNA", size=90, col=WHITE, rot=3, bg=RED)),
        (T("egipcia:"), T("griega."), st("NI EGIPCIA", size=130)),
        (T("griega."), T("¿La reina?"), st("¡GRIEGA!", size=160, col=WHITE, rot=-4, bg=(0.1, 0.3, 0.7))),
        (T("Cleopatra."), T("¿Te"), st("¡CLEOPATRA!", size=150, col=WHITE, rot=-4, bg=RED)),
        (T("¿Te"), T("Así que,"), lambda ctx, u: comment_card(ctx, ["¿TE LO", "ESPERABAS?"], u)),
        (T("recuerda:"), end, st("CLEOPATRA > PIRÁMIDES", size=90, col=WHITE, bg=RED)),
    ] + cuenta)


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.5, False), 0.25),
             (T("Cuando") + 0.05, A_.whoosh(0.3), 0.3),
             (T("Cuando") + 0.85, A_.boom(0.3), 0.3)]
            + [(T("dos") + k * 0.3, A_.tick(), 0.4) for k in range(5)]
            + [(T("Para") + 0.05, A_.whoosh(0.3, False), 0.3),
               (T("De hecho,") + 1.6, A_.whoosh(1.0), 0.35),
               (T("Luna") - 0.05, A_.boom(0.4), 0.35),
               (T("Gobernó") + 0.05, A_.whoosh(0.3), 0.3),
               (T("griega.") - 0.1, A_.pop(300, 700, 0.15), 0.35),
               (T("griega.") + 0.05, A_.pop(300, 700, 0.15), 0.35),
               (T("¿La reina?"), A_.whoosh(0.4, False), 0.3),
               (T("Cleopatra.") - 0.05, A_.boom(0.4), 0.4),
               (T("¿Te") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Así que,") + 0.05, A_.whoosh(0.25, False), 0.3)])
