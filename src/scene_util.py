# -*- coding: utf-8 -*-
"""Sahneler için ortak yardımcılar."""
import math

from core import (C, H, OUT, W, F_UI, F_NUM, ease, ease_out, fs, label, lin, line, poly, pop, prog, rrect, set_c,
                  shade, text, R, ellipse, glow, ribbon, clamp)

SCENES = {}


def scene(fn):
    SCENES[fn.__name__] = fn
    return fn


class Info:
    """Sahne zamanlama bilgisi (sahneye göre yerel saniyeler)."""

    def __init__(self, entry, global_start):
        self.id = entry["id"]
        self.start = entry["start"]
        self.dur = entry["end"] - entry["start"]
        self.lines = [(ln["start"] - entry["start"], ln["dur"], ln["text"]) for ln in entry["lines"]]
        self.chapter = entry.get("chapter")

    def L(self, i):
        if not self.lines:
            return 0.0
        if i >= len(self.lines):
            return self.dur
        return self.lines[i][0]

    def LE(self, i):
        if i >= len(self.lines):
            return self.dur
        return self.lines[i][0] + self.lines[i][1]

    def word(self, i, w, occ=1, delay=0.0):
        """i. satırda `w` kelimesinin yaklaşık söylenme zamanı (karakter oranından)."""
        if i >= len(self.lines):
            return self.dur
        st, du, tx = self.lines[i]
        low = tx.lower()
        idx = -1
        for _ in range(occ):
            idx = low.find(w.lower(), idx + 1)
        if idx < 0:
            return st + delay
        # cümle sonu duraklamalarını hesaba kat
        pauses_before = sum(1 for ch in tx[:idx] if ch in ".?!:") * 0.18
        pauses_total = sum(1 for ch in tx if ch in ".?!:") * 0.18
        eff = max(0.1, du - pauses_total)
        return st + eff * (idx / max(1, len(tx))) + pauses_before + delay


def icon_house(ctx, x, y, s=1.0, col=C("#E9DCC0"), roof_c=C("#7A3A2A")):
    if s <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rectangle(-40, -40, 80, 60)
    fs(ctx, col, OUT, 5)
    poly(ctx, [(-58, -36), (0, -84), (58, -36)])
    fs(ctx, roof_c, OUT, 5)
    ctx.rectangle(-12, -10, 24, 30)
    fs(ctx, C("#6B4A32"), OUT, 4)
    ctx.restore()


def icon_question(ctx, x, y, s=1.0, a=1.0):
    if a <= 0 or s <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.push_group()
    ctx.arc(0, 0, 44, 0, 2 * math.pi)
    fs(ctx, (1, 1, 1), OUT, 5)
    poly(ctx, [(-10, 38), (10, 40), (-22, 66)])
    fs(ctx, (1, 1, 1), OUT, 5)
    ctx.arc(0, 0, 40, 0, 2 * math.pi)
    set_c(ctx, (1, 1, 1))
    ctx.fill()
    text(ctx, "?", 0, 2, 58, F_NUM, C("#C8202A"))
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def bubble(ctx, x, y, w, h, s_txt, size=36, a=1.0, tail=(0, 1), fill=(1, 1, 1), fg=OUT):
    if a <= 0:
        return
    ctx.save()
    ctx.push_group()
    rrect(ctx, x - w / 2, y - h / 2, w, h, h * 0.4)
    fs(ctx, fill, OUT, 5)
    tx, ty = tail
    poly(ctx, [(x + tx * 20 - 18, y + h / 2 - 4), (x + tx * 20 + 18, y + h / 2 - 4),
               (x + tx * 60, y + h / 2 + 40 * ty)])
    fs(ctx, fill, OUT, 5)
    rrect(ctx, x - w / 2 + 3, y - h / 2 + 3, w - 6, h - 6, h * 0.4)
    set_c(ctx, fill)
    ctx.fill()
    text(ctx, s_txt, x, y, size, F_UI, fg)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def thought(ctx, x, y, rx, ry, a=1.0, src=None):
    if a <= 0:
        return
    ctx.save()
    ctx.push_group()
    ellipse(ctx, x, y, rx, ry)
    fs(ctx, (1, 1, 1), OUT, 6)
    if src:
        for k, (dx, dy, r) in enumerate(((0.0, 1.0, 22), (0.35, 1.5, 15), (0.6, 1.9, 10))):
            ctx.arc(lerp_pt(x, src[0], dx), lerp_pt(y + ry * 0.9, src[1], dx), r, 0, 2 * math.pi)
            fs(ctx, (1, 1, 1), OUT, 5)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def lerp_pt(a, b, k):
    return a + (b - a) * k


