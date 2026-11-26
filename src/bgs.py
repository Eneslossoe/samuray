# -*- coding: utf-8 -*-
"""Arka plan ve dekor öğeleri."""
import json
import math
import os

import cairo

from core import (C, H, OUT, W, R, ellipse, fs, glow, lin, line, mix, poly, rad, rrect, set_c, shade,
                  smooth_poly, text, F_UI, clamp)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# --------------------------------------------------------------------------- doğa
def mountains(ctx, y_base, amp, col, seed=1, n=9, x0=-100, x1=W + 100, outline=False, snow=None, top_col=None):
    rng = R(seed)
    pts = [(x0, y_base + 400)]
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    peaks = []
    for i, x in enumerate(xs):
        y = y_base - amp * (0.45 + 0.55 * rng.random()) if i % 2 == 0 else y_base - amp * rng.uniform(0.1, 0.4)
        pts.append((x + rng.uniform(-30, 30), y))
        if i % 2 == 0:
            peaks.append(pts[-1])
    pts.append((x1, y_base + 400))
    ctx.move_to(*pts[0])
    smooth_poly(ctx, pts[1:-1] if False else pts, close=True)
    g = lin(0, y_base - amp, 0, y_base + 200, [(0, top_col or shade(col, 0.08)), (1, shade(col, -0.1))])
    fs(ctx, g, OUT if outline else None, 4 if outline else 0)
    return peaks


def fuji(ctx, cx, by, w=900, h=420, col=C("#5E7FA3"), snow=C("#F7F4EE"), outline=True):
    pts = [(cx - w / 2, by), (cx - w * 0.12, by - h * 0.93), (cx - w * 0.05, by - h), (cx + w * 0.05, by - h),
           (cx + w * 0.12, by - h * 0.93), (cx + w / 2, by)]
    poly(ctx, pts)
    fs(ctx, lin(0, by - h, 0, by, [(0, shade(col, 0.1)), (1, shade(col, -0.15))]), OUT if outline else None, 5)
    # kar başlığı
    sp = [(cx - w * 0.12, by - h * 0.93), (cx - w * 0.05, by - h), (cx + w * 0.05, by - h),
          (cx + w * 0.12, by - h * 0.93), (cx + w * 0.2, by - h * 0.7), (cx + w * 0.13, by - h * 0.74),
          (cx + w * 0.08, by - h * 0.64), (cx + w * 0.02, by - h * 0.76), (cx - w * 0.05, by - h * 0.66),
          (cx - w * 0.1, by - h * 0.77), (cx - w * 0.2, by - h * 0.7)]
    poly(ctx, sp)
    fs(ctx, snow, OUT if outline else None, 4)


def sun(ctx, cx, cy, r, col=C("#E64A3C"), glow_c=None, glow_r=None):
    if glow_c:
        glow(ctx, cx, cy, glow_r or r * 3, glow_c, 0.55)
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    set_c(ctx, col)
    ctx.fill()


def cloud(ctx, x, y, w, h=60, col=(1, 1, 1), alpha=0.9, outline=None):
    """Japon resim üslubunda uzun, kıvrımlı bulut bandı."""
    ctx.save()
    ctx.push_group()
    rrect(ctx, x, y, w, h, h / 2)
    n = max(2, int(w / (h * 1.1)))
    for i in range(n):
        cx = x + h * 0.6 + i * (w - h * 1.2) / max(1, n - 1)
        ctx.new_sub_path()
        ctx.arc(cx, y + h * 0.15, h * 0.55, 0, 2 * math.pi)
    set_c(ctx, col)
    ctx.fill()
    if outline:
        rrect(ctx, x, y, w, h, h / 2)
        fs(ctx, None, outline, 3)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(alpha)
    ctx.restore()


def pine(ctx, x, y, s=1.0, col=C("#2F5B3A"), trunk=C("#5A3B28"), seed=0, outline=True):
    rng = R(seed)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # gövde (kıvrık)
    ctx.move_to(-14, 0)
    ctx.curve_to(-20, -120, 30, -180, 6, -320)
    ctx.line_to(26, -318)
    ctx.curve_to(50, -180, 6, -120, 16, 0)
    ctx.close_path()
    fs(ctx, trunk, OUT if outline else None, 5)
    # yaprak tabakaları (bulut gibi)
    pads = [(0, -330, 120), (-90, -250, 90), (90, -220, 100), (-40, -170, 70), (70, -300, 70)]
    for (px, py, pw) in pads:
        px += rng.uniform(-10, 10)
        ctx.new_path()
        ctx.move_to(px - pw, py + 18)
        ctx.curve_to(px - pw, py - 30, px - pw * 0.4, py - 52, px, py - 46)
        ctx.curve_to(px + pw * 0.4, py - 52, px + pw, py - 30, px + pw, py + 18)
        ctx.close_path()
        fs(ctx, lin(0, py - 50, 0, py + 18, [(0, shade(col, 0.15)), (1, shade(col, -0.2))]),
           OUT if outline else None, 5)
        line(ctx, px - pw * 0.6, py, px + pw * 0.6, py, shade(col, -0.3), 2.5)
    ctx.restore()


