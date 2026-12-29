"""Piezas comunes de los reels T4 (estilo «cine»: placas reales para lo vivo, bodegones Blender para objetos, Jager 2D).
Cada sn_t4_XX importa de aquí la «?» que tapa al protagonista, los atajos de escena y de pose y los gags 2D."""
import math
import os

from jager import Pose
from jager.fx import back, rounded, win
from shorts_nativos import RED, VScene, YEL, sticker

WHITE = (1, 1, 1)
INK = (0.06, 0.06, 0.07)
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F3D = os.path.join(RAIZ, "fondos3d")
PLACAS = os.path.join(RAIZ, "placas")
BOD = os.path.join(F3D, "t4_bodegones")


def V(f, t=0.0, **k):
    return dict(src=os.path.join(PLACAS, f), t=t, **k)


def _t(tm, x):
    if isinstance(x, str):
        return tm.at(x)
    if isinstance(x, tuple):
        return tm.at(*x)
    return x


def escena_factory(tm):
    """S(a, b, capas, **kw): escena de a (frase o segundo) a b con la carpeta de capas dada."""
    def S(a, b, capas, **kw):
        class E(VScene):
            t0 = _t(tm, a)
            t1 = _t(tm, b)
        E.capas = capas
        for k, v in kw.items():
            setattr(E, k, v)
        return E()
    return S


def JR(**k):            # Jager sobre placas reales y bodegones: abajo a la derecha, a ~1/3 de la altura
    return Pose(**{**dict(x=840, ground=1800, scale=2.0), **k})


def JL(**k):            # ídem a la izquierda
    return Pose(**{**dict(x=240, ground=1800, scale=2.0), **k})


def hop(lt, t0, h=40, d=0.3):
    u = win(lt, t0, t0 + d)
    return h * math.sin(math.pi * u) if 0 < u < 1 else 0.0


def rell(ctx, col, lw=5):
    ctx.set_source_rgb(*col); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()


def tapa(ctx, x, y, w, h, lt, quita=None):
    """«?» que tapa al protagonista hasta la revelación; quita = segundo (local) en que salta."""
    k = 1.0 if quita is None else 1 - back(min(1.0, max(0.0, (lt - quita) / 0.25)))
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y + (1 - k) * -80); ctx.rotate(0.04 * math.sin(lt * 5)); ctx.scale(k, k)
    rounded(ctx, -w / 2, -h / 2, w, h, 28); ctx.set_source_rgb(*INK); ctx.fill_preserve(); ctx.set_source_rgb(*YEL); ctx.set_line_width(8); ctx.stroke()
    ctx.select_font_face("Inter Display", 0, 1); ctx.set_font_size(min(w, h) * 0.85)
    e = ctx.text_extents("?"); ctx.move_to(-e.width / 2 - e.x_bearing, -e.height / 2 - e.y_bearing); ctx.set_source_rgb(*YEL); ctx.show_text("?")
    ctx.restore()


def entra(u):
    return back(min(1.0, max(0.0, u)))


def casco(ctx, x, y, s, u=1.0, rot=-0.15):
    """Casco militar verde (gag) que cae sobre una cabeza."""
    k = entra(u)
    ctx.save(); ctx.translate(x, y - 260 * s * (1 - k)); ctx.scale(s, s); ctx.rotate(rot)
    ctx.move_to(-70, 10); ctx.curve_to(-66, -70, 66, -70, 70, 10); ctx.line_to(84, 18); ctx.line_to(-84, 18); ctx.close_path()
    rell(ctx, (0.28, 0.34, 0.16)); ctx.arc(0, -30, 9, 0, 7); rell(ctx, YEL, 3)
    ctx.restore()


def bandera_blanca(ctx, x, y, s, lt, u=1.0):
    """Palo con bandera blanca ondeando (rendición)."""
    k = entra(u)
    if k <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    ctx.rectangle(-4, -220, 8, 230); rell(ctx, (0.55, 0.38, 0.2), 3)
    ctx.move_to(4, -218)
    for i in range(6):
        ctx.line_to(4 + i * 24, -218 + 8 * math.sin(lt * 8 + i))
    for i in range(5, -1, -1):
        ctx.line_to(4 + i * 24, -138 + 8 * math.sin(lt * 8 + i + 1))
    ctx.close_path(); rell(ctx, WHITE, 4)
    ctx.restore()