def num_card(ctx, t, t0, num, title, sub=None, x=W / 2, y=150):
    """İş seçenekleri için numaralı başlık."""
    k = pop(t, t0, 0.4)
    if k <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    tw = max(560, len(title) * 34 + 200)
    rrect(ctx, -tw / 2 + 6, -64 + 10, tw, 128, 26)
    set_c(ctx, (0, 0, 0, 0.35))
    ctx.fill()
    rrect(ctx, -tw / 2, -64, tw, 128, 26)
    fs(ctx, lin(0, -64, 0, 64, [(0, C("#FFF4D6")), (1, C("#EBD3A0"))]), OUT, 6)
    ctx.arc(-tw / 2 + 64, 0, 50, 0, 2 * math.pi)
    fs(ctx, C("#C8202A"), OUT, 6)
    text(ctx, str(num), -tw / 2 + 64, 4, 70, F_NUM, (1, 1, 1), outline=C("#5A0A0E"), ow=3)
    text(ctx, title, 50, -8 if sub else 2, 54, F_UI, OUT)
    if sub:
        text(ctx, sub, 50, 38, 30, F_UI, C("#7A2A1A"))
    ctx.restore()


def name_card(ctx, t, t0, name, sub=None, x=W / 2, y=930, dur=None):
    a = ease(prog(t, t0, t0 + 0.4))
    if dur is not None:
        a *= 1 - ease(prog(t, t0 + dur - 0.4, t0 + dur))
    if a <= 0:
        return
    ctx.save()
    ctx.push_group()
    from core import text_w
    tw = max(text_w(ctx, name, 52), text_w(ctx, sub or "", 30)) + 120
    yy = y + (1 - a) * 30
    rrect(ctx, x - tw / 2, yy - 60, tw, 120 if sub else 90, 14)
    fs(ctx, (0.08, 0.06, 0.05, 0.85), C("#E2B54A"), 5)
    text(ctx, name, x, yy - (14 if sub else 0) - (0 if sub else 15), 52, F_UI, C("#FFF4D6"))
    if sub:
        text(ctx, sub, x, yy + 34, 30, F_UI, C("#E2B54A"))
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def stamp(ctx, t, t0, s_txt, x, y, size=90, col=C("#C8202A"), ang=-12):
    k = prog(t, t0, t0 + 0.22)
    if k <= 0:
        return
    sc = 2.2 - 1.2 * ease_out(k)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(ang))
    ctx.scale(sc, sc)
    from core import text_w
    tw = text_w(ctx, s_txt, size) + size * 0.7
    ctx.push_group()
    rrect(ctx, -tw / 2, -size * 0.75, tw, size * 1.5, 12)
    fs(ctx, None, col, size * 0.1)
    rrect(ctx, -tw / 2 + size * 0.12, -size * 0.63, tw - size * 0.24, size * 1.26, 8)
    fs(ctx, None, col, size * 0.04)
    text(ctx, s_txt, 0, 2, size, F_UI, col)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(1, k * 2) * 0.92)
    ctx.restore()


def crossout(ctx, x, y, r, k):
    """Kırmızı daire-çizgi 'yasak' işareti."""
    if k <= 0:
        return
    ctx.save()
    ctx.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * clamp(k * 1.5))
    set_c(ctx, OUT)
    ctx.set_line_width(r * 0.24)
    ctx.stroke_preserve()
    set_c(ctx, C("#D9282E"))
    ctx.set_line_width(r * 0.16)
    ctx.stroke()
    kk = clamp(k * 2 - 1)
    if kk > 0:
        a = math.radians(-45)
        x0, y0 = x - math.cos(a) * r * 0.7, y + math.sin(-a) * -r * 0.7
        x1, y1 = x + math.cos(a) * r * 0.7, y - math.sin(-a) * -r * 0.7
        line(ctx, x0, y0, x0 + (x1 - x0) * kk, y0 + (y1 - y0) * kk, OUT, r * 0.24)
        line(ctx, x0, y0, x0 + (x1 - x0) * kk, y0 + (y1 - y0) * kk, C("#D9282E"), r * 0.16)
    ctx.restore()