def sakura(ctx, x, y, s=1.0, seed=0, bloom=C("#F6B6C8"), trunk=C("#5A3B33"), outline=True):
    rng = R(seed)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-18, 0)
    ctx.curve_to(-10, -100, -40, -160, -60, -230)
    ctx.line_to(-40, -236)
    ctx.curve_to(-10, -170, 10, -150, 20, -220)
    ctx.line_to(36, -216)
    ctx.curve_to(26, -120, 20, -80, 18, 0)
    ctx.close_path()
    fs(ctx, trunk, OUT if outline else None, 5)
    for i in range(14):
        bx = rng.uniform(-180, 160)
        by = rng.uniform(-330, -190)
        r = rng.uniform(50, 85)
        ctx.new_sub_path()
        ctx.arc(bx, by, r, 0, 2 * math.pi)
    set_c(ctx, OUT)
    ctx.set_line_width(10 if outline else 0.1)
    ctx.stroke_preserve()
    ctx.set_source(lin(0, -400, 0, -150, [(0, shade(bloom, 0.25)), (1, shade(bloom, -0.12))]))
    ctx.fill()
    rng2 = R(seed + 9)
    for i in range(50):
        ctx.arc(rng2.uniform(-200, 180), rng2.uniform(-380, -160), rng2.uniform(3, 7), 0, 2 * math.pi)
        set_c(ctx, (1, 1, 1, 0.6))
        ctx.fill()
    ctx.restore()


def bamboo(ctx, x, y, h, seed=0, col=C("#6E9A4E")):
    rng = R(seed)
    w = rng.uniform(16, 24)
    ctx.rectangle(x - w / 2, y - h, w, h)
    fs(ctx, lin(x - w / 2, 0, x + w / 2, 0, [(0, shade(col, 0.15)), (1, shade(col, -0.2))]), OUT, 3.5)
    seg = rng.uniform(70, 110)
    k = y - seg
    while k > y - h:
        line(ctx, x - w / 2, k, x + w / 2, k, shade(col, -0.4), 3)
        k -= seg
    for i in range(3):
        ly = y - h * rng.uniform(0.4, 0.95)
        sgn = rng.choice((-1, 1))
        ctx.move_to(x, ly)
        ctx.curve_to(x + sgn * 40, ly - 20, x + sgn * 70, ly - 10, x + sgn * 100, ly + 10)
        ctx.curve_to(x + sgn * 70, ly + 4, x + sgn * 40, ly + 4, x, ly)
        fs(ctx, shade(col, 0.05), OUT, 3)


def grass_tufts(ctx, y0, y1, n, seed, col):
    rng = R(seed)
    for _ in range(n):
        x = rng.uniform(0, W)
        y = rng.uniform(y0, y1)
        s = 0.6 + (y - y0) / max(1, (y1 - y0)) * 0.8
        for k in range(3):
            ctx.move_to(x + k * 6 * s, y)
            ctx.line_to(x + (k * 6 - 6 + rng.uniform(-4, 4)) * s, y - rng.uniform(14, 26) * s)
        set_c(ctx, col)
        ctx.set_line_width(3 * s)
        ctx.stroke()


# --------------------------------------------------------------------------- yapılar
def roof(ctx, x, y, w, h, col, over=24, curve=14, lw=5):
    """Kavisli Japon çatısı; (x,y) saçak sol alt köşesi."""
    ctx.move_to(x - over, y)
    ctx.curve_to(x - over * 0.4, y - curve * 0.3, x + 10, y - h * 0.9, x + w * 0.18, y - h)
    ctx.line_to(x + w * 0.82, y - h)
    ctx.curve_to(x + w - 10, y - h * 0.9, x + w + over * 0.4, y - curve * 0.3, x + w + over, y)
    ctx.curve_to(x + w + over * 0.4, y + 4, x + w * 0.5, y + 2, x - over, y)
    ctx.close_path()
    fs(ctx, lin(0, y - h, 0, y, [(0, shade(col, 0.15)), (1, shade(col, -0.15))]), OUT, lw)
    # kiremit çizgileri
    n = max(3, int(w / 22))
    for i in range(1, n):
        xx = x + w * i / n
        line(ctx, xx + (xx - (x + w / 2)) * 0.06, y - h + 4, xx + (xx - (x + w / 2)) * 0.2, y - 3, shade(col, -0.35), 2)
    # mahya
    rrect(ctx, x + w * 0.16, y - h - 7, w * 0.68, 10, 4)
    fs(ctx, shade(col, -0.25), OUT, 3.5)