def lineas_velocidad(ctx, lt, y0=700, y1=1300, n=9, col=WHITE):
    ctx.save(); ctx.set_line_width(7); ctx.set_source_rgba(*col, 0.75)
    for i in range(n):
        y = y0 + (y1 - y0) * i / n; x = (lt * 2600 + i * 377) % 1500 - 300
        ctx.move_to(x, y); ctx.line_to(x - 200 - 60 * (i % 3), y); ctx.stroke()
    ctx.restore()


def sello(ctx, x, y, s, u, col=(0.75, 0.1, 0.12), txt="53¢", rot=0.1):
    """Sello postal dentado con precio."""
    k = entra(u)
    if k <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s * k, s * k)
    for i in range(10):
        for (a, b) in ((-60 + i * 13.3, -75), (-60 + i * 13.3, 75)):
            ctx.arc(a, b, 5, 0, 7)
    ctx.rectangle(-65, -78, 130, 156); ctx.set_source_rgb(0.95, 0.92, 0.85); ctx.fill()
    ctx.rectangle(-52, -64, 104, 128); rell(ctx, col, 3)
    ctx.select_font_face("Inter Display", 0, 1); ctx.set_font_size(40); e = ctx.text_extents(txt)
    ctx.move_to(-e.width / 2 - e.x_bearing, 10); ctx.set_source_rgb(*WHITE); ctx.show_text(txt)
    ctx.restore()


def zzz(ctx, x, y, lt, s=1.0):
    ctx.save(); ctx.select_font_face("Inter Display", 0, 1)
    for i in range(3):
        f = (lt * 0.8 + i / 3) % 1
        ctx.set_font_size((40 + 30 * f) * s); ctx.set_source_rgba(*WHITE, 1 - f)
        ctx.move_to(x + 60 * f * s + i * 10, y - 160 * f * s); ctx.show_text("Z")
    ctx.restore()


def rayo(ctx, x, y, s, u, col=YEL):
    """Rayo 2D (gag) que cae."""
    k = entra(u)
    if k <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    pts = [(0, -200), (60, -200), (20, -60), (80, -60), (-30, 160), (5, 10), (-50, 10)]
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); rell(ctx, col, 5)
    ctx.restore()


def flash(ctx, lt, t0, d=0.18, a=0.85):
    u = win(lt, t0, t0 + d)
    if 0 < u < 1:
        ctx.set_source_rgba(1, 1, 1, a * (1 - u)); ctx.paint()


def burbuja_pop(ctx, x, y, s, lt, t0):
    """Estallido cómic «¡POP!»."""
    u = win(lt, t0, t0 + 0.4)
    if not 0 < u < 1:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (0.6 + 0.6 * u), s * (0.6 + 0.6 * u))
    for i in range(12):
        a = i * math.pi / 6; r = 90 if i % 2 else 55
        (ctx.move_to if i == 0 else ctx.line_to)(r * math.cos(a), r * math.sin(a))
    ctx.close_path(); ctx.set_source_rgba(*YEL, 1 - u * 0.6); ctx.fill()
    ctx.restore()


def st(s, x=540, y=320, size=130, col=YEL, rot=-3, bg=None):
    return lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg)


def portada_st(s, y, size=150, col=WHITE, rot=-3, bg=RED):
    """Rótulo del fotograma 1 (= portada): aparece ya entero."""
    return lambda ctx, u: sticker(ctx, s, 540, y, u + 1, size, col, rot, bg)


# ───────────── sprites 3D (capas Blender con alfa) para que Jager interactúe ─────────────
import cairo as _cairo
SPR = os.path.join(F3D, "t4_sprites")
_SC = {}
# punto de apoyo (pies / ruedas) y punto «cabeza» de cada sprite, en píxeles de la imagen
ANCLA = {"emu_pie": (520, 1050), "emu_corre1": (520, 1052), "emu_corre2": (520, 1042), "emu_picotea": (520, 1050),
         "camion_lado": (620, 915), "sombrero_x": (400, 285)}
CABEZA = {"emu_pie": (722, 280), "emu_corre1": (722, 280), "emu_corre2": (722, 280)}


