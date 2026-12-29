"""Reel T6-02 · «Esta mujer sobrevivió a tres desastres en el mar» (Violet Jessop: Olympic 1911, Titanic 1912, Britannic 1916).
Formato publicado + estilo nuevo: Jager 2D y todo lo demás 3D (Blender): alta mar de noche y de día, los tres transatlánticos
de cuatro chimeneas, el buque de guerra, el iceberg, el bote salvavidas, la mina y Violet (camarera y luego enfermera).
Primer remate en «Violet Jessop», segundo en «El Titanic.»."""
import math
import os

from jager import audio as A_
from jager import pose
from jager.fx import back, ease, ease_out, lerp, win
from shorts_nativos import RED, YEL, comment_card
from t4_comun import (F3D, JL, JR, WHITE, escena_factory, flash, hop, portada_st, sprite, st)

T3 = True
FORMATO = "palabra"
VARIADO = True
PILL = None
MUSIC = "vals_oscuro"
CLAVES = ["mujer", "tres", "desastres", "1911", "transatlántico", "guerra", "salvó", "gemelo", "salvavidas", "1916",
          "enfermera", "mina", "sobrevivió", "Violet", "Jessop", "Titanic"]
ES = os.path.join(F3D, "t4_escenarios")
NOCHE, DIA = f"{ES}/oceano_a", f"{ES}/oceano_b"
J = lambda **k: JR(**{**dict(x=820, ground=1960, scale=1.9), **k})
HOR = 1180                      # altura del horizonte en pantalla (aprox.)


def barco(ctx, x, y, s, lt, fr="a", sil=0.0, alpha=1.0):
    sprite(ctx, f"transatlantico_{fr}", x, y + 6 * math.sin(lt * 1.6), s, sil=sil, alpha=alpha, rot=0.012 * math.sin(lt * 1.3))


def tres_barcos(ctx, lt, sil=1.0):
    for k, (x, y, sc_) in enumerate(((130, HOR + 30, 0.3), (380, HOR + 55, 0.38), (650, HOR + 90, 0.46))):
        e = back(win(lt, 0.4 + k * 0.35, 0.8 + k * 0.35))
        if e > 0.02:
            barco(ctx, x, y, sc_ * e, lt + k, "c", sil=sil)


def violet_bote(ctx, x, lt, s=1.0, sil=0.0):
    yy = 1560 + 10 * math.sin(lt * 2.2)
    sprite(ctx, "camarera_b", x, yy - 15 * s, 0.85 * s, sil=sil)
    sprite(ctx, "lancha_a", x, yy + 30 * s, 1.05 * s, rot=0.04 * math.sin(lt * 2.2))


