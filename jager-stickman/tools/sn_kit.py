"""Kit compacto para Shorts nativos: escenas declarativas (frase de inicio → frase de fin)."""
from jager import Pose, pose
from shorts_nativos import RED, VScene, YEL, comment_card, cta_pill, sticker

WHITE = (1, 1, 1)
DARK = (0.08, 0.08, 0.1)


def esc(tm, a, b, cam, bg, jag=None, mid=None, front=None, sfx=None, show=True):
    """a/b: frase (o (frase, n)) o número. jag: (pose, x, ground, scale, expr) o función(lt)->Pose."""
    def t(v):
        if isinstance(v, (int, float)):
            return float(v)
        if isinstance(v, tuple):
            return tm.at(*v)
        return tm.at(v)

    class E(VScene):
        t0, t1 = t(a), t(b)
        show_jager = show and jag is not None

        def cam(self, lt):
            return cam(lt) if callable(cam) else cam

        def jager(self, lt):
            if jag is None:
                return pose("reposo", Pose(x=-2000, ground=900, scale=1.0), expr="neutral"), ()
            if callable(jag):
                return jag(lt), ()
            p, x, g, sc, ex = jag
            return pose(p, Pose(x=x, ground=g, scale=sc), expr=ex), ()

        def bg(self, ctx, lt):
            bg(ctx, lt)

        def mid(self, ctx, lt, jp):
            if mid:
                mid(ctx, lt, jp)

        def front(self, ctx, lt, jp):
            if front:
                front(ctx, lt, jp)

        def sfx(self):
            return sfx or []
    return E()


def st(s, x=540, y=300, size=110, col=YEL, rot=-4, bg=None):
    return lambda ctx, u: sticker(ctx, s, x, y, u, size, col, rot, bg)


def cierre(T, end, pregunta, a_preg, a_canal, a_final, titulo_largo):
    """Tarjeta de comentario + píldora al largo con su título corto."""
    return [
        (T(a_preg), T(a_canal), lambda ctx, u: comment_card(ctx, pregunta, u)),
        (T(a_canal), T(a_final), lambda ctx, u: cta_pill(ctx, u, titulo_largo, 34)),
    ]


def cierre_estreno(T, end, pregunta, a_preg, a_pill, a_final, texto):
    """Para Shorts que salen ANTES de su largo: tarjeta de comentario + píldora con la fecha de estreno."""
    return [
        (T(a_preg), T(a_final), lambda ctx, u: comment_card(ctx, pregunta, u)),
        (T(a_pill), T(a_final), lambda ctx, u: cta_pill(ctx, u, texto, 34)),
    ]