def _spr(nombre):
    if nombre not in _SC:
        import numpy as _np
        from PIL import Image
        im = _np.array(Image.open(os.path.join(SPR, nombre + ".png")).convert("RGBA")).astype(_np.float32)
        a = im[..., 3:4]
        a2 = _np.clip((a - 22) / (255 - 22), 0, 1) * 255            # fuera el velo de la sombra (rectángulo tenue)
        rgb = im[..., :3] * (a2 / 255)                               # premultiplicado para cairo
        bgra = _np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], a2[..., 0]]).astype(_np.uint8)
        h, w = bgra.shape[:2]; buf = bytearray(bgra.tobytes())
        srf = _cairo.ImageSurface.create_for_data(buf, _cairo.FORMAT_ARGB32, w, h, w * 4)
        _SC[nombre] = srf; _SC["_buf_" + nombre] = buf
        a3 = _np.clip((a - 150) / 60, 0, 1) * 255                    # versión sin sombra, para la silueta a contraluz
        rgb3 = im[..., :3] * (a3 / 255)
        b3 = _np.dstack([rgb3[..., 2], rgb3[..., 1], rgb3[..., 0], a3[..., 0]]).astype(_np.uint8); buf3 = bytearray(b3.tobytes())
        _SC["_sol_" + nombre] = _cairo.ImageSurface.create_for_data(buf3, _cairo.FORMAT_ARGB32, w, h, w * 4); _SC["_bsol_" + nombre] = buf3
    return _SC[nombre]


_CAJA = {}


def caja_spr(nombre):
    """Caja de lo opaco del sprite (sin la sombra semitransparente): (x0, y0, x1, y1) en píxeles del PNG."""
    if nombre not in _CAJA:
        from PIL import Image
        a = Image.open(os.path.join(SPR, nombre + ".png")).getchannel("A").point(lambda v: 255 if v > 225 else 0)
        _CAJA[nombre] = a.getbbox()
    return _CAJA[nombre]


_PUNTOS = {}


def puntos(nombre):
    """Puntos clave que guardó Blender para el sprite (t4_sprites/_puntos.json): ancla, pivote, extremos…"""
    if not _PUNTOS:
        import json
        pj = os.path.join(SPR, "_puntos.json")
        if os.path.exists(pj):
            _PUNTOS.update(json.load(open(pj)))
    return _PUNTOS.get(nombre, {})


def punto(nombre, clave, x, y, s=1.0, flip=False):
    """Coordenadas de pantalla del punto `clave` del sprite dibujado con su ancla en (x, y) a escala s."""
    ax, ay = ancla(nombre); px, py = puntos(nombre)[clave]
    return (x + (px - ax) * s * (-1 if flip else 1), y + (py - ay) * s)


def ancla(nombre):
    """Punto de apoyo: el dado en ANCLA, el «ancla» de Blender o, si no, el centro de los pies (base de lo opaco)."""
    if nombre in ANCLA:
        return ANCLA[nombre]
    if "ancla" in puntos(nombre):
        return tuple(puntos(nombre)["ancla"])
    x0, y0, x1, y1 = caja_spr(nombre)
    return ((x0 + x1) / 2, y1)


def cima(nombre, x, y, s=1.0, flip=False):
    """Coordenadas de pantalla de lo alto del sprite (para ponerle un sombrero) dibujado en (x, y) a escala s."""
    from PIL import Image
    x0, y0, x1, y1 = caja_spr(nombre); ax, ay = ancla(nombre)
    a = Image.open(os.path.join(SPR, nombre + ".png")).getchannel("A").crop((x0, y0, x1, y0 + 30)).point(lambda v: 255 if v > 225 else 0)
    bx = a.getbbox(); cx = x0 + ((bx[0] + bx[2]) / 2 if bx else (x1 - x0) / 2)
    return (x + (cx - ax) * s * (-1 if flip else 1), y + (y0 - ay) * s)


