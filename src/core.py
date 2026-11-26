# -*- coding: utf-8 -*-
"""Çizim çekirdeği: renkler, şekiller, yazılar, kurdeleler, etiketler, kamera, kaplamalar."""
import math
import os
import random

import cairo

# VIDEO_FORMAT=vertical → Reels/Shorts (1080x1920)
W, H = (1080, 1920) if os.environ.get("VIDEO_FORMAT") == "vertical" else (1920, 1080)


class SafeContext(cairo.Context):
    """Sıfır ölçek gibi tekil matrisleri engelleyen bağlam."""

    def scale(self, sx, sy):
        if abs(sx) < 0.02:
            sx = 0.02 if sx >= 0 else -0.02
        if abs(sy) < 0.02:
            sy = 0.02 if sy >= 0 else -0.02
        super().scale(sx, sy)
FPS = 30

F_NUM = "Luckiest Guy"     # büyük yıl/sayılar
F_UI = "Paytone One"       # kurdele, etiket, başlık
F_JP = "Yuji Boku"         # kanji

OUT = (0.13, 0.09, 0.07)   # kalın çizgi rengi (kanalın koyu kahve/siyahı)


def C(h, a=None):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return (r, g, b) if a is None else (r, g, b, a)


def mix(c1, c2, k):
    return tuple(a + (b - a) * k for a, b in zip(c1, c2))


def shade(c, k):
    """k<0 koyulaştır, k>0 aç."""
    return mix(c, (0, 0, 0), -k) if k < 0 else mix(c, (1, 1, 1), k)


# --------------------------------------------------------------------------- matematik
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, k):
    return a + (b - a) * k


def prog(t, a, b):
    if b <= a:
        return 1.0 if t >= a else 0.0
    return clamp((t - a) / (b - a))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in(x):
    x = clamp(x)
    return x ** 3


def ease_back(x, s=1.70158):
    x = clamp(x)
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


def pop(t, t0, d=0.35):
    """0'dan 1'e zıplayarak çıkış (ölçek için)."""
    return ease_back(prog(t, t0, t0 + d), 2.2)


def wobble(t, f=1.0, a=1.0, ph=0.0):
    return a * math.sin(t * f * 2 * math.pi + ph)


def R(seed):
    return random.Random(seed)


# --------------------------------------------------------------------------- şekiller
def set_c(ctx, c):
    if len(c) == 4:
        ctx.set_source_rgba(*c)
    else:
        ctx.set_source_rgb(*c)


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def ellipse(ctx, cx, cy, rx, ry):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(max(rx, 0.01), max(ry, 0.01))
    ctx.new_sub_path()
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()


def poly(ctx, pts, close=True):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    if close:
        ctx.close_path()


def smooth_poly(ctx, pts, close=True):
    """Noktalardan geçen yumuşak (Catmull-Rom) eğri."""
    n = len(pts)
    if n < 3:
        poly(ctx, pts, close)
        return
    P = pts + pts[:3] if close else [pts[0]] + pts + [pts[-1]]
    ctx.move_to(*P[1] if close else P[1])
    rng = range(1, n + 1) if close else range(1, n)
    for i in rng:
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        ctx.curve_to(*c1, *c2, *p2)
    if close:
        ctx.close_path()