def escenas(tm):
    S = escena_factory(tm)
    T = tm.at
    return [
        # 0 · gancho: tres siluetas de transatlántico en el horizonte, de noche
        S(0.0, "En 1911", NOCHE,
          cam=lambda self, lt: (lerp(540, 540, lt), lerp(1250, 1200, ease(lt / 5.6)), lerp(1.12, 1.05, ease(lt / 5.6))),
          jager=lambda self, lt: (pose("sorpresa" if lt < 3.0 else "contar", J(), expr="sorprendido" if lt < 3.0 else "hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: tres_barcos(ctx, lt)),
        # 1 · «En 1911 trabajaba en un transatlántico de lujo que chocó contra un buque de guerra.»
        S("En 1911", "Se salvó.", DIA,
          barrido=1,
          cam=lambda self, lt: (540 + (8 * math.sin(lt * 60) if 3.2 < lt < 3.6 else 0), lerp(1250, 1300, ease(lt / 5.4)), lerp(1.1, 1.2, ease(lt / 5.4))),
          jager=lambda self, lt: (pose("presentar" if lt < 3.1 else "miedo", J(), expr="hablando" if lt < 3.1 else "asustado", look_x=-1)
                                  .copy(hip_lift=hop(lt, 3.2, 50)), ()),
          mid=lambda self, ctx, lt, jp: (barco(ctx, lerp(-400, 200, ease(win(lt, 0.0, 3.2))), HOR + 110, 1.05, lt),
                                         sprite(ctx, "buque_a", lerp(1200, 640, ease(win(lt, 1.6, 3.2))), HOR + 170, 0.9, flip=True,
                                                rot=0.012 * math.sin(lt * 1.5))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 3.2, 0.12, 0.6)),
        # 2 · «Se salvó.»
        S("Se salvó.", "Al año", DIA,
          cam=lambda self, lt: (540, 1350, lerp(1.25, 1.3, lt)),
          jager=lambda self, lt: (pose("pulgar_arriba", J(), expr="feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "camarera_a", 450, 1900, max(0.02, 1.7 * back(win(lt, 0.0, 0.35))))),
        # 3 · «Al año siguiente se pasó a su barco gemelo.» — de noche, iluminado, hacia un iceberg
        S("Al año", "Volvió", NOCHE,
          barrido=-1,
          cam=lambda self, lt: (lerp(560, 520, ease(lt / 2.6)), lerp(1200, 1250, ease(lt / 2.6)), lerp(1.08, 1.15, ease(lt / 2.6))),
          jager=lambda self, lt: (pose("senalar", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "iceberg_a", 210, HOR + 140, 0.8),
                                         barco(ctx, lerp(820, 500, lt / 2.6), HOR + 120, 0.95, lt, "c", sil=0.0))),
        # 4 · «Volvió a salvarse, en un bote salvavidas.» — el barco se hunde, ella se aleja en el bote
        S("Volvió", "En 1916,", NOCHE,
          barrido=1,
          cam=lambda self, lt: (lerp(520, 500, ease(lt / 3)), lerp(1300, 1380, ease(lt / 3)), lerp(1.15, 1.25, ease(lt / 3))),
          jager=lambda self, lt: (pose("miedo" if lt < 1.4 else "pulgar_arriba", J(), expr="asustado" if lt < 1.4 else "feliz", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (barco(ctx, 380, HOR + 140 + lt * 25, 0.95, lt, "b", alpha=1 - 0.5 * ease(win(lt, 1.5, 3.0))),
                                         violet_bote(ctx, lerp(150, 330, ease(win(lt, 0.5, 2.5))), lt, 1.0))),
        # 5 · «En 1916, durante la guerra, embarcó como enfermera en el tercer hermano.»
        S("En 1916,", "Una mina", DIA,
          barrido=-1,
          cam=lambda self, lt: (lerp(540, 560, ease(lt / 5.2)), lerp(1300, 1250, ease(lt / 5.2)), lerp(1.2, 1.12, ease(lt / 5.2))),
          jager=lambda self, lt: (pose("explicar" if lt < 2.6 else "explicar_uno", J(), expr="hablando", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (barco(ctx, lerp(-200, 330, ease(win(lt, 2.8, 5.0))), HOR + 110, 1.0, lt) if lt > 2.8 else None,
                                         sprite(ctx, "camarera_a", 420, 1900, max(0.02, 1.6 * back(win(lt, 2.4, 2.8))) * (1 - ease(win(lt, 3.8, 4.2))) + 0.02)
                                         if lt < 4.2 else None)),
        # 6 · «Una mina lo hundió… y también sobrevivió.»
        S("Una mina", "Se llamaba", DIA,
          barrido=1,
          cam=lambda self, lt: (540 + (8 * math.sin(lt * 60) if 0.5 < lt < 0.9 else 0), lerp(1250, 1350, ease(lt / 3.1)), lerp(1.12, 1.22, ease(lt / 3.1))),
          jager=lambda self, lt: (pose("miedo" if lt < 1.3 else "flipando", J(), expr="asustado" if lt < 1.3 else "flipando", look_x=-1)
                                  .copy(hip_lift=hop(lt, 0.5, 50)), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "mina_a", 360, lerp(1700, 1400, ease(win(lt, 0.0, 0.5))), 0.9) if lt < 0.6 else None,
                                         barco(ctx, 330, HOR + 130 + lt * 25, 1.0, lt, "b" if lt > 0.5 else "a"),
                                         violet_bote(ctx, lerp(120, 250, ease(win(lt, 1.3, 3.0))), lt, 1.0) if lt > 1.3 else None),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.5, 0.12, 0.7)),
        # 7 · «Se llamaba Violet Jessop.» — primer remate
        S("Se llamaba", "¿Y el segundo", DIA,
          cam=lambda self, lt: (lerp(540, 520, ease_out(min(1, lt))), lerp(1350, 1450, ease_out(min(1, lt))), lerp(1.2, 1.35, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("presentar", J(), expr="feliz", look_x=-1).copy(hip_lift=hop(lt, 0.66, 45)), ()),
          mid=lambda self, ctx, lt, jp: sprite(ctx, "camarera_a", 450, 1920, max(0.02, 1.8 * back(win(lt, 0.0, 0.35))))),
        # 8 · «¿Y el segundo barco?» — silueta del barco y el iceberg en la noche
        S("¿Y el segundo", "El Titanic.", NOCHE,
          cam=lambda self, lt: (lerp(540, 470, ease(lt / 1.3)), lerp(1250, 1300, ease(lt / 1.3)), lerp(1.1, 1.25, ease(lt / 1.3))),
          jager=lambda self, lt: (pose("encogerse", J(), expr="nervioso", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "iceberg_a", 230, HOR + 150, 0.85, sil=1.0), barco(ctx, 560, HOR + 130, 0.95, lt, "c", sil=1.0))),
        # 9 · REVELACIÓN «El Titanic.»
        S("El Titanic.", "¿Tú", NOCHE,
          cam=lambda self, lt: (lerp(470, 540, ease_out(min(1, lt))), lerp(1300, 1220, ease_out(min(1, lt))), lerp(1.25, 1.1, ease_out(min(1, lt)))),
          jager=lambda self, lt: (pose("flipando", J(), expr="flipando", look_x=-1).copy(hip_lift=hop(lt, 0.02, 55)), ()),
          mid=lambda self, ctx, lt, jp: (sprite(ctx, "iceberg_a", 230, HOR + 150, 0.85, sil=1 - ease(win(lt, 0.0, 0.3))),
                                         barco(ctx, 560, HOR + 130, 0.95, lt, "c", sil=1 - ease(win(lt, 0.0, 0.3)))),
          fg=lambda self, ctx, lt: flash(ctx, lt, 0.02)),
        # 10 · tarjeta «¿Tú volverías a subir?»
        S("¿Tú", "Porque", NOCHE,
          cam=lambda self, lt: (540, 1300, lerp(1.15, 1.2, lt / 2.2)),
          jager=lambda self, lt: (pose("brazos_cruzados", J(), expr="pensativo", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: violet_bote(ctx, lerp(200, 380, lt / 2.2), lt, 1.1)),
        # 11 · bucle «Porque sí, hay gente que no se hunde:» — las tres siluetas del gancho
        S("Porque", tm.end + 1, NOCHE,
          barrido=-1,
          cam=lambda self, lt: (540, lerp(1300, 1250, ease(lt / 2.8)), lerp(1.18, 1.12, ease(lt / 2.8))),
          jager=lambda self, lt: (pose("senalar_izq" if lt < 1.4 else "sorpresa", J(), expr="picaro" if lt < 1.4 else "sorprendido", look_x=-1), ()),
          mid=lambda self, ctx, lt, jp: tres_barcos(ctx, lt + 0.0)),
    ]


def golpes(tm):
    return [tm.at("Jessop."), tm.at("Titanic.")]


def overlays(tm):
    T = tm.at
    end = tm.end + 1
    return [
        (0.0, T("En 1911"), portada_st("SOBREVIVIÓ", 300, 150)),
        (0.0, T("En 1911"), portada_st("A LOS TRES", 450, 150, YEL, 3, None)),
        (T("1911"), T("trabajaba"), st("1911", size=180)),
        (T("chocó"), T("Se salvó."), st("¡CHOQUE!", size=160, col=WHITE, rot=-5, bg=RED)),
        (T("Se salvó."), T("Al año"), st("1 DE 3", size=150)),
        (T("gemelo."), T("Volvió"), st("SU BARCO GEMELO", size=105)),
        (T("salvavidas."), T("En 1916,"), st("2 DE 3", size=150)),
        (T("1916,"), T("durante"), st("1916", size=180)),
        (T("enfermera"), T("Una mina"), st("ENFERMERA", size=130, col=WHITE, rot=3, bg=RED)),
        (T("mina"), T("y también"), st("¡MINA!", size=170, col=WHITE, rot=-4, bg=RED)),
        (T("sobrevivió.", 1), T("Se llamaba"), st("3 DE 3", size=150)),
        (T("Violet"), T("¿Y el segundo"), st("VIOLET JESSOP", size=120, col=WHITE, rot=-3, bg=RED)),
        (T("Titanic."), T("¿Tú"), st("¡EL TITANIC!", size=160, col=WHITE, rot=-4, bg=RED)),
        (T("¿Tú"), T("Porque"), lambda ctx, u: comment_card(ctx, ["¿TÚ VOLVERÍAS", "A SUBIR?"], u)),
        (T("hunde:"), end, st("NO SE HUNDE", size=130, col=WHITE, bg=RED)),
    ]


def sfx(tm):
    T = tm.at
    return ([(0.2, A_.whoosh(0.5, False), 0.25)]
            + [(0.4 + k * 0.35, A_.pop(200, 420, 0.12), 0.3) for k in range(3)]
            + [(T("En 1911") + 0.05, A_.whoosh(0.3), 0.3),
               (T("En 1911") + 3.15, A_.boom(0.4), 0.45),
               (T("Se salvó.") + 0.05, A_.pop(400, 900, 0.15), 0.4),
               (T("Al año") + 0.05, A_.whoosh(0.3, False), 0.3),
               (T("Volvió") + 0.05, A_.whoosh(0.3), 0.3),
               (T("En 1916,") + 0.05, A_.whoosh(0.3, False), 0.3),
               (T("En 1916,") + 2.45, A_.pop(300, 700, 0.15), 0.35),
               (T("Una mina") + 0.5, A_.boom(0.5), 0.5),
               (T("Se llamaba") + 0.05, A_.pop(400, 900, 0.15), 0.4),
               (T("¿Y el segundo"), A_.whoosh(0.4, False), 0.3),
               (T("El Titanic.") - 0.05, A_.boom(0.4), 0.4),
               (T("¿Tú") + 0.2, A_.whoosh(0.5), 0.3),
               (T("Porque") + 0.05, A_.whoosh(0.25, False), 0.3)])
