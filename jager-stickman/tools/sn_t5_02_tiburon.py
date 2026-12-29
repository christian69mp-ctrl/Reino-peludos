"""Reel T5-02 · «Hay un animal que ya existía antes que los árboles» (tiburones ~450 Ma; primer árbol ~385 Ma).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): fondo marino (claro y oscuro), costa primitiva
sin un solo árbol, musgo, meteorito, saurópodo, losa con escamas fósiles, el primer árbol y el tiburón.
Sin stock ni tarjeta «?»: el animal es una silueta en la penumbra del fondo marino hasta «El tiburón.»."""
import math
import os

import cairo

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from jager.rig import world_joints
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, en_mano, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "tribal_hielo"
CLAVES = ["animal", "árboles", "bosques", "musgos", "centímetros", "cinco", "extinciones", "dinosaurios", "desaparecer",
          "escamas", "fósiles", "450", "millones", "árbol", "385", "tiburón", "respeto"]
ES = os.path.join(F3D, "t4_escenarios")
MAR, OSCURO, COSTA, LAB = f"{ES}/mar_a", f"{ES}/mar_b", f"{ES}/costa_a", f"{ES}/lab_a"
J = lambda **k: JR(**{**dict(x=790, ground=1975, scale=1.9), **k})


def _sombra_sprite():
    """Sombra desenfocada del tiburón (derivada de tiburon_a.png): lo que se intuye en la penumbra antes de desvelarlo."""
    import json
    from PIL import Image, ImageFilter
    d = os.path.join(F3D, "t4_sprites"); dst = os.path.join(d, "tiburon_sombra.png")
    if os.path.exists(dst):
        return
    a = Image.open(os.path.join(d, "tiburon_a.png")).convert("RGBA").split()[3]
    big = Image.new("L", (a.width + 200, a.height + 200), 0); big.paste(a, (100, 100))
    big = big.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.85))
    out = Image.new("RGBA", big.size, (3, 10, 18, 0)); out.putalpha(big); out.save(dst)
    pj = os.path.join(d, "_puntos.json"); P = json.load(open(pj))
    P["tiburon_sombra"] = {k: [v[0] + 100, v[1] + 100] for k, v in P["tiburon_a"].items()}; json.dump(P, open(pj, "w"), ensure_ascii=False, indent=1)


_sombra_sprite()
FIJO = lambda f: (lambda ctx, u: f(ctx, 1.0))


def rayos_luz(ctx, lt, a=0.10):
    """Rayos de sol suaves que bajan desde la superficie (aditivos)."""
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    for k in range(6):
        x = 120 + k * 190 + 30 * math.sin(lt * 0.6 + k)
        g = cairo.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgba(0, 0.5, 0.8, 1, a); g.add_color_stop_rgba(1, 0.5, 0.8, 1, 0)
        ctx.move_to(x - 40, 0); ctx.line_to(x + 40, 0); ctx.line_to(x + 260, 1500); ctx.line_to(x + 60, 1500); ctx.close_path()
        ctx.set_source(g); ctx.fill()
    ctx.restore()


def burbujas(ctx, x, y, lt, n=6, s=1.0):
    ctx.save(); ctx.set_line_width(3)
    for k in range(n):
        u = (lt * 0.7 + k / n) % 1.0
        bx = x + 18 * math.sin(lt * 3 + k * 2); by = y - u * 500
        ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - u)); ctx.arc(bx, by, (6 + 6 * (k % 3)) * s, 0, 2 * math.pi); ctx.stroke()
    ctx.restore()


def tiburon(ctx, x, y, s, lt, sil=0.0, flip=False, alpha=1.0):
    nombre = "tiburon_a" if int(lt * 3) % 2 == 0 else "tiburon_b"
    sprite(ctx, nombre, x, y + 10 * math.sin(lt * 2), s, flip, sil=sil, alpha=alpha)