def fs(ctx, fill=None, stroke=OUT, lw=5.0):
    """Doldur + kontur."""
    if fill is not None:
        if isinstance(fill, cairo.Pattern):
            ctx.set_source(fill)
        else:
            set_c(ctx, fill)
        if stroke is not None and lw > 0:
            ctx.fill_preserve()
        else:
            ctx.fill()
            return
    if stroke is not None and lw > 0:
        set_c(ctx, stroke)
        ctx.set_line_width(lw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    else:
        ctx.new_path()


def line(ctx, x0, y0, x1, y1, c=OUT, lw=4):
    ctx.move_to(x0, y0)
    ctx.line_to(x1, y1)
    set_c(ctx, c)
    ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()


def lin(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for off, c in stops:
        if len(c) == 4:
            g.add_color_stop_rgba(off, *c)
        else:
            g.add_color_stop_rgb(off, *c)
    return g


def rad(cx, cy, r0, r1, stops, cx1=None, cy1=None):
    g = cairo.RadialGradient(cx, cy, r0, cx if cx1 is None else cx1, cy if cy1 is None else cy1, r1)
    for off, c in stops:
        if len(c) == 4:
            g.add_color_stop_rgba(off, *c)
        else:
            g.add_color_stop_rgb(off, *c)
    return g


def glow(ctx, cx, cy, r, c, a=0.6):
    ctx.save()
    ctx.set_source(rad(cx, cy, 0, r, [(0, (*c, a)), (1, (*c, 0))]))
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


def sky(ctx, top, bottom, x=0, y=0, w=W, h=H, mid=None):
    stops = [(0, top), (1, bottom)] if mid is None else [(0, top), (0.55, mid), (1, bottom)]
    ctx.set_source(lin(0, y, 0, y + h, stops))
    ctx.rectangle(x, y, w, h)
    ctx.fill()


# --------------------------------------------------------------------------- yazı
def _font(ctx, font, size):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def text_w(ctx, s, size, font=F_UI):
    _font(ctx, font, size)
    return ctx.text_extents(s).x_advance


def text(ctx, s, x, y, size, font=F_UI, color=(1, 1, 1), align="center",
         outline=None, ow=0, shadow=None, sdx=0, sdy=6, alpha=1.0, spacing=0):
    """y = taban çizgisi değil, yazının dikey ortası."""
    if alpha <= 0.001 or not s:
        return
    _font(ctx, font, size)
    fe = ctx.font_extents()
    if spacing:
        widths = [ctx.text_extents(ch).x_advance + spacing for ch in s]
        tw = sum(widths) - spacing
    else:
        tw = ctx.text_extents(s).x_advance
    if align == "center":
        x0 = x - tw / 2
    elif align == "right":
        x0 = x - tw
    else:
        x0 = x
    base = y + (fe[0] - fe[1]) / 2 * 0.92

    def path(dx=0, dy=0):
        ctx.new_path()
        if spacing:
            xx = x0 + dx
            for ch, wd in zip(s, widths):
                ctx.move_to(xx, base + dy)
                ctx.text_path(ch)
                xx += wd
        else:
            ctx.move_to(x0 + dx, base + dy)
            ctx.text_path(s)

    ctx.save()
    if alpha < 1:
        ctx.push_group()
    if shadow is not None:
        path(sdx, sdy)
        if outline is not None and ow:
            set_c(ctx, shadow)
            ctx.set_line_width(ow * 2)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.stroke_preserve()
        set_c(ctx, shadow)
        ctx.fill()
    if outline is not None and ow:
        path()
        set_c(ctx, outline)
        ctx.set_line_width(ow * 2)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()
    path()
    if isinstance(color, cairo.Pattern):
        ctx.set_source(color)
    else:
        set_c(ctx, color)
    ctx.fill()
    if alpha < 1:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(alpha)
    ctx.restore()
    return tw


def big_number(ctx, s, cx, cy, size, alpha=1.0):
    """Küçük resimlerdeki krem rengi, koyu konturlu büyük yıl yazısı."""
    g = lin(0, cy - size * 0.45, 0, cy + size * 0.45, [(0, C("#FFF4D6")), (0.55, C("#F3D9A0")), (1, C("#D9A95C"))])
    text(ctx, s, cx, cy, size, F_NUM, color=g, outline=C("#3A2414"), ow=size * 0.06,
         shadow=(0, 0, 0, 0.45), sdx=size * 0.03, sdy=size * 0.05, alpha=alpha, spacing=size * 0.02)


def ribbon(ctx, cx, cy, s, size=54, w=None, color=C("#C8202A"), alpha=1.0, tilt=-2.0):
    """Kırmızı kurdele afiş (kanalın 'OLSAYDIN?' bandı)."""
    if alpha <= 0:
        return
    tw = text_w(ctx, s, size)
    w = w or tw + size * 1.6
    h = size * 1.45
    ctx.save()
    ctx.push_group()
    ctx.translate(cx, cy)
    ctx.rotate(math.radians(tilt))
    # kuyruklar
    dark = shade(color, -0.35)
    for sgn in (-1, 1):
        x_in = sgn * (w / 2 - size * 0.3)
        x_out = sgn * (w / 2 + size * 0.9)
        pts = [(x_in, -h / 2 + size * 0.28), (x_out, -h / 2 + size * 0.28), (x_out - sgn * size * 0.45, size * 0.28),
               (x_out, h / 2 + size * 0.28), (x_in, h / 2 + size * 0.28)]
        poly(ctx, pts)
        fs(ctx, dark, OUT, size * 0.07)
    # ana bant
    poly(ctx, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)])
    fs(ctx, lin(0, -h / 2, 0, h / 2, [(0, shade(color, 0.12)), (1, shade(color, -0.12))]), OUT, size * 0.08)
    # ince parlak şerit
    ctx.rectangle(-w / 2 + 6, -h / 2 + 7, w - 12, size * 0.09)
    set_c(ctx, (1, 1, 1, 0.25))
    ctx.fill()
    text(ctx, s, 0, 2, size, F_UI, (1, 1, 1), outline=C("#5A0A0E"), ow=size * 0.05,
         shadow=(0, 0, 0, 0.35), sdy=size * 0.06)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(alpha)
    ctx.restore()