def sprite(ctx, nombre, x, y, s=1.0, flip=False, sil=0.0, alpha=1.0, rot=0.0, aplasta=0.0, borde=(1.0, 0.75, 0.4)):
    """Dibuja el sprite con su punto de apoyo en (x, y). sil 0..1 = silueta a contraluz (negro con borde cálido);
    aplasta = squash/stretch al chocar o botar (Jager lo empuja, cae, salta)."""
    im = _spr(nombre); ax, ay = ancla(nombre)
    sx = s * (1 + aplasta * 0.25) * (-1 if flip else 1); sy = s * (1 - aplasta * 0.25)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sx, sy); ctx.translate(-ax, -ay)
    if sil <= 0.001:
        ctx.set_source_surface(im, 0, 0); ctx.paint_with_alpha(alpha)
    else:
        im0 = im; _spr(nombre); im = _SC["_sol_" + nombre]
        if sil < 1:
            ctx.set_source_surface(im0, 0, 0); ctx.paint_with_alpha(alpha * (1 - sil) * 0.0)
        ctx.push_group()
        ctx.set_source_surface(im, 0, 0); ctx.paint()
        ctx.set_operator(_cairo.OPERATOR_ATOP)
        ctx.set_source_rgba(*borde, sil); ctx.paint()                       # borde de contraluz
        ctx.set_operator(_cairo.OPERATOR_OVER)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
        ctx.push_group()
        ctx.set_source_surface(im, -6 / max(abs(sx), 0.1), 4); ctx.paint()  # silueta negra un poco desplazada → queda un filo de luz
        ctx.set_operator(_cairo.OPERATOR_ATOP); ctx.set_source_rgba(0.02, 0.02, 0.04, 1); ctx.paint()
        ctx.set_operator(_cairo.OPERATOR_OVER)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha * sil)
        if sil < 1:
            ctx.set_source_surface(im0, 0, 0); ctx.paint_with_alpha(alpha * (1 - sil))
    ctx.restore()


for _i in range(6):
    ANCLA[f"emu_ciclo{_i}"] = (520, 1050)


def emu_corre(lt, vel=14):
    """Fotograma del ciclo de carrera del emú (6 poses renderizadas en bucle; vel = fotogramas por segundo)."""
    if os.path.exists(os.path.join(SPR, "emu_ciclo5.png")):
        return f"emu_ciclo{int(lt * vel) % 6}"
    return "emu_corre1" if int(lt * vel) % 2 == 0 else "emu_corre2"


def sprite_mov(ctx, nombre, x, y, s, vx, flip=False, sil=0.0, **kw):
    """Sprite con estela de movimiento (motion blur) proporcional a su velocidad horizontal vx (px/s)."""
    n = min(4, int(abs(vx) / 350))
    for i in range(n, 0, -1):
        sprite(ctx, nombre, x - vx * 0.012 * i, y, s, flip, sil, alpha=0.18 * (n + 1 - i) / n, **kw)
    sprite(ctx, nombre, x, y, s, flip, sil, **kw)


def polvo_luz(ctx, lt, n=26, col=(1.0, 0.9, 0.65), zona=(0, 200, 1080, 1700)):
    """Motas de polvo/polen flotando a contraluz (capa de ambiente, siempre en movimiento)."""
    x0, y0, x1, y1 = zona
    for k in range(n):
        fx = (k * 0.6180339 % 1); fy = (k * 0.381966 % 1)
        x = x0 + (fx * (x1 - x0) + lt * (12 + k % 7 * 5) + 30 * math.sin(lt * 0.7 + k)) % (x1 - x0)
        y = y0 + (fy * (y1 - y0) - lt * (8 + k % 5 * 4)) % (y1 - y0)
        r = 2 + (k % 4) * 1.6; a = 0.25 + 0.25 * math.sin(lt * 2 + k)
        ctx.arc(x, y, r * 3, 0, 7); ctx.set_source_rgba(*col, a * 0.18); ctx.fill()
        ctx.arc(x, y, r, 0, 7); ctx.set_source_rgba(*col, a); ctx.fill()


def en_cabeza(ctx, jp, nombre, s=1.0, dy=0.0, rot=0.0):
    """Pone un sprite 3D (gorra, sombrero…) sobre la cabeza de Jager, siguiéndola."""
    from jager.rig import HEAD_R, world_joints
    hx, hy = world_joints(jp)["head"]
    sprite(ctx, nombre, hx, hy - HEAD_R * jp.scale * 0.62 + dy, s * jp.scale / 2.0, rot=rot)


def en_mano(ctx, jp, nombre, s=1.0, lado="r", dx=0.0, dy=0.0, rot=0.0, flip=False):
    """Sprite 3D sujeto en la mano de Jager (su ancla va a la mano)."""
    from jager.rig import world_joints
    hx, hy = world_joints(jp)[f"hand_{lado}"]
    sprite(ctx, nombre, hx + dx, hy + dy, s * jp.scale / 2.0, flip, rot=rot)