def meteorito(ctx, lt, t0, d=0.8):
    u = (lt - t0) / d
    if not 0 <= u <= 1.2:
        return
    u = min(u, 1.0)
    x = lerp(1150, 380, u); y = lerp(-100, 1150, u)
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    g = cairo.LinearGradient(x, y, x + 520, y - 760)
    g.add_color_stop_rgba(0, 1, 0.55, 0.1, 0.9); g.add_color_stop_rgba(1, 1, 0.2, 0.0, 0)
    ctx.move_to(x - 40, y + 25); ctx.line_to(x + 560, y - 760); ctx.line_to(x + 40, y - 30); ctx.close_path(); ctx.set_source(g); ctx.fill()
    ctx.restore()
    sprite(ctx, "meteorito_a", x, y, 1.3, rot=lt * 3)


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · «Hay un animal que ya existía antes que los árboles.» — Jager con un arbolito bajo el agua; algo pasa al fondo
        S(0.0, "Cuando", OSCURO,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 3.4)), lerp(1250, 1150, ease(lt / 3.4)), lerp(1.25, 1.12, ease(lt / 3.4))),
          jager=lambda self, lt: (pose("presentar", J(), expr="sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (rayos_luz(ctx, lt, 0.05), sprite(ctx, "tiburon_sombra", lerp(-300, 1300, lt / 3.4), 1000 + 10 * math.sin(lt * 2), 0.8, alpha=0.8)),
          front=lambda self, ctx, lt, jp: (en_mano(ctx, jp, "arbol_a", 0.45), burbujas(ctx, world_joints(jp)["head"][0] - 20, world_joints(jp)["head"][1] - 60, lt))),
        # 1 · «Cuando apareció, en tierra firme no había bosques: solo musgos de unos centímetros.» — costa pelada
        S("Cuando", "Sobrevivió", COSTA,
          barrido=1,
          cam=lambda self, lt: (lerp(380, 640, ease(lt / 5.5)), lerp(1150, 1300, ease(lt / 5.5)), lerp(1.1, 1.3, ease(lt / 5.5))),
          jager=lambda self, lt: (pose("mirar_lejos" if lt < 3.0 else "agachado", J(x=lerp(300, 700, ease(win(lt, 0, 3.0)))), expr="pensativo" if lt < 3.0 else "sorprendido",
                                       look_x=1 if lt < 3.0 else -1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "musgo_a", 520, 1900, 1.4)),
        # 2 · «Sobrevivió a cinco extinciones masivas.» — meteorito y fogonazos con contador
        S("Sobrevivió", "Vio llegar", COSTA,
          barrido=-1,
          cam=lambda self, lt: (lerp(560, 540, ease(lt / 2.9)), 1150, lerp(1.2, 1.1, ease(lt / 2.9))),
          jager=lambda self, lt: (pose("miedo", J(), expr="asustado", look_x=-1).copy(hip_lift=hop(lt, 0.85, 40)), ()),
          mid=lambda self, ctx, lt, jp: meteorito(ctx, lt, 0.05),
          fg=lambda self, ctx, lt: [flash(ctx, lt, 0.85 + k * 0.42, 0.08, 0.45) for k in range(5)]),
        # 3 · «Vio llegar a los dinosaurios… y los vio desaparecer.» — pasa un saurópodo; luego se desvanece
        S("Vio llegar", "Sus escamas", COSTA,
          cam=lambda self, lt: (lerp(500, 580, ease(lt / 3.5)), 1150, 1.12),
          jager=lambda self, lt: (pose("saludo" if lt > 2.0 else "sorpresa", J(x=820), expr="feliz" if lt > 2.0 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "dino_a" if int(lt * 4) % 2 else "dino_b", lerp(80, 480, lt / 3.5), 1380, 1.25,
                                               alpha=1 - ease(win(lt, 2.0, 2.6)))),
        # 4 · «Sus escamas fósiles más antiguas tienen unos 450 millones de años.» — losa con escamas y lupa
        S("Sus escamas", "El primer", LAB,
          barrido=1,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 5.5)), lerp(1200, 1250, ease(lt / 5.5)), lerp(1.2, 1.3, ease(lt / 5.5))),
          jager=lambda self, lt: (pose("explicar" if lt < 2.5 else "flipando", JR(x=800, ground=1950, scale=2.0), expr="hablando" if lt < 2.5 else "flipando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "fosil_a", 430, 1160, 1.7)),
        # 5 · «El primer árbol, unos 385.» — el primer árbol brota en la costa
        S("El primer", "¿El animal?", COSTA,
          barrido=-1,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 3.2)), lerp(1250, 1150, ease(lt / 3.2)), lerp(1.2, 1.1, ease(lt / 3.2))),
          jager=lambda self, lt: (pose("senalar_izq", J(x=820), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "arbol_a", 360, 1820, max(0.02, 1.5 * back(win(lt, 0.1, 0.8))))),
        # 6 · «¿El animal?» — vuelta al fondo marino oscuro: la silueta se acerca
        S("¿El animal?", "El tiburón.", OSCURO,
          barrido=1,
          cam=lambda self, lt: (540, lerp(1150, 1100, ease(lt / 0.9)), lerp(1.12, 1.25, ease(lt / 0.9))),
          jager=lambda self, lt: (pose("encogerse", J(x=830), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (rayos_luz(ctx, lt, 0.05), sprite(ctx, "tiburon_sombra", lerp(200, 420, lt / 0.9), 1100, lerp(0.9, 1.3, lt / 0.9), alpha=0.9))),
        # 7 · REVELACIÓN «El tiburón.» — se ilumina el agua y el tiburón pasa delante
        S("El tiburón.", "¿Le", MAR,
          cam=lambda self, lt: (540, lerp(1150, 1080, ease_out(min(1, lt / 1.2))), lerp(1.3, 1.1, ease_out(min(1, lt / 1.2)))),
          jager=lambda self, lt: (pose("flipando", J(x=840), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.05, 55)), ()),
          mid=lambda self, ctx, lt, jp: (rayos_luz(ctx, lt, 0.12), tiburon(ctx, lerp(420, 520, lt / 1.2), 1150, 1.45, lt)),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 8 · «¿Le tienes más respeto ahora? Comenta.» — el tiburón da vueltas; Jager encogido con burbujas
        S("¿Le", "Así que,", MAR,
          cam=lambda self, lt: (lerp(520, 560, ease(lt / 2.6)), 1120, 1.12),
          jager=lambda self, lt: (pose("encogerse", J(x=800), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (rayos_luz(ctx, lt, 0.12), tiburon(ctx, lerp(1250, -250, lt / 2.6), 1180, 1.1, lt, flip=True)),
          front=lambda self, ctx, lt, jp: burbujas(ctx, world_joints(jp)["head"][0] - 20, world_joints(jp)["head"][1] - 60, lt, 8)),
        # 9 · bucle «Así que, la próxima vez que veas un árbol, piensa:» — Jager señala el árbol de la costa
        S("Así que,", tm.end + 1, COSTA,
          barrido=-1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 3.2)), lerp(1150, 1250, ease(lt / 3.2)), lerp(1.1, 1.25, ease(lt / 3.2))),
          jager=lambda self, lt: (pose("senalar_izq" if lt < 1.8 else "pensando", J(x=820), expr="picaro", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "arbol_a", 360, 1820, 1.5)),
    ]


def golpes(tm):
    return [tm.at("cinco"), tm.at("El tiburón.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    k5 = [T("Sobrevivió") + 0.85 + k * 0.42 for k in range(5)]
    cuenta = [(k5[k], k5[k + 1] if k < 4 else T("Vio llegar"), FIJO(st(f"{k + 1} EXTINCI" + ("ONES" if k else "ÓN"), size=110, col=WHITE, rot=-3, bg=RED)))
              for k in range(5)]
    cifras = [(T("450") + k * 0.35, T("450") + (k + 1) * 0.35 if k < 3 else T("El primer"), FIJO(st(c, size=130)))
              for k, c in enumerate(["100.000.000", "250.000.000", "380.000.000", "450.000.000"])]
    return ([
        (0.0, T("Cuando"), portada_st("YA EXISTÍA ANTES", 300, 120)),
        (0.0, T("Cuando"), portada_st("QUE LOS ÁRBOLES", 450, 130, YEL, 3, None)),
        (T("bosques:"), T("solo"), st("0 ÁRBOLES", size=170, col=WHITE, rot=3, bg=(0.15, 0.55, 0.3))),
        (T("musgos"), T("Sobrevivió"), st("MUSGO: 2 CM", size=130)),
        (T("dinosaurios…"), T("y los vio"), st("¡DINOSAURIOS!", size=120)),
        (T("desaparecer."), T("Sus escamas"), st("ADIÓS, DINOS", size=120, col=WHITE, rot=-3, bg=RED)),
        (T("años."), T("El primer"), st("AÑOS", size=110, y=480)),
        (T("385."), T("¿El animal?"), st("ÁRBOL: 385.000.000", size=95, col=WHITE, rot=3, bg=(0.15, 0.55, 0.3))),
        (T("tiburón."), T("¿Le"), st("¡EL TIBURÓN!", size=150, col=WHITE, rot=-4, bg=RED)),
        (T("¿Le"), T("Así que,"), lambda ctx, u: comment_card(ctx, ["¿LE TIENES MÁS", "RESPETO AHORA?"], u)),
        (T("Así que,"), end, st("EL TIBURÓN ES MÁS VIEJO", size=85, col=WHITE, bg=RED)),
    ] + cuenta + cifras)


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.5, False), 0.25),
             (T("Cuando") + 0.05, A_.whoosh(0.3), 0.3),
             (T("Sobrevivió") + 0.1, A_.whoosh(0.4), 0.35)]
            + [(T("Sobrevivió") + 0.85 + k * 0.42, A_.boom(0.25), 0.35) for k in range(5)]
            + [(T("Vio llegar") + 0.3 + k * 0.5, A_.boom(0.12), 0.25) for k in range(4)]
            + [(T("Sus escamas") + 0.05, A_.whoosh(0.3), 0.3)]
            + [(T("450") + k * 0.35, A_.tick(), 0.4) for k in range(4)]
            + [(T("El primer") + 0.1, A_.pop(300, 700, 0.15), 0.35),
               (T("¿El animal?"), A_.whoosh(0.4, False), 0.3),
               (T("El tiburón.") - 0.05, A_.boom(0.4), 0.4),
               (T("¿Le") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Así que,") + 0.05, A_.whoosh(0.25, False), 0.3)])