def label(ctx, cx, cy, s, size=40, bg=(1, 1, 1), fg=OUT, alpha=1.0, scale=1.0, tilt=0, border=OUT):
    """Beyaz kutulu karakter etiketi ('KÖYLÜ', 'RAGNAR' gibi)."""
    if alpha <= 0 or scale <= 0.01:
        return
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(math.radians(tilt))
    ctx.scale(scale, scale)
    tw = text_w(ctx, s, size)
    w, h = tw + size * 0.8, size * 1.35
    ctx.push_group()
    rrect(ctx, -w / 2 + 4, -h / 2 + 6, w, h, size * 0.18)
    set_c(ctx, (0, 0, 0, 0.35))
    ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, size * 0.18)
    fs(ctx, bg, border, size * 0.09)
    text(ctx, s, 0, 1, size, F_UI, fg)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(alpha)
    ctx.restore()


def panel(ctx, x, y, w, h, fill=C("#FBF1DC"), alpha=1.0, r=22, lw=6):
    ctx.save()
    ctx.push_group()
    rrect(ctx, x + 6, y + 10, w, h, r)
    set_c(ctx, (0, 0, 0, 0.3))
    ctx.fill()
    rrect(ctx, x, y, w, h, r)
    fs(ctx, fill, OUT, lw)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(alpha)
    ctx.restore()


def caption(ctx, s, t, t0, y=960, size=46, dur=None):
    """Alt bilgi bandı (kısa açıklama)."""
    a = ease(prog(t, t0, t0 + 0.4))
    if dur is not None:
        a *= 1 - ease(prog(t, t0 + dur - 0.4, t0 + dur))
    if a <= 0:
        return
    tw = text_w(ctx, s, size)
    w = tw + 90
    x = W / 2 - w / 2
    yy = y + (1 - a) * 40
    ctx.save()
    ctx.push_group()
    rrect(ctx, x, yy - size * 0.85, w, size * 1.7, 18)
    fs(ctx, (0.08, 0.06, 0.05, 0.82), C("#E8C46A"), 4)
    text(ctx, s, W / 2, yy, size, F_UI, C("#FFF4D6"))
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def arrow(ctx, x0, y0, x1, y1, k=1.0, c=(1, 1, 1), lw=7, head=24):
    """Çizilerek uzayan ok."""
    if k <= 0:
        return
    x1 = x0 + (x1 - x0) * k
    y1 = y0 + (y1 - y0) * k
    ang = math.atan2(y1 - y0, x1 - x0)
    for col, w in ((OUT, lw + 6), (c, lw)):
        ctx.move_to(x0, y0)
        ctx.line_to(x1 - math.cos(ang) * head * 0.5, y1 - math.sin(ang) * head * 0.5)
        set_c(ctx, col)
        ctx.set_line_width(w)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    pts = [(x1, y1), (x1 - math.cos(ang - 0.45) * head, y1 - math.sin(ang - 0.45) * head),
           (x1 - math.cos(ang + 0.45) * head, y1 - math.sin(ang + 0.45) * head)]
    poly(ctx, pts)
    fs(ctx, c, OUT, 4)


def callout(ctx, t, t0, px, py, lx, ly, s, size=38):
    """Bir noktayı işaret eden etiket (görünüm sahnesi için)."""
    k = ease_out(prog(t, t0, t0 + 0.45))
    if k <= 0:
        return
    ctx.save()
    ctx.arc(px, py, 9 * k, 0, 2 * math.pi)
    fs(ctx, C("#FFD54A"), OUT, 4)
    mx, my = lerp(px, lx, k), lerp(py, ly, k)
    ctx.move_to(px, py)
    ctx.line_to(mx, my)
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(9)
    ctx.stroke()
    ctx.move_to(px, py)
    ctx.line_to(mx, my)
    ctx.set_source_rgb(1, 0.95, 0.8)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.restore()
    label(ctx, lx, ly, s, size, scale=pop(t, t0 + 0.25), bg=C("#FFF4D6"))