def red_x(ctx, x, y, r, k):
    if k <= 0:
        return
    for (a0, a1) in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
        kk = clamp(k)
        line(ctx, x + a0[0] * r, y + a0[1] * r, x + (a0[0] + (a1[0] - a0[0]) * kk) * r,
             y + (a0[1] + (a1[1] - a0[1]) * kk) * r, OUT, r * 0.45)
        line(ctx, x + a0[0] * r, y + a0[1] * r, x + (a0[0] + (a1[0] - a0[0]) * kk) * r,
             y + (a0[1] + (a1[1] - a0[1]) * kk) * r, C("#D9282E"), r * 0.28)


def counter_text(ctx, t, t0, t1, v0, v1, x, y, size, suffix="", fmt="{:,}", color=None):
    k = ease_out(prog(t, t0, t1))
    if t < t0:
        return
    v = int(round(v0 + (v1 - v0) * k))
    s = fmt.format(v).replace(",", ".") + suffix
    from core import big_number
    big_number(ctx, s, x, y, size)


def split_crack(ctx, t, x_top=1000, x_bot=920, glow_a=0.8, seed=3):
    """Küçük resimlerdeki gibi zikzak 'zaman kırığı' çizgisi."""
    rng = R(seed)
    pts = []
    n = 12
    for i in range(n + 1):
        y = -20 + (H + 40) * i / n
        x = x_top + (x_bot - x_top) * i / n + (rng.uniform(-30, 30) if 0 < i < n else 0)
        pts.append((x, y))
    if glow_a > 0:
        for w, a in ((40, 0.12), (22, 0.25), (10, 0.6)):
            ctx.move_to(*pts[0])
            for p in pts[1:]:
                ctx.line_to(*p)
            set_c(ctx, (1, 0.85, 0.45, a * glow_a))
            ctx.set_line_width(w)
            ctx.stroke()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    set_c(ctx, OUT)
    ctx.set_line_width(7)
    ctx.stroke()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    set_c(ctx, (1, 0.97, 0.85))
    ctx.set_line_width(2.5)
    ctx.stroke()
    return pts


def clip_left(ctx, pts):
    ctx.move_to(-10, -30)
    for p in pts:
        ctx.line_to(*p)
    ctx.line_to(-10, H + 30)
    ctx.close_path()
    ctx.clip()


def clip_right(ctx, pts):
    ctx.move_to(W + 10, -30)
    for p in pts:
        ctx.line_to(*p)
    ctx.line_to(W + 10, H + 30)
    ctx.close_path()
    ctx.clip()


def crack_pts(x_top=1000, x_bot=920, seed=3):
    rng = R(seed)
    pts = []
    n = 12
    for i in range(n + 1):
        y = -20 + (H + 40) * i / n
        x = x_top + (x_bot - x_top) * i / n + (rng.uniform(-30, 30) if 0 < i < n else 0)
        pts.append((x, y))
    return pts


def ground(ctx, y, col, h=None):
    ctx.rectangle(-50, y, W + 100, (h or H - y + 50))
    fs(ctx, lin(0, y, 0, H, [(0, shade(col, 0.05)), (1, shade(col, -0.2))]), None)
    line(ctx, -50, y, W + 50, y, shade(col, -0.35), 4)


def rays(ctx, cx, cy, t, col=(1, 0.9, 0.6), a=0.25, n=16, r=1600):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(t * 0.08)
    for i in range(n):
        ang = 2 * math.pi * i / n
        ctx.move_to(0, 0)
        ctx.arc(0, 0, r, ang, ang + math.pi / n)
        ctx.close_path()
    from core import rad
    ctx.set_source(rad(0, 0, 0, r, [(0, (*col, a)), (1, (*col, 0))]))
    ctx.fill()
    ctx.restore()


def faded(ctx, a, fn):
    """fn(ctx) çizimini a opaklığıyla uygula."""
    if a <= 0.003:
        return
    if a >= 0.997:
        fn(ctx)
        return
    ctx.push_group()
    fn(ctx)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