def house(ctx, x, y, w=300, h=190, roof_col=C("#4A4E5A"), wall=C("#EFE3C8"), wood=C("#6B4A32"), lit=False,
          noren=None, door=True, two_floor=False):
    """(x,y) zemin sol köşesi."""
    # duvar
    ctx.rectangle(x, y - h, w, h)
    fs(ctx, wall, OUT, 5)
    # ahşap kirişler
    for k in range(5):
        xx = x + w * k / 4
        line(ctx, xx, y - h, xx, y, wood, 8)
    line(ctx, x, y - h * 0.55, x + w, y - h * 0.55, wood, 7)
    ctx.rectangle(x, y - h, w, h)
    fs(ctx, None, OUT, 5)
    # shoji pencere
    win_c = C("#FFE6A8") if lit else C("#F5EBD6")
    wx, wy, ww, wh = x + w * 0.56, y - h * 0.5, w * 0.36, h * 0.38
    ctx.rectangle(wx, wy, ww, wh)
    fs(ctx, win_c, OUT, 4)
    if lit:
        glow(ctx, wx + ww / 2, wy + wh / 2, ww, C("#FFC86A"), 0.35)
    for k in range(1, 4):
        line(ctx, wx + ww * k / 4, wy, wx + ww * k / 4, wy + wh, wood, 2.5)
    for k in range(1, 3):
        line(ctx, wx, wy + wh * k / 3, wx + ww, wy + wh * k / 3, wood, 2.5)
    if door:
        dx, dw = x + w * 0.1, w * 0.32
        ctx.rectangle(dx, y - h * 0.5, dw, h * 0.5)
        fs(ctx, shade(wood, -0.15), OUT, 4)
        line(ctx, dx + dw / 2, y - h * 0.5, dx + dw / 2, y, OUT, 3)
        if noren:
            for k in range(3):
                rrect(ctx, dx + k * dw / 3 + 2, y - h * 0.52, dw / 3 - 4, h * 0.24, 3)
                fs(ctx, noren, OUT, 3)
    roof(ctx, x, y - h, w, h * 0.42, roof_col, over=26, curve=16)
    if two_floor:
        ctx.rectangle(x + w * 0.15, y - h * 1.42 - h * 0.55, w * 0.7, h * 0.55)
        fs(ctx, wall, OUT, 5)
        for k in range(1, 4):
            line(ctx, x + w * 0.15 + w * 0.7 * k / 4, y - h * 1.97, x + w * 0.15 + w * 0.7 * k / 4, y - h * 1.42,
                 wood, 4)
        roof(ctx, x + w * 0.15, y - h * 1.97, w * 0.7, h * 0.35, roof_col, over=20, curve=12)


def castle(ctx, cx, by, s=1.0, wall=C("#F4EFE6"), roof_c=C("#3E4C5E"), stone=C("#8C8478"), gold=C("#E2B54A"),
           dark=False):
    """Çok katlı Japon kalesi (tenshu)."""
    ctx.save()
    ctx.translate(cx, by)
    ctx.scale(s, s)
    if dark:
        wall = C("#2D2A2E")
    # taş kaide (ishigaki)
    poly(ctx, [(-360, 0), (360, 0), (300, -170), (-300, -170)])
    fs(ctx, lin(0, -170, 0, 0, [(0, shade(stone, 0.1)), (1, shade(stone, -0.2))]), OUT, 6)
    rng = R(5)
    for row in range(5):
        yy = -170 + row * 34
        x = -300 - row * 12 + rng.uniform(0, 30)
        while x < 300 + row * 12:
            wdt = rng.uniform(40, 80)
            rrect(ctx, x + 2, yy + 3, wdt - 4, 28, 6)
            fs(ctx, shade(stone, rng.uniform(-0.1, 0.1)), shade(stone, -0.4), 2)
            x += wdt
    poly(ctx, [(-360, 0), (360, 0), (300, -170), (-300, -170)])
    fs(ctx, None, OUT, 6)
    # katlar
    tiers = [(-250, 250, -170, -300), (-200, 200, -340, -450), (-150, 150, -490, -580), (-100, 100, -620, -700)]
    for i, (xl, xr, yb, yt) in enumerate(tiers):
        ctx.rectangle(xl, yt, xr - xl, yb - yt)
        fs(ctx, lin(0, yt, 0, yb, [(0, wall), (1, shade(wall, -0.12))]), OUT, 5)
        # pencereler
        nwin = 5 - i
        for k in range(nwin):
            wx = xl + (xr - xl) * (k + 0.5) / nwin - 16
            wy = yt + (yb - yt) * 0.35
            ctx.rectangle(wx, wy, 32, 38)
            fs(ctx, C("#2A241F") if not dark else C("#FFB24A"), OUT, 3.5)
            for j in range(1, 3):
                line(ctx, wx + 32 * j / 3, wy, wx + 32 * j / 3, wy + 38, shade(wall, -0.3) if not dark else C("#7A3A10"), 2)
        # çatı
        rw = xr - xl
        roof(ctx, xl - 10, yt, rw + 20, 50 if i < 3 else 70, roof_c, over=44, curve=30, lw=5)
        # üçgen kalkan (chidori hafu)
        if i in (0, 2):
            poly(ctx, [(-60, yt - 26), (60, yt - 26), (0, yt - 86)])
            fs(ctx, wall, OUT, 4.5)
            poly(ctx, [(-74, yt - 22), (0, yt - 96), (74, yt - 22), (60, yt - 22), (0, yt - 80), (-60, yt - 22)])
            fs(ctx, roof_c, OUT, 4)
    # altın şaçihoko
    for sgn in (-1, 1):
        ctx.save()
        ctx.translate(sgn * 70, -778)
        ctx.scale(sgn, 1)
        ctx.move_to(0, 0)
        ctx.curve_to(-10, -30, 10, -50, 26, -46)
        ctx.curve_to(14, -36, 10, -18, 20, 0)
        ctx.close_path()
        fs(ctx, gold, OUT, 3.5)
        ctx.restore()
    ctx.restore()