# --------------------------------------------------------------------------- kamera
class Cam:
    """Sahneye yavaş yakınlaşma / kaydırma (Ken Burns)."""

    def __init__(self, ctx, z=1.0, x=0.0, y=0.0, cx=W / 2, cy=H / 2):
        self.ctx = ctx
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(z, z)
        ctx.translate(-cx + x, -cy + y)

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.ctx.restore()


def shake(t, amt, f=23.0, seed=1):
    return (amt * math.sin(t * f + seed) * math.sin(t * f * 0.71 + 2 * seed),
            amt * math.sin(t * f * 1.13 + 3 * seed) * math.cos(t * f * 0.53))


# --------------------------------------------------------------------------- kaplamalar
_overlay_cache = {}


def _grain_surface(seed):
    import numpy as np
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (H // 2, W // 2)).astype("float32")
    a = np.clip(np.abs(n) * 7, 0, 22).astype("uint8")
    light = (n > 0)
    arr = np.zeros((H // 2, W // 2, 4), dtype="uint8")
    val = np.where(light, 255, 0).astype("uint16")
    # cairo premultiplied BGRA
    arr[..., 0] = (val * a // 255).astype("uint8")
    arr[..., 1] = (val * a // 255).astype("uint8")
    arr[..., 2] = (val * a // 255).astype("uint8")
    arr[..., 3] = a
    surf = cairo.ImageSurface.create_for_data(memoryview(arr.copy()), cairo.FORMAT_ARGB32, W // 2, H // 2)
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 2, H // 2)
    c = cairo.Context(out)
    c.set_source_surface(surf)
    c.paint()
    return out


def _vignette_surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(1.0, H / W)
    g = cairo.RadialGradient(0, 0, W * 0.32, 0, 0, W * 0.78)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0.05, 0.02, 0, 0.55)
    c.set_source(g)
    c.paint()
    c.restore()
    return s


def overlays(ctx, t, vignette=1.0, grain=True):
    if "vig" not in _overlay_cache:
        _overlay_cache["vig"] = _vignette_surface()
        _overlay_cache["grain"] = [_grain_surface(i) for i in range(4)]
    if vignette > 0:
        ctx.set_source_surface(_overlay_cache["vig"], 0, 0)
        ctx.paint_with_alpha(vignette)
    if grain:
        g = _overlay_cache["grain"][int(t * 12) % 4]
        ctx.save()
        ctx.scale(2, 2)
        ctx.set_source_surface(g, 0, 0)
        ctx.get_source().set_filter(cairo.FILTER_FAST)
        ctx.paint_with_alpha(0.55)
        ctx.restore()


def ink_wipe(ctx, k, seed=0, color=C("#14100C")):
    """Sahne geçişi: mürekkep fırça darbesi ekranı açar (k: 0→1)."""
    if k >= 1:
        return
    rng = R(seed)
    x_edge = lerp(-200, W + 300, ease_in(k) * 0.4 + ease_out(k) * 0.6)
    ctx.save()
    ctx.move_to(W + 400, -50)
    ctx.line_to(x_edge + 120, -50)
    n = 14
    for i in range(n + 1):
        y = -50 + (H + 100) * i / n
        ctx.line_to(x_edge + rng.uniform(-60, 60) + (i % 2) * 40, y)
    ctx.line_to(W + 400, H + 50)
    ctx.close_path()
    set_c(ctx, color)
    ctx.fill()
    # fırça izleri
    for i in range(6):
        y = rng.uniform(0, H)
        ctx.rectangle(x_edge - rng.uniform(40, 220), y, rng.uniform(80, 260), rng.uniform(4, 16))
        set_c(ctx, (*color[:3], 0.8))
        ctx.fill()
    ctx.restore()


def fade(ctx, a, color=(0, 0, 0)):
    if a <= 0:
        return
    set_c(ctx, (*color[:3], clamp(a)))
    ctx.paint()


# --------------------------------------------------------------------------- önbellekli katman
_layer_cache = {}


def cached(key, draw_fn, w=W, h=H, pad=0):
    """Statik bir katmanı bir kez çizip bitmap olarak saklar."""
    if key not in _layer_cache:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w + 2 * pad), int(h + 2 * pad))
        c = SafeContext(s)
        c.translate(pad, pad)
        draw_fn(c)
        _layer_cache[key] = (s, pad)
    return _layer_cache[key]


def paint_layer(ctx, key, draw_fn, dx=0, dy=0, w=W, h=H, pad=0, alpha=1.0):
    s, p = cached(key, draw_fn, w, h, pad)
    ctx.save()
    ctx.set_source_surface(s, dx - p, dy - p)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(alpha)
    ctx.restore()
