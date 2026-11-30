"""Utilidades de animación y render a vídeo (cairo -> ffmpeg)."""
from __future__ import annotations

import math
import subprocess
from dataclasses import dataclass

import cairo

from .rig import Pose, mix_pose


def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def ease_out_back(t: float, s: float = 1.6) -> float:
    t = max(0.0, min(1.0, t)) - 1
    return t * t * ((s + 1) * t + s) + 1


@dataclass
class Key:
    t: float
    pose: Pose
    ease: str = "inout"   # inout | back | linear


class Timeline:
    """Fotogramas clave de poses. pose_at(t) interpola con suavizado."""

    def __init__(self, keys: list[Key]):
        self.keys = sorted(keys, key=lambda k: k.t)

    def pose_at(self, t: float) -> Pose:
        ks = self.keys
        if t <= ks[0].t:
            return ks[0].pose
        for a, b in zip(ks, ks[1:]):
            if a.t <= t <= b.t:
                u = (t - a.t) / max(1e-6, b.t - a.t)
                u = {"inout": ease_in_out, "back": ease_out_back,
                     "linear": lambda x: x}[b.ease](u)
                return mix_pose(a.pose, b.pose, u)
        return ks[-1].pose


class VideoWriter:
    """Escribe fotogramas cairo directamente a ffmpeg (H.264, yuv420p)."""

    def __init__(self, path: str, w: int = 1920, h: int = 1080, fps: int = 30,
                 audio: str | None = None):
        self.w, self.h, self.fps = w, h, fps
        cmd = ["ffmpeg", "-y", "-loglevel", "error",
               "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}", "-r", str(fps),
               "-i", "-"]
        if audio:
            cmd += ["-i", audio, "-c:a", "aac", "-b:a", "192k", "-shortest"]
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "18",
                "-pix_fmt", "yuv420p", "-movflags", "+faststart", path]
        self.proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        self.surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)

    def context(self) -> cairo.Context:
        ctx = cairo.Context(self.surface)
        ctx.set_antialias(cairo.ANTIALIAS_BEST)
        return ctx

    def write(self):
        self.surface.flush()
        self.proc.stdin.write(bytes(self.surface.get_data()))

    def close(self):
        self.proc.stdin.close()
        self.proc.wait()
        if self.proc.returncode:
            raise RuntimeError("ffmpeg falló")


# Fondo estándar del canal: papel cálido con viñeta suave
PAPER = (0.96, 0.94, 0.90)
GROUND = (0.80, 0.76, 0.69)


def paper_background(ctx: cairo.Context, w: int, h: int, ground_y: float | None = None):
    ctx.set_source_rgb(*PAPER)
    ctx.paint()
    g = cairo.RadialGradient(w / 2, h / 2, min(w, h) * 0.35, w / 2, h / 2, max(w, h) * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0.25, 0.18, 0.10, 0.18)
    ctx.set_source(g)
    ctx.paint()
    if ground_y is not None:
        ctx.set_source_rgb(*GROUND)
        ctx.set_line_width(5)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(w * 0.04, ground_y)
        ctx.line_to(w * 0.96, ground_y)
        ctx.stroke()


def text(ctx: cairo.Context, s: str, x: float, y: float, size: float = 48,
         color=(0.1, 0.1, 0.11), weight=cairo.FONT_WEIGHT_BOLD, align: str = "center",
         family: str = "Inter"):
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    dx = {"center": -ext.width / 2 - ext.x_bearing, "left": -ext.x_bearing,
          "right": -ext.width - ext.x_bearing}[align]
    ctx.move_to(x + dx, y)
    ctx.set_source_rgb(*color)
    ctx.show_text(s)


def shadow(ctx: cairo.Context, x: float, y: float, w: float = 90, alpha: float = 0.18):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(w, w * 0.16)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgba(0, 0, 0, alpha)
    ctx.fill()