def torii(ctx, cx, by, s=1.0, col=C("#C8352A")):
    ctx.save()
    ctx.translate(cx, by)
    ctx.scale(s, s)
    for sgn in (-1, 1):
        poly(ctx, [(sgn * 150 - 16, 0), (sgn * 150 + 16, 0), (sgn * 140 + 13, -380), (sgn * 140 - 13, -380)])
        fs(ctx, col, OUT, 5)
        rrect(ctx, sgn * 150 - 22, -26, 44, 26, 4)
        fs(ctx, C("#2A2422"), OUT, 4)
    rrect(ctx, -200, -330, 400, 28, 4)
    fs(ctx, col, OUT, 5)
    ctx.move_to(-250, -380)
    ctx.curve_to(-120, -392, 120, -392, 250, -380)
    ctx.line_to(240, -410)
    ctx.curve_to(120, -428, -120, -428, -240, -410)
    ctx.close_path()
    fs(ctx, C("#2A2422"), OUT, 5)
    rrect(ctx, -220, -392, 440, 18, 4)
    fs(ctx, col, OUT, 4)
    rrect(ctx, -22, -380, 44, 54, 3)
    fs(ctx, C("#2A2422"), OUT, 3)
    ctx.restore()


def stone_lantern(ctx, x, y, s=1.0, lit=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    stone = C("#9A968C")
    rrect(ctx, -40, -24, 80, 24, 4)
    fs(ctx, stone, OUT, 4)
    rrect(ctx, -14, -120, 28, 98, 4)
    fs(ctx, stone, OUT, 4)
    rrect(ctx, -36, -140, 72, 22, 4)
    fs(ctx, stone, OUT, 4)
    ctx.rectangle(-28, -196, 56, 56)
    fs(ctx, stone, OUT, 4)
    ctx.rectangle(-14, -182, 28, 28)
    fs(ctx, C("#FFC86A") if lit else C("#3A3632"), OUT, 3)
    if lit:
        glow(ctx, 0, -168, 90, C("#FFB347"), 0.5)
    poly(ctx, [(-60, -196), (60, -196), (20, -236), (-20, -236)])
    fs(ctx, stone, OUT, 4)
    ctx.arc(0, -244, 10, 0, 6.3)
    fs(ctx, stone, OUT, 3.5)
    ctx.restore()


def fence(ctx, x0, x1, y, h=70, col=C("#8A6A4A")):
    line(ctx, x0, y - h * 0.7, x1, y - h * 0.7, OUT, 10)
    line(ctx, x0, y - h * 0.7, x1, y - h * 0.7, col, 5)
    line(ctx, x0, y - h * 0.3, x1, y - h * 0.3, OUT, 10)
    line(ctx, x0, y - h * 0.3, x1, y - h * 0.3, col, 5)
    x = x0
    while x <= x1:
        rrect(ctx, x - 6, y - h, 12, h, 3)
        fs(ctx, col, OUT, 3.5)
        x += 60


def nobori(ctx, x, y, h=300, col=C("#F1E8D8"), mon=C("#2A2A30"), tilt=0, torn=False, wave_t=0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.radians(tilt))
    line(ctx, 0, 0, 0, -h, OUT, 9)
    line(ctx, 0, 0, 0, -h, C("#4A3020"), 4)
    line(ctx, 0, -h + 6, 56, -h + 6, OUT, 7)
    fw = 52
    fh = h * 0.62
    pts = [(4, -h + 8)]
    for k in range(7):
        yy = -h + 8 + fh * k / 6
        pts.append((4 + fw + math.sin(wave_t * 3 + k * 0.9) * 5, yy))
    if torn:
        pts += [(4 + fw * 0.7, -h + 8 + fh * 0.92), (4 + fw * 0.45, -h + 8 + fh * 0.78), (4 + fw * 0.2, -h + 8 + fh)]
    pts.append((4, -h + 8 + fh))
    poly(ctx, pts)
    fs(ctx, col, OUT, 4)
    ctx.arc(30, -h + 60, 15, 0, 6.3)
    fs(ctx, None, mon, 5)
    ctx.restore()


def tatami(ctx, y0, y1, col=C("#C9B57A"), edge=C("#3A4A3A"), vx=W / 2):
    ctx.rectangle(0, y0, W, y1 - y0)
    fs(ctx, lin(0, y0, 0, y1, [(0, shade(col, -0.12)), (1, shade(col, 0.08))]), None)
    # perspektif çizgiler
    for k in range(-8, 9):
        xb = vx + k * 260
        xt = vx + k * 120
        line(ctx, xt, y0, xb, y1, edge, 5)
    yy = y0
    step = 30
    while yy < y1:
        line(ctx, 0, yy, W, yy, shade(col, -0.25), 2.5)
        step *= 1.45
        yy += step


def shoji_wall(ctx, x, y, w, h, lit=False, wood=C("#5A3E2A")):
    ctx.rectangle(x, y, w, h)
    fs(ctx, C("#FFE9B8") if lit else C("#F3EAD7"), OUT, 5)
    nx = max(2, int(w / 60))
    ny = max(2, int(h / 70))
    for k in range(1, nx):
        line(ctx, x + w * k / nx, y, x + w * k / nx, y + h, wood, 3)
    for k in range(1, ny):
        line(ctx, x, y + h * k / ny, x + w, y + h * k / ny, wood, 3)
    ctx.rectangle(x, y, w, h)
    fs(ctx, None, wood, 9)


def fusuma_gold(ctx, x, y, w, h, seed=1):
    """Altın varaklı, çam resimli sürgülü kapı paneli."""
    ctx.rectangle(x, y, w, h)
    fs(ctx, lin(x, y, x + w, y + h, [(0, C("#F2D27A")), (0.5, C("#E2B54A")), (1, C("#C99A2E"))]), OUT, 5)
    # varak kareleri
    for i in range(int(w / 50) + 1):
        line(ctx, x + i * 50, y, x + i * 50, y + h, (0.6, 0.45, 0.1, 0.25), 1.5)
    for j in range(int(h / 50) + 1):
        line(ctx, x, y + j * 50, x + w, y + j * 50, (0.6, 0.45, 0.1, 0.25), 1.5)
    ctx.save()
    ctx.rectangle(x, y, w, h)
    ctx.clip()
    pine(ctx, x + w * 0.45, y + h + 40, s=h / 520, col=C("#3E6B45"), seed=seed, outline=True)
    ctx.restore()
    line(ctx, x + w / 2, y, x + w / 2, y + h, OUT, 4)


def andon(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    fl = 0.85 + 0.15 * math.sin(t * 13) * math.sin(t * 7.1)
    glow(ctx, 0, -80, 260, C("#FFB347"), 0.45 * fl)
    rrect(ctx, -34, -130, 68, 110, 6)
    fs(ctx, lin(0, -130, 0, -20, [(0, C("#FFE6A8")), (1, C("#F4B85A"))]), OUT, 4)
    for k in range(1, 3):
        line(ctx, -34, -130 + k * 37, 34, -130 + k * 37, C("#6B4A32"), 3)
    line(ctx, -30, -20, -30, 0, OUT, 6)
    line(ctx, 30, -20, 30, 0, OUT, 6)
    ctx.restore()


def candle(ctx, x, y, t=0.0, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    fl = 0.8 + 0.2 * math.sin(t * 17) * math.sin(t * 5.3)
    glow(ctx, 0, -70, 300, C("#FFB347"), 0.5 * fl)
    rrect(ctx, -10, -60, 20, 60, 3)
    fs(ctx, C("#F4EBD8"), OUT, 3.5)
    ctx.move_to(0, -95 - 6 * fl)
    ctx.curve_to(12, -78, 10, -62, 0, -62)
    ctx.curve_to(-10, -62, -12, -78, 0, -95 - 6 * fl)
    fs(ctx, C("#FFD45A"), C("#E0702A"), 2.5)
    ctx.restore()


# --------------------------------------------------------------------------- deniz
def waves(ctx, y, t, col=C("#2E5E8A"), foam=C("#F4F1E8"), amp=18, n=10, speed=40, seed=0, curl=True):
    rng = R(seed)
    off = (t * speed) % (W / n * 2)
    ctx.move_to(-200, H + 50)
    pts = []
    for i in range(-2, n * 2 + 3):
        x = -200 + i * W / n / 2 + off - W / n
        yy = y + (amp if i % 2 else -amp) * 0.5 + math.sin(t * 1.5 + i) * 4
        pts.append((x, yy))
    ctx.line_to(*pts[0])
    for i in range(1, len(pts)):
        x0, y0 = pts[i - 1]
        x1, y1 = pts[i]
        ctx.curve_to(x0 + (x1 - x0) * 0.5, y0, x0 + (x1 - x0) * 0.5, y1, x1, y1)
    ctx.line_to(W + 200, H + 50)
    ctx.close_path()
    fs(ctx, lin(0, y - amp, 0, y + 200, [(0, shade(col, 0.1)), (1, shade(col, -0.25))]), OUT, 4)
    if curl:
        for i in range(0, len(pts), 2):
            x, yy = pts[i]
            ctx.arc(x + 14, yy + 6, 12, math.pi, 1.9 * math.pi)
            fs(ctx, None, foam, 4)


def boat(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y + math.sin(t * 2) * 5)
    ctx.rotate(math.sin(t * 1.6) * 0.03)
    ctx.scale(s, s)
    ctx.move_to(-220, -40)
    ctx.line_to(240, -60)
    ctx.curve_to(200, 10, 120, 30, -150, 26)
    ctx.curve_to(-190, 20, -210, 0, -220, -40)
    fs(ctx, lin(0, -60, 0, 30, [(0, C("#8A5A35")), (1, C("#5A3820"))]), OUT, 5)
    line(ctx, -200, -22, 220, -40, C("#4A2E1A"), 3)
    ctx.restore()


# --------------------------------------------------------------------------- parçacıklar
def rain(ctx, t, n=160, seed=3, speed=1400, ang=0.18, alpha=0.45, length=40):
    rng = R(seed)
    set_c(ctx, (0.85, 0.9, 1.0, alpha))
    ctx.set_line_width(2.2)
    for _ in range(n):
        x0 = rng.uniform(-200, W + 200)
        y0 = rng.uniform(0, H)
        sp = speed * rng.uniform(0.8, 1.2)
        y = (y0 + t * sp) % (H + 100) - 50
        x = x0 - (y * ang)
        ctx.move_to(x, y)
        ctx.line_to(x - length * ang, y + length)
    ctx.stroke()


def snow(ctx, t, n=140, seed=5, speed=70, alpha=0.9, big=1.0):
    rng = R(seed)
    for _ in range(n):
        x0 = rng.uniform(0, W)
        y0 = rng.uniform(0, H)
        sp = speed * rng.uniform(0.6, 1.4)
        r = rng.uniform(2, 6) * big
        y = (y0 + t * sp) % (H + 40) - 20
        x = x0 + math.sin(t * rng.uniform(0.5, 1.5) + x0) * 30
        ctx.arc(x, y, r, 0, 2 * math.pi)
        set_c(ctx, (1, 1, 1, alpha * rng.uniform(0.5, 1)))
        ctx.fill()


def petals(ctx, t, n=40, seed=7, col=C("#F7B8CA"), speed=60, wind=80):
    rng = R(seed)
    for _ in range(n):
        x0 = rng.uniform(-200, W)
        y0 = rng.uniform(0, H)
        sp = speed * rng.uniform(0.6, 1.4)
        y = (y0 + t * sp) % (H + 40) - 20
        x = (x0 + t * wind * rng.uniform(0.6, 1.4) + math.sin(t * 2 + x0) * 25) % (W + 200) - 100
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(t * rng.uniform(1, 3) + x0)
        ellipse(ctx, 0, 0, 7, 4.5)
        set_c(ctx, (*col, 0.9))
        ctx.fill()
        ctx.restore()


def embers(ctx, t, n=60, seed=11):
    rng = R(seed)
    for _ in range(n):
        x0 = rng.uniform(0, W)
        y0 = rng.uniform(0, H)
        sp = rng.uniform(40, 120)
        y = H - ((H - y0 + t * sp) % (H + 40))
        x = x0 + math.sin(t * 2 + x0) * 30
        a = rng.uniform(0.4, 1)
        glow(ctx, x, y, 10, C("#FF9A3A"), a * 0.6)
        ctx.arc(x, y, 2.5, 0, 6.3)
        set_c(ctx, (1, 0.8, 0.4, a))
        ctx.fill()


def fog(ctx, t, y, col=(1, 1, 1), alpha=0.35, n=6, seed=2, speed=12, h=90):
    rng = R(seed)
    for i in range(n):
        w = rng.uniform(500, 900)
        x0 = rng.uniform(-400, W)
        x = (x0 + t * speed * rng.uniform(0.6, 1.4)) % (W + 900) - 700
        yy = y + rng.uniform(-60, 60)
        ctx.save()
        ctx.translate(x + w / 2, yy)
        ctx.scale(w / 2, h / 2)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
        g.add_color_stop_rgba(0, *col, alpha)
        g.add_color_stop_rgba(1, *col, 0)
        ctx.set_source(g)
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.fill()
        ctx.restore()


def smoke(ctx, t, x, y, scale=1.0, col=(0.25, 0.22, 0.22), alpha=0.5, seed=1, n=10):
    rng = R(seed)
    for i in range(n):
        ph = (t * 0.25 + i / n) % 1.0
        r = (30 + ph * 140) * scale
        xx = x + math.sin(ph * 5 + seed + i) * 40 * scale + ph * 60 * scale
        yy = y - ph * 500 * scale
        a = alpha * (1 - ph) * (0.7 + 0.3 * rng.random())
        ctx.set_source(rad(xx, yy, 0, r, [(0, (*col, a)), (0.6, (*col, a * 0.7)), (1, (*col, 0))]))
        ctx.arc(xx, yy, r, 0, 2 * math.pi)
        ctx.fill()


def birds(ctx, t, n=6, seed=4, y=260, speed=60, col=OUT, s=1.0):
    rng = R(seed)
    for i in range(n):
        x = (rng.uniform(0, W) + t * speed * rng.uniform(0.8, 1.2)) % (W + 200) - 100
        yy = y + rng.uniform(-80, 80) + math.sin(t * 2 + i) * 10
        flap = math.sin(t * 9 + i * 1.3) * 10 * s
        ctx.move_to(x - 22 * s, yy - flap)
        ctx.curve_to(x - 10 * s, yy - 8 * s, x - 4 * s, yy, x, yy + 4 * s)
        ctx.curve_to(x + 4 * s, yy, x + 10 * s, yy - 8 * s, x + 22 * s, yy - flap)
        set_c(ctx, col)
        ctx.set_line_width(4 * s)
        ctx.stroke()


def fire(ctx, x, y, s=1.0, t=0.0, seed=0):
    rng = R(seed)
    glow(ctx, x, y - 60 * s, 260 * s, C("#FF7A2A"), 0.55)
    for layer, col in enumerate((C("#E2402A"), C("#FF8A2A"), C("#FFD24A"))):
        sc = s * (1 - layer * 0.28)
        ctx.move_to(x - 70 * sc, y)
        for k in range(6):
            xx = x - 70 * sc + k * 28 * sc
            hh = (120 + 60 * math.sin(t * 9 + k * 1.7 + seed + rng.random())) * sc
            ctx.line_to(xx + 14 * sc, y - hh)
            ctx.line_to(xx + 28 * sc, y - hh * 0.4)
        ctx.line_to(x + 70 * sc, y)
        ctx.close_path()
        set_c(ctx, col)
        ctx.fill()


def gravestone(ctx, x, y, s=1.0, seed=0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    st = C("#8E8A84")
    rrect(ctx, -46, -26, 92, 26, 3)
    fs(ctx, shade(st, -0.1), OUT, 4)
    rrect(ctx, -30, -150, 60, 126, 4)
    fs(ctx, lin(-30, 0, 30, 0, [(0, shade(st, 0.15)), (1, shade(st, -0.15))]), OUT, 4)
    poly(ctx, [(-34, -150), (34, -150), (0, -172)])
    fs(ctx, shade(st, 0.05), OUT, 4)
    for k in range(3):
        line(ctx, 0, -132 + k * 26, 0, -116 + k * 26, OUT, 3)
    ctx.restore()


def incense(ctx, x, y, t, s=1.0):
    rrect(ctx, x - 26 * s, y - 30 * s, 52 * s, 30 * s, 5)
    fs(ctx, C("#5A4A3A"), OUT, 3.5)
    for k in range(3):
        xx = x - 10 * s + k * 10 * s
        line(ctx, xx, y - 30 * s, xx, y - 70 * s, C("#7A4A2A"), 2.5)
        for j in range(6):
            ph = (t * 0.4 + j / 6 + k * 0.13) % 1
            ctx.arc(xx + math.sin(ph * 8 + k) * 14 * s, y - 70 * s - ph * 220 * s, (6 + ph * 18) * s, 0, 6.3)
            set_c(ctx, (0.9, 0.9, 0.92, 0.22 * (1 - ph)))
            ctx.fill()


# --------------------------------------------------------------------------- harita
_japan = None


def japan_rings():
    global _japan
    if _japan is None:
        with open(os.path.join(ROOT, "assets", "data", "japan.json")) as f:
            _japan = json.load(f)
    return _japan


def map_proj(lon, lat, cx, cy, scale, lon0=136.0, lat0=36.0):
    x = cx + (lon - lon0) * scale * math.cos(math.radians(lat0))
    y = cy - (lat - lat0) * scale
    return x, y


def draw_japan(ctx, cx, cy, scale, land=C("#D8C49A"), sea=None, outline=C("#5A4632")):
    for ring in japan_rings():
        pts = [map_proj(lon, lat, cx, cy, scale) for lon, lat in ring]
        poly(ctx, pts)
        set_c(ctx, land)
        ctx.fill_preserve()
        set_c(ctx, outline)
        ctx.set_line_width(4)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()


def parchment(ctx, x=0, y=0, w=W, h=H, seed=1):
    if (x, y, w, h) == (0, 0, W, H):
        from core import paint_layer
        paint_layer(ctx, f"parch{seed}", lambda c: _parchment(c, 0, 0, W, H, seed))
        return
    _parchment(ctx, x, y, w, h, seed)


def _parchment(ctx, x=0, y=0, w=W, h=H, seed=1):
    ctx.rectangle(x, y, w, h)
    ctx.set_source(rad(x + w / 2, y + h / 2, 0, max(w, h) * 0.7,
                       [(0, C("#F3E3BE")), (0.7, C("#E2C996")), (1, C("#B8945E"))]))
    ctx.fill()
    rng = R(seed)
    for _ in range(60):
        ctx.arc(rng.uniform(x, x + w), rng.uniform(y, y + h), rng.uniform(10, 60), 0, 6.3)
        set_c(ctx, (0.5, 0.35, 0.15, rng.uniform(0.02, 0.05)))
        ctx.fill()


def sea_pattern(ctx, x, y, w, h, col=C("#8FB0B8"), line_c=C("#6F949E")):
    """Japon dalga deseni (seigaiha) ile deniz."""
    ctx.save()
    ctx.rectangle(x, y, w, h)
    set_c(ctx, col)
    ctx.fill_preserve()
    ctx.clip()
    r = 46
    row = 0
    yy = y
    while yy < y + h + r:
        xx = x - (r if row % 2 else 0)
        while xx < x + w + r:
            for k in range(3):
                ctx.new_sub_path()
                ctx.arc(xx, yy, r - k * 13, math.pi, 2 * math.pi)
            set_c(ctx, line_c)
            ctx.set_line_width(3)
            ctx.stroke()
            xx += 2 * r
        yy += r * 0.5
        row += 1
    ctx.restore()


def kanji(ctx, s, x, y, size, color=OUT, alpha=1.0):
    from core import F_JP
    text(ctx, s, x, y, size, F_JP, color, alpha=alpha)


def scroll_paper(ctx, x, y, w, h):
    rrect(ctx, x, y, w, h, 6)
    fs(ctx, lin(0, y, 0, y + h, [(0, C("#FBF3DF")), (1, C("#EEDDB8"))]), OUT, 5)
    for sy in (y - 10, y + h - 10):
        rrect(ctx, x - 20, sy, w + 40, 20, 8)
        fs(ctx, C("#6B3A1F"), OUT, 4)


def coin(ctx, x, y, r=22, col=C("#E2B54A")):
    ctx.arc(x, y, r, 0, 2 * math.pi)
    fs(ctx, lin(x - r, y - r, x + r, y + r, [(0, shade(col, 0.3)), (1, shade(col, -0.2))]), OUT, 4)
    ctx.rectangle(x - r * 0.28, y - r * 0.28, r * 0.56, r * 0.56)
    fs(ctx, shade(col, -0.45), None)


def koban(ctx, x, y, s=1.0):
    ellipse(ctx, x, y, 26 * s, 40 * s)
    fs(ctx, lin(x - 26 * s, y - 40 * s, x + 26 * s, y + 40 * s, [(0, C("#FFE9A0")), (1, C("#C99A2E"))]), OUT, 4)
    for k in range(-2, 3):
        line(ctx, x - 16 * s, y + k * 12 * s, x + 16 * s, y + k * 12 * s, (0.6, 0.45, 0.1, 0.6), 2)


def rice_bale(ctx, x, y, s=1.0):
    """Tawara pirinç çuvalı."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -60, -44, 120, 88, 40)
    fs(ctx, lin(0, -44, 0, 44, [(0, C("#E9D48E")), (1, C("#BFA25A"))]), OUT, 5)
    for k in range(-2, 3):
        line(ctx, k * 24, -42, k * 24, 42, shade(C("#BFA25A"), -0.25), 2)
    for xx in (-34, 34):
        line(ctx, xx, -44, xx, 44, OUT, 7)
        line(ctx, xx, -44, xx, 44, C("#7A5A2A"), 3)
    for sgn in (-1, 1):
        ellipse(ctx, sgn * 58, 0, 12, 40)
        fs(ctx, C("#D9C07A"), OUT, 4)
    ctx.restore()


def bowl_food(ctx, x, y, s=1.0, kind="rice", steam_t=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if kind == "tray":
        rrect(ctx, -90, -14, 180, 28, 6)
        fs(ctx, C("#2A1A14"), OUT, 4)
        ctx.restore()
        return
    colors = dict(rice=(C("#7A2E22"), C("#F7F3EA")), millet=(C("#5A4A3A"), C("#D9C27A")),
                  miso=(C("#3A2A20"), C("#B07A45")), pickle=(C("#C9B58A"), C("#E2C84A")),
                  fish=(C("#E9E1D0"), C("#B0B8C0")), red=(C("#A01E22"), C("#E9C9A0")))
    bc, fc = colors.get(kind, colors["rice"])
    if kind == "fish":
        ellipse(ctx, 0, 0, 60, 18)
        fs(ctx, bc, OUT, 4)
        ellipse(ctx, 0, -6, 40, 12)
        fs(ctx, fc, OUT, 3)
        poly(ctx, [(36, -6), (56, -18), (56, 6)])
        fs(ctx, fc, OUT, 3)
    elif kind == "pickle":
        ellipse(ctx, 0, 0, 40, 14)
        fs(ctx, bc, OUT, 4)
        for k in range(3):
            ellipse(ctx, -16 + k * 16, -6, 9, 6)
            fs(ctx, fc, OUT, 2.5)
    else:
        ctx.move_to(-40, -8)
        ctx.curve_to(-38, 30, 38, 30, 40, -8)
        ctx.close_path()
        fs(ctx, bc, OUT, 4)
        ellipse(ctx, 0, -8, 40, 10)
        fs(ctx, fc, OUT, 3.5)
        if kind in ("rice", "millet"):
            ellipse(ctx, 0, -14, 30, 10)
            fs(ctx, fc, OUT, 3)
    if steam_t is not None:
        for k in range(3):
            ph = (steam_t * 0.6 + k / 3) % 1
            ctx.move_to(-14 + k * 14, -24 - ph * 70)
            ctx.curve_to(-4 + k * 14, -40 - ph * 70, -24 + k * 14, -56 - ph * 70, -14 + k * 14, -72 - ph * 70)
            set_c(ctx, (1, 1, 1, 0.6 * (1 - ph)))
            ctx.set_line_width(4)
            ctx.stroke()
    ctx.restore()


def hourglass_logo(ctx, x, y, s=1.0, t=0.0):
    """Kanalın kum saati logosu (sadeleştirilmiş)."""
    if s <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.arc(0, 0, 120, 0, 2 * math.pi)
    fs(ctx, rad(0, 0, 0, 120, [(0, C("#3A2A1A")), (1, C("#120C08"))]), C("#C99A3E"), 6)
    gold = lin(-60, -90, 60, 90, [(0, C("#F2D27A")), (0.5, C("#C99A3E")), (1, C("#8A6420"))])
    for sy in (-1, 1):
        rrect(ctx, -60, sy * 82 - 8, 120, 16, 5)
        fs(ctx, gold, OUT, 3)
    for sx in (-1, 1):
        line(ctx, sx * 50, -74, sx * 50, 74, C("#8A6420"), 7)
    ctx.move_to(-38, -74)
    ctx.curve_to(-38, -20, -6, -10, -6, 0)
    ctx.curve_to(-6, 10, -38, 20, -38, 74)
    ctx.line_to(38, 74)
    ctx.curve_to(38, 20, 6, 10, 6, 0)
    ctx.curve_to(6, -10, 38, -20, 38, -74)
    ctx.close_path()
    fs(ctx, (0.9, 0.95, 1.0, 0.25), C("#E9E1D0"), 3)
    k = (t * 0.15) % 1
    poly(ctx, [(-30 * (1 - k), -60 + 50 * k), (30 * (1 - k), -60 + 50 * k), (0, -6)])
    set_c(ctx, C("#E8C25A"))
    ctx.fill()
    poly(ctx, [(-34, 72), (34, 72), (0, 72 - 50 * (0.3 + k * 0.7))])
    ctx.fill()
    line(ctx, 0, -6, 0, 70, C("#E8C25A"), 2)
    ctx.restore()
