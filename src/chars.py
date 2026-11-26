# -*- coding: utf-8 -*-
"""Kanal stilinde 2D karakterler: büyük yuvarlak kafa, iri beyaz gözler, kalın kontur."""
import math

import cairo

from core import (C, OUT, R, ellipse, fs, line, lin, mix, poly, rrect, set_c, shade, smooth_poly)

SKIN = C("#F2C79B")
SKIN_DARK = C("#D9A577")

# --------------------------------------------------------------------------- hazır karakterler
RONIN = dict(skin=SKIN, robe=C("#5D7388"), robe2=C("#EDE3CF"), hakama=C("#4A3A2E"), obi=C("#2B2420"),
             hair="ronin", hair_color=C("#231B17"), beard="stubble", swords=2, pattern="patch")
RONIN_KASA = dict(RONIN, hat="kasa")
SHOGUN = dict(skin=C("#EFC49A"), robe=C("#4B2C6E"), robe2=C("#F4E9D2"), hakama=None, obi=C("#C99A2E"),
              hair="chonmage", hair_color=C("#4A4040"), beard="shogun", swords=1, pattern="aoi",
              hat="eboshi", body="robe", haori=C("#2E1A47"), trim=C("#D4A93A"), age=1)
DAIMYO = dict(skin=SKIN, robe=C("#2F5D50"), robe2=C("#F4E9D2"), hakama=C("#3B3F55"), obi=C("#C8A04A"),
              hair="chonmage", hair_color=C("#1E1A18"), beard="mustache", swords=2, kamishimo=C("#2F5D50"),
              pattern="mon")
SAMURAI = dict(skin=SKIN, robe=C("#3E5A7A"), robe2=C("#EDE3CF"), hakama=C("#2D3446"), obi=C("#2B2420"),
               hair="chonmage", hair_color=C("#1E1A18"), swords=2, kamishimo=C("#46607F"))
PEASANT = dict(skin=C("#E7B48A"), robe=C("#8B6A45"), robe2=C("#D8C7A6"), hakama=None, obi=C("#5A4330"),
               hair="peasant", hair_color=C("#2A211C"), body="peasant", hat="sugegasa")
MERCHANT = dict(skin=C("#F4CDA5"), robe=C("#A0522D"), robe2=C("#F2E6CF"), hakama=None, obi=C("#3A2A20"),
                hair="chonmage", hair_color=C("#1E1A18"), body="robe", fat=1.25, haori=C("#6B3A1F"),
                pattern="coin")
MONK = dict(skin=C("#EBC09A"), robe=C("#3B3B3B"), robe2=C("#E9E1D0"), hakama=None, obi=C("#7A5B2E"),
            hair="bald", body="robe", kesa=C("#B8862F"))
BANDIT = dict(skin=C("#D9A57A"), robe=C("#3A3430"), robe2=C("#7A6A58"), hakama=C("#2A2521"), obi=C("#6B1E1E"),
              hair="ronin", hair_color=C("#1A1512"), beard="full", swords=1, hat="zukin", scar=True)
GUARD = dict(skin=SKIN, robe=C("#2E3B4E"), robe2=C("#E6DCC6"), hakama=C("#1F2633"), obi=C("#8E2B2B"),
             hair="chonmage", hair_color=C("#1E1A18"), swords=1, hat="jingasa")
MUSASHI = dict(skin=C("#E3B07F"), robe=C("#3F3A33"), robe2=C("#C9BBA0"), hakama=C("#59493A"), obi=C("#1F1A16"),
               hair="wild", hair_color=C("#16110E"), beard="full", swords=2, pattern="patch")
KOJIRO = dict(skin=C("#F3CFA8"), robe=C("#F1E8D8"), robe2=C("#FFFFFF"), hakama=C("#7A1F2B"), obi=C("#2B2420"),
              hair="long", hair_color=C("#1A1512"), swords=0, haori=C("#B3283A"))
CHILD = dict(skin=C("#F6D0A8"), robe=C("#7FA36B"), robe2=C("#F0E6D0"), hakama=None, obi=C("#C9643A"),
             hair="child", hair_color=C("#221A16"), body="peasant")
CHILD2 = dict(CHILD, robe=C("#D08A4E"), obi=C("#3E6A8A"))
WOMAN = dict(skin=C("#F6D3B0"), robe=C("#B85C7A"), robe2=C("#F7EBDD"), hakama=None, obi=C("#E2B54A"),
             hair="woman", hair_color=C("#1C1614"), body="robe")
SANADA = dict(skin=SKIN, robe=C("#A3191F"), robe2=C("#E6D5B8"), hakama=C("#7D1218"), obi=C("#2B2420"),
              hair="chonmage", hair_color=C("#1E1A18"), beard="mustache", armor=C("#B3171E"), hat="kabuto_sanada",
              swords=1)
TOKU_SOLDIER = dict(skin=SKIN, robe=C("#2B2B33"), robe2=C("#B9AE98"), hakama=C("#22222A"), obi=C("#2B2420"),
                    hair="chonmage", hair_color=C("#1E1A18"), armor=C("#33333D"), hat="jingasa", swords=1)
ASANO = dict(skin=SKIN, robe=C("#6A2B3A"), robe2=C("#F4E9D2"), hakama=C("#3E2A33"), obi=C("#C8A04A"),
             hair="chonmage", hair_color=C("#1E1A18"), swords=1, kamishimo=C("#7C3444"), pattern="mon",
             hat="eboshi_small")
KIRA = dict(skin=C("#ECC39C"), robe=C("#2F3B5E"), robe2=C("#F4E9D2"), hakama=None, obi=C("#C8A04A"),
            hair="chonmage", hair_color=C("#8D8D8D"), beard="goatee_grey", body="robe", hat="eboshi", age=1,
            haori=C("#24304D"))
RONIN47 = dict(skin=SKIN, robe=C("#1C1C22"), robe2=C("#E9E1D0"), hakama=C("#1C1C22"), obi=C("#2B2420"),
               hair="chonmage", hair_color=C("#1E1A18"), swords=2, pattern="dandara", hat="hachimaki",
               haori=C("#16161B"))
TASTER = dict(skin=SKIN, robe=C("#566B4F"), robe2=C("#EFE6D2"), hakama=C("#39432F"), obi=C("#2B2420"),
              hair="chonmage", hair_color=C("#1E1A18"), swords=0)
NEIGHBOR = dict(skin=C("#EDC09A"), robe=C("#6F6A8F"), robe2=C("#EDE3CF"), hakama=None, obi=C("#3A3030"),
                hair="peasant", hair_color=C("#2A211C"), body="peasant")
YUI = dict(skin=SKIN, robe=C("#2C2A3A"), robe2=C("#D9CFBC"), hakama=C("#22202C"), obi=C("#5A2A2A"),
           hair="chonmage", hair_color=C("#1E1A18"), beard="goatee", swords=2, haori=C("#1E1C28"))

# --------------------------------------------------------------------------- pozlar
# (sağ_omuz, sağ_dirsek, sol_omuz, sol_dirsek) — açı: 0=aşağı, + dışa/yukarı, - içe
POSES = {
    "rest": (10, 6, 10, 6),
    "hips": (42, -55, 42, -55),
    "wave": (12, 6, 125, 165),
    "point": (12, 6, 88, 92),
    "point_up": (12, 6, 150, 168),
    "cross": (22, -100, 22, -100),
    "front": (18, -62, 18, -62),
    "hold": (18, -62, 18, -62),
    "sword_ready": (14, -58, 22, -72),
    "raise": (150, 172, 150, 172),
    "cheer": (12, 6, 150, 172),
    "think": (12, 6, 22, -150),
    "shrug": (55, 130, 55, 130),
    "side_hold": (12, 6, 18, -8),
    "write": (12, 6, 22, -70),
    "fan": (12, 6, 22, -125),
    "bow": (18, -40, 18, -40),
    "bowl": (20, -78, 20, -66),
    "sad": (8, -10, 8, -10),
    "strike": (110, 140, 100, 128),
    "slash": (60, 20, 45, 0),
    "beg": (25, -85, 25, -85),
    "umbrella": (12, 6, 38, 150),
    "carry": (12, 6, 120, 150),
}


def _arm_pts(side, a1, a2, sx, sy, l1=56, l2=52):
    t1 = math.radians(a1)
    t2 = math.radians(a2)
    ex = sx + side * math.sin(t1) * l1
    ey = sy + math.cos(t1) * l1
    hx = ex + side * math.sin(t2) * l2
    hy = ey + math.cos(t2) * l2
    return (sx, sy), (ex, ey), (hx, hy)


def _limb(ctx, pts, color, w):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    set_c(ctx, OUT)
    ctx.set_line_width(w + 9)
    ctx.stroke_preserve()
    set_c(ctx, color)
    ctx.set_line_width(w)
    ctx.stroke()


def _blink(t, seed):
    rng = R(seed)
    period = rng.uniform(2.8, 4.2)
    off = rng.uniform(0, period)
    ph = (t + off) % period
    return ph < 0.13


# --------------------------------------------------------------------------- kılıçlar (bel)
_SWORDS = [  # (bağlantı dx, dy, açı, sap uzunluğu, kın uzunluğu, kalınlık, kın rengi)
    (40, -110, 24, 58, 170, 10, C("#1E1716")),
    (30, -100, 36, 42, 112, 9, C("#4A1C1C")),
]


def _belt_swords_back(ctx, n, fat=1.0):
    for (dx, dy, ang, hl, sl, wd, saya) in _SWORDS[:n]:
        a = math.radians(ang)
        ax, ay = dx * fat, dy
        bx, by = ax + math.cos(a) * sl, ay + math.sin(a) * sl
        ctx.move_to(ax, ay)
        ctx.line_to(bx, by)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        set_c(ctx, OUT)
        ctx.set_line_width(wd + 8)
        ctx.stroke_preserve()
        set_c(ctx, saya)
        ctx.set_line_width(wd)
        ctx.stroke()
        # kın ucu (kojiri)
        ctx.arc(bx, by, wd / 2 + 1, 0, 2 * math.pi)
        set_c(ctx, C("#C9A24A"))
        ctx.fill()


def _belt_swords_front(ctx, n, fat=1.0):
    for (dx, dy, ang, hl, sl, wd, saya) in _SWORDS[:n]:
        a = math.radians(ang + 180)
        ax, ay = dx * fat, dy
        ctx.save()
        ctx.translate(ax, ay)
        ctx.rotate(a)
        # sap
        rrect(ctx, 6, -wd / 2, hl, wd, wd / 2)
        fs(ctx, C("#2A2A35"), OUT, 4)
        ctx.save()
        rrect(ctx, 6, -wd / 2, hl, wd, wd / 2)
        ctx.clip()
        for k in range(int(hl // 9)):
            x = 10 + k * 9
            ctx.move_to(x, -wd / 2)
            ctx.line_to(x + 5, wd / 2)
            ctx.move_to(x, wd / 2)
            ctx.line_to(x + 5, -wd / 2)
        set_c(ctx, C("#E8E0CC"))
        ctx.set_line_width(2.2)
        ctx.stroke()
        ctx.restore()
        rrect(ctx, hl + 2, -wd / 2 - 1, 7, wd + 2, 3)
        fs(ctx, C("#C9A24A"), OUT, 3)
        # tsuba
        ellipse(ctx, 4, 0, 4.5, wd * 1.1)
        fs(ctx, C("#C9A24A"), OUT, 3.5)
        ctx.restore()


# --------------------------------------------------------------------------- arma/desen
def mon_aoi(ctx, cx, cy, r, col=C("#E8C25A")):
    """Tokugawa aoi arması (sadeleştirilmiş: daire içinde üç yaprak)."""
    ctx.save()
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    fs(ctx, None, col, r * 0.14)
    for k in range(3):
        a = -math.pi / 2 + k * 2 * math.pi / 3
        ctx.save()
        ctx.translate(cx, cy)
        ctx.rotate(a + math.pi / 2)
        ctx.move_to(0, 0)
        ctx.curve_to(-r * 0.55, -r * 0.2, -r * 0.45, -r * 0.8, 0, -r * 0.78)
        ctx.curve_to(r * 0.45, -r * 0.8, r * 0.55, -r * 0.2, 0, 0)
        set_c(ctx, col)
        ctx.fill()
        ctx.restore()
    ctx.restore()


def mon_circle(ctx, cx, cy, r, col=C("#F4E9D2")):
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    fs(ctx, None, col, r * 0.18)
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        ctx.arc(cx + math.cos(a) * r * 0.38, cy + math.sin(a) * r * 0.38, r * 0.3, 0, 2 * math.pi)
        set_c(ctx, col)
        ctx.fill()


# --------------------------------------------------------------------------- gövde
def _body(ctx, sp, walk, t):
    fat = sp.get("fat", 1.0)
    body = sp.get("body", "std")
    robe = sp["robe"]
    lw = 5.5
    sw, ww = 62 * fat, 50 * fat  # omuz / bel yarı genişliği

    # --- alt gövde
    if body == "robe":
        hem = 74 * fat
        sway = math.sin(walk) * 6 if walk is not None else 0
        poly(ctx, [(-ww, -108), (ww, -108), (hem + sway, -10), (-hem + sway, -10)])
        fs(ctx, lin(0, -108, 0, -10, [(0, robe), (1, shade(robe, -0.18))]), OUT, lw)
        line(ctx, 6, -100, 10 + sway, -12, shade(robe, -0.35), 3)
    elif body == "peasant":
        # dize kadar kimono + çıplak bacaklar
        lift_l = lift_r = 0
        if walk is not None:
            lift_l = max(0, math.sin(walk)) * 10
            lift_r = max(0, -math.sin(walk)) * 10
        for sx, lift in ((-20, lift_l), (20, lift_r)):
            rrect(ctx, sx - 11, -62 - lift, 22, 56, 9)
            fs(ctx, sp["skin"], OUT, 4.5)
            rrect(ctx, sx - 12, -40 - lift, 24, 22, 4)
            fs(ctx, C("#E6DCC6"), OUT, 3.5)
        poly(ctx, [(-ww, -108), (ww, -108), (ww + 10, -54), (-ww - 10, -54)])
        fs(ctx, lin(0, -108, 0, -54, [(0, robe), (1, shade(robe, -0.15))]), OUT, lw)
    else:
        hk = sp.get("hakama") or shade(robe, -0.3)
        sway = math.sin(walk) * 7 if walk is not None else 0
        poly(ctx, [(-ww - 2, -110), (ww + 2, -110), (72 * fat + sway, -12), (-72 * fat + sway, -12)])
        fs(ctx, lin(0, -110, 0, -12, [(0, hk), (1, shade(hk, -0.2))]), OUT, lw)
        # pliler
        for px in (-26, -8, 8, 26):
            line(ctx, px * fat, -100, px * 1.35 * fat + sway * 0.6, -16, shade(hk, -0.35), 3)
        line(ctx, 0, -70, sway * 0.5, -14, OUT, 4)

    # --- ayaklar
    fl = fr = 0
    if walk is not None:
        fl = math.sin(walk) * 12
        fr = -fl
    for fx, d in ((-30, fl), (30, fr)):
        ellipse(ctx, fx * fat + d, -6 - max(0, d) * 0.35, 23, 10)
        fs(ctx, C("#F2EDE2"), OUT, 4)
        line(ctx, fx * fat + d - 18, 0 - max(0, d) * 0.35, fx * fat + d + 18, 0 - max(0, d) * 0.35, C("#7A5A3A"), 5)

    # --- gövde (kimono üstü)
    torso = [(-sw, -184), (sw, -184), (ww + 3, -104), (-ww - 3, -104)]
    smooth = lin(-sw, 0, sw, 0, [(0, shade(robe, 0.08)), (0.6, robe), (1, shade(robe, -0.15))])
    poly(ctx, torso)
    fs(ctx, smooth, OUT, lw)

    # desenler
    pat = sp.get("pattern")
    ctx.save()
    poly(ctx, torso)
    ctx.clip()
    if pat == "patch":
        for (px, py, pw, ph, ang) in ((-40, -150, 26, 22, -8), (22, -128, 22, 18, 10)):
            ctx.save()
            ctx.translate(px, py)
            ctx.rotate(math.radians(ang))
            ctx.rectangle(0, 0, pw, ph)
            fs(ctx, shade(robe, -0.18), OUT, 2.5)
            for k in range(4):
                line(ctx, 3 + k * pw / 4, -3, 3 + k * pw / 4, 3, C("#E8DCC0"), 1.6)
            ctx.restore()
    elif pat == "coin":
        for px, py in ((-36, -150), (34, -140), (-20, -122)):
            ctx.arc(px, py, 7, 0, 2 * math.pi)
            fs(ctx, None, C("#E2B54A"), 3)
    elif pat == "dandara":
        pass
    ctx.restore()

    # yaka: iç beyaz V + dış koyu şerit
    r2 = sp.get("robe2", C("#EDE3CF"))
    poly(ctx, [(-24, -186), (24, -186), (2, -118)])
    fs(ctx, r2, OUT, 4)
    ctx.move_to(-30, -186)
    ctx.line_to(6, -112)
    ctx.move_to(30, -186)
    ctx.line_to(-2, -128)
    set_c(ctx, OUT)
    ctx.set_line_width(13)
    ctx.stroke_preserve()
    set_c(ctx, shade(robe, -0.3) if not sp.get("trim") else sp["trim"])
    ctx.set_line_width(7)
    ctx.stroke()

    # haori (ceket)
    if sp.get("haori"):
        hc = sp["haori"]
        for sgn in (-1, 1):
            pts = [(sgn * 30, -188), (sgn * (sw + 6), -186), (sgn * (ww + 12), -60 if body != "std" else -84),
                   (sgn * 22, -60 if body != "std" else -84)]
            poly(ctx, pts)
            fs(ctx, lin(0, -188, 0, -60, [(0, hc), (1, shade(hc, -0.2))]), OUT, lw)
            if pat == "dandara":
                # 47 ronin: siyah-beyaz üçgen etek deseni
                y0 = -84
                xs = sorted([sgn * 22, sgn * (ww + 12)])
                n = 3
                wseg = (xs[1] - xs[0]) / n
                for k in range(n):
                    x0 = xs[0] + k * wseg
                    poly(ctx, [(x0, y0), (x0 + wseg, y0), (x0 + wseg / 2, y0 - 22)])
                    fs(ctx, (1, 1, 1), OUT, 2.5)
        line(ctx, -22, -150, 22, -150, C("#E8DCC0"), 3)  # haori bağı

    # kamishimo (kanatlı omuz yeleği)
    if sp.get("kamishimo"):
        kc = sp["kamishimo"]
        for sgn in (-1, 1):
            pts = [(sgn * 24, -190), (sgn * (sw + 30), -198), (sgn * (sw + 22), -176), (sgn * 30, -118)]
            poly(ctx, pts)
            fs(ctx, lin(0, -198, 0, -118, [(0, shade(kc, 0.1)), (1, shade(kc, -0.15))]), OUT, lw)
        if pat == "mon":
            mon_circle(ctx, -44, -168, 9)
            mon_circle(ctx, 44, -168, 9)

    # zırh
    if sp.get("armor"):
        ac = sp["armor"]
        rrect(ctx, -sw + 6, -182, 2 * sw - 12, 84, 14)
        fs(ctx, lin(0, -182, 0, -98, [(0, shade(ac, 0.15)), (1, shade(ac, -0.2))]), OUT, lw)
        for k in range(5):
            y = -166 + k * 15
            line(ctx, -sw + 10, y, sw - 10, y, shade(ac, -0.45), 3)
            for j in range(-4, 5):
                ctx.arc(j * 12, y - 6, 1.6, 0, 6.3)
                set_c(ctx, C("#E8C25A"))
                ctx.fill()
        # etek plakaları
        for j in range(-2, 2):
            rrect(ctx, j * 30 + 2, -104, 28, 44, 6)
            fs(ctx, shade(ac, -0.1), OUT, 4)
            line(ctx, j * 30 + 4, -86, j * 30 + 28, -86, shade(ac, -0.45), 2.5)

    # kesa (keşiş)
    if sp.get("kesa"):
        poly(ctx, [(-sw + 4, -184), (-sw + 26, -184), (ww + 3, -104), (ww - 26, -104)])
        fs(ctx, sp["kesa"], OUT, 4)

    # obi
    rrect(ctx, -ww - 4, -118, 2 * ww + 8, 18, 5)
    fs(ctx, sp["obi"], OUT, 4.5)

    # arma (göğüs)
    if pat == "aoi":
        mon_aoi(ctx, -34, -158, 13)
        mon_aoi(ctx, 34, -158, 13)


# --------------------------------------------------------------------------- kafa
def _hair_back(ctx, sp, t):
    hc = sp.get("hair_color", OUT)
    h = sp.get("hair")
    if h == "ronin" and sp.get("hat") not in ("kasa", "zukin", "sugegasa"):
        # arkada dağınık at kuyruğu
        ctx.save()
        ctx.translate(14, -352)
        for k, a in enumerate((-40, -10, 20, 45)):
            ctx.save()
            ctx.rotate(math.radians(a + math.sin(t * 2 + k) * 4))
            ellipse(ctx, 0, -18, 10, 24)
            fs(ctx, hc, OUT, 4)
            ctx.restore()
        ctx.restore()
    elif h == "long":
        poly(ctx, [(-80, -300), (80, -300), (92, -170), (-92, -170)])
        fs(ctx, hc, OUT, 5)
    elif h == "wild":
        rng = R(7)
        pts = []
        for k in range(22):
            a = math.pi + k / 21 * math.pi * 1.0
            rr = 104 + (k % 2) * 22 + rng.uniform(-6, 6)
            pts.append((math.cos(a) * rr, -262 + math.sin(a) * rr * 0.95))
        pts += [(98, -200), (60, -175), (-60, -175), (-98, -200)]
        smooth_poly(ctx, pts)
        fs(ctx, hc, OUT, 5)
    elif h == "woman":
        ellipse(ctx, 0, -350, 52, 34)
        fs(ctx, hc, OUT, 5)
        line(ctx, -70, -360, 70, -340, C("#E2B54A"), 5)


def _hair_front(ctx, sp, t):
    hc = sp.get("hair_color", OUT)
    h = sp.get("hair")
    hcy = -262
    if h in ("chonmage", "peasant"):
        # yanlarda saç, ortası tıraşlı (sakayaki)
        ctx.save()
        ellipse(ctx, 0, hcy, 82, 78)
        ctx.clip()
        if h == "chonmage":
            ellipse(ctx, 0, hcy - 64, 54, 28)
            set_c(ctx, mix(sp["skin"], C("#B8C8D8"), 0.35))
            ctx.fill()
        for sgn in (-1, 1):
            poly(ctx, [(sgn * 90, hcy - 80), (sgn * 52, hcy - 70), (sgn * 60, hcy - 30), (sgn * 70, hcy + 8),
                       (sgn * 90, hcy + 10)])
            fs(ctx, hc, None)
        if h == "peasant":
            ellipse(ctx, 0, hcy - 70, 80, 36)
            fs(ctx, hc, None)
        ctx.restore()
        ellipse(ctx, 0, hcy, 82, 78)
        fs(ctx, None, OUT, 5.5)
        if h == "chonmage":
            # tepe topuzu (chonmage)
            rrect(ctx, -11, hcy - 104, 22, 34, 8)
            fs(ctx, hc, OUT, 4.5)
            line(ctx, -11, hcy - 82, 11, hcy - 82, C("#E9E1D0"), 4)
    elif h == "ronin":
        ctx.save()
        ellipse(ctx, 0, hcy, 82, 78)
        ctx.clip()
        pts = [(-95, hcy + 10), (-95, hcy - 95), (95, hcy - 95), (95, hcy + 10), (74, hcy - 2), (70, hcy - 30)]
        # dağınık perçem
        xs = [62, 42, 22, 2, -18, -38, -58]
        for i, x in enumerate(xs):
            pts.append((x + 6, hcy - 36 - (i % 2) * 14))
            pts.append((x - 6, hcy - 52))
        pts += [(-72, hcy - 28), (-76, hcy - 2)]
        poly(ctx, pts)
        fs(ctx, hc, None)
        ctx.restore()
        ellipse(ctx, 0, hcy, 82, 78)
        fs(ctx, None, OUT, 5.5)
        # dışa taşan kıl tutamları
        for (x, y, a) in ((-60, hcy - 64, -40), (-20, hcy - 80, -10), (30, hcy - 78, 15), (66, hcy - 56, 40)):
            ctx.save()
            ctx.translate(x, y)
            ctx.rotate(math.radians(a))
            poly(ctx, [(-9, 4), (0, -22), (9, 4)])
            fs(ctx, hc, OUT, 3.5)
            ctx.restore()
    elif h == "wild":
        ctx.save()
        ellipse(ctx, 0, hcy, 82, 78)
        ctx.clip()
        pts = [(-95, hcy + 20), (-95, hcy - 95), (95, hcy - 95), (95, hcy + 20), (72, hcy - 10)]
        for i, x in enumerate([55, 30, 5, -20, -45]):
            pts += [(x + 8, hcy - 30 - (i % 2) * 18), (x - 6, hcy - 50)]
        pts += [(-72, hcy - 10)]
        poly(ctx, pts)
        fs(ctx, hc, None)
        ctx.restore()
        ellipse(ctx, 0, hcy, 82, 78)
        fs(ctx, None, OUT, 5.5)
        rrect(ctx, -14, hcy - 112, 28, 36, 10)
        fs(ctx, hc, OUT, 4)
    elif h == "long":
        ctx.save()
        ellipse(ctx, 0, hcy, 82, 78)
        ctx.clip()
        poly(ctx, [(-95, hcy + 30), (-95, hcy - 95), (95, hcy - 95), (95, hcy + 30), (66, hcy - 20), (8, hcy - 48),
                   (-66, hcy - 20)])
        fs(ctx, hc, None)
        ctx.restore()
        ellipse(ctx, 0, hcy, 82, 78)
        fs(ctx, None, OUT, 5.5)
        rrect(ctx, -12, hcy - 112, 24, 40, 9)
        fs(ctx, hc, OUT, 4)
        line(ctx, -12, hcy - 84, 12, hcy - 84, C("#B3283A"), 5)
    elif h == "child":
        ellipse(ctx, 0, hcy - 74, 18, 14)
        fs(ctx, hc, OUT, 4)
        for sgn in (-1, 1):
            ellipse(ctx, sgn * 62, hcy - 40, 16, 12)
            fs(ctx, hc, OUT, 4)
    elif h == "woman":
        ctx.save()
        ellipse(ctx, 0, hcy, 82, 78)
        ctx.clip()
        poly(ctx, [(-95, hcy + 30), (-95, hcy - 95), (95, hcy - 95), (95, hcy + 30), (70, hcy - 20),
                   (0, hcy - 52), (-70, hcy - 20)])
        fs(ctx, hc, None)
        ctx.restore()
        for sgn in (-1, 1):
            ellipse(ctx, sgn * 84, hcy - 30, 22, 34)
            fs(ctx, hc, OUT, 5)
        ellipse(ctx, 0, hcy, 82, 78)
        fs(ctx, None, OUT, 5.5)
    elif h == "bald":
        ellipse(ctx, -28, hcy - 52, 16, 8)
        set_c(ctx, (1, 1, 1, 0.35))
        ctx.fill()

    if sp.get("age"):
        for sgn in (-1, 1):
            line(ctx, sgn * 48, hcy + 14, sgn * 40, hcy + 26, shade(sp["skin"], -0.25), 2.5)


def _hat(ctx, sp, t):
    hat = sp.get("hat")
    hcy = -262
    if not hat:
        return
    if hat == "kasa":
        # geniş konik hasır şapka
        col = C("#C9A46A")
        poly(ctx, [(-150, hcy - 48), (150, hcy - 48), (0, hcy - 128)])
        fs(ctx, lin(0, hcy - 128, 0, hcy - 48, [(0, shade(col, 0.15)), (1, shade(col, -0.12))]), OUT, 6)
        for k in range(-5, 6):
            line(ctx, 0, hcy - 124, k * 27, hcy - 50, shade(col, -0.3), 2)
        ellipse(ctx, 0, hcy - 48, 150, 10)
        fs(ctx, shade(col, -0.15), OUT, 5)
    elif hat == "sugegasa":
        col = C("#D4B47A")
        poly(ctx, [(-120, hcy - 50), (120, hcy - 50), (0, hcy - 112)])
        fs(ctx, col, OUT, 5.5)
        for k in range(-4, 5):
            line(ctx, 0, hcy - 108, k * 27, hcy - 52, shade(col, -0.3), 2)
    elif hat == "jingasa":
        col = C("#2A2A30")
        ctx.move_to(-120, hcy - 46)
        ctx.curve_to(-90, hcy - 120, 90, hcy - 120, 120, hcy - 46)
        ctx.close_path()
        fs(ctx, col, OUT, 5.5)
        mon_circle(ctx, 0, hcy - 80, 12, C("#C9A24A"))
    elif hat in ("eboshi", "eboshi_small"):
        hgt = 120 if hat == "eboshi" else 70
        ctx.move_to(-44, hcy - 60)
        ctx.curve_to(-50, hcy - 60 - hgt * 0.7, -10, hcy - 60 - hgt, 18, hcy - 60 - hgt)
        ctx.curve_to(40, hcy - 60 - hgt * 0.8, 48, hcy - 80, 44, hcy - 60)
        ctx.close_path()
        fs(ctx, lin(-40, 0, 40, 0, [(0, C("#2A2A2E")), (0.5, C("#4A4A52")), (1, C("#17171A"))]), OUT, 5.5)
        line(ctx, -30, hcy - 62 - hgt * 0.4, 30, hcy - 62 - hgt * 0.45, C("#5E5E68"), 2.5)
    elif hat in ("kabuto", "kabuto_sanada"):
        col = C("#A3191F") if hat == "kabuto_sanada" else C("#2B2B33")
        # ense korumalığı
        poly(ctx, [(-120, hcy - 4), (-88, hcy - 64), (88, hcy - 64), (120, hcy - 4), (90, hcy - 18), (-90, hcy - 18)])
        fs(ctx, shade(col, -0.1), OUT, 5)
        for k in range(3):
            line(ctx, -100 + k * 6, hcy - 22 - k * 14, 100 - k * 6, hcy - 22 - k * 14, shade(col, -0.45), 3)
        # kase
        ctx.arc(0, hcy - 54, 80, math.pi, 2 * math.pi)
        ctx.close_path()
        fs(ctx, lin(0, hcy - 134, 0, hcy - 54, [(0, shade(col, 0.2)), (1, shade(col, -0.1))]), OUT, 5.5)
        for k in range(-3, 4):
            line(ctx, k * 20, hcy - 128 + abs(k) * 6, k * 26, hcy - 58, shade(col, -0.4), 2.5)
        # alın siperi + tepelik
        rrect(ctx, -82, hcy - 66, 164, 16, 6)
        fs(ctx, shade(col, -0.2), OUT, 4)
        if hat == "kabuto_sanada":
            # geyik boynuzu tepelik
            for sgn in (-1, 1):
                ctx.move_to(sgn * 16, hcy - 120)
                ctx.curve_to(sgn * 40, hcy - 170, sgn * 70, hcy - 190, sgn * 66, hcy - 230)
                set_c(ctx, OUT)
                ctx.set_line_width(14)
                ctx.stroke_preserve()
                set_c(ctx, C("#E8C25A"))
                ctx.set_line_width(8)
                ctx.stroke()
                line(ctx, sgn * 46, hcy - 178, sgn * 80, hcy - 186, C("#E8C25A"), 6)
            mon_circle(ctx, 0, hcy - 100, 14, C("#E8C25A"))
        else:
            ctx.move_to(-60, hcy - 150)
            ctx.curve_to(-30, hcy - 110, 30, hcy - 110, 60, hcy - 150)
            set_c(ctx, OUT)
            ctx.set_line_width(14)
            ctx.stroke_preserve()
            set_c(ctx, C("#E8C25A"))
            ctx.set_line_width(8)
            ctx.stroke()
    elif hat == "hachimaki":
        ctx.save()
        ellipse(ctx, 0, hcy, 82, 78)
        ctx.clip()
        ctx.rectangle(-90, hcy - 50, 180, 20)
        fs(ctx, (1, 1, 1), OUT, 3.5)
        ctx.restore()
        for sgn in (-1, 1):
            ctx.save()
            ctx.translate(80 * sgn, hcy - 40)
            ctx.rotate(math.radians(sgn * 30 + math.sin(t * 6) * 6))
            rrect(ctx, 0 if sgn > 0 else -40, -6, 40, 12, 4)
            fs(ctx, (1, 1, 1), OUT, 3)
            ctx.restore()
    elif hat == "zukin":
        col = C("#24201E")
        ctx.save()
        ellipse(ctx, 0, hcy, 92, 88)
        ellipse(ctx, 0, hcy - 6, 62, 22)
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        fs(ctx, col, OUT, 5.5)
        ctx.restore()


def _face_base(ctx, sp):
    hcy = -262
    skin = sp["skin"]
    # kulaklar
    for sgn in (-1, 1):
        ellipse(ctx, sgn * 80, hcy + 6, 14, 18)
        fs(ctx, skin, OUT, 4.5)
    # kafa
    ellipse(ctx, 0, hcy, 82, 78)
    fs(ctx, lin(-80, hcy - 70, 80, hcy + 70, [(0, shade(skin, 0.1)), (0.55, skin), (1, shade(skin, -0.08))]), OUT, 5.5)
    # gölge hilali
    ctx.save()
    ellipse(ctx, 0, hcy, 82, 78)
    ctx.clip()
    ellipse(ctx, -22, hcy - 16, 88, 84)
    ellipse(ctx, 0, hcy, 120, 120)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    set_c(ctx, (*SKIN_DARK, 0.35))
    ctx.fill()
    ctx.restore()
    # yanak
    for sgn in (-1, 1):
        ellipse(ctx, sgn * 48, hcy + 22, 14, 8)
        set_c(ctx, (0.95, 0.45, 0.4, 0.28))
        ctx.fill()



def _features(ctx, sp, t, expr, gaze, talk, blink_seed):
    hcy = -262
    skin = sp["skin"]
    # sakal (yüzün altında)
    beard = sp.get("beard")
    if beard == "stubble":
        ctx.save()
        ellipse(ctx, 0, hcy, 82, 78)
        ctx.clip()
        ellipse(ctx, 0, hcy + 58, 70, 40)
        set_c(ctx, (0.25, 0.22, 0.25, 0.22))
        ctx.fill()
        rng = R(3)
        for _ in range(40):
            x = rng.uniform(-50, 50)
            y = hcy + rng.uniform(36, 72)
            ctx.arc(x, y, 1.4, 0, 6.3)
            set_c(ctx, (0.15, 0.12, 0.12, 0.5))
            ctx.fill()
        ctx.restore()
    elif beard == "full":
        ctx.move_to(-70, hcy + 10)
        ctx.curve_to(-70, hcy + 90, 70, hcy + 90, 70, hcy + 10)
        ctx.curve_to(50, hcy + 42, -50, hcy + 42, -70, hcy + 10)
        fs(ctx, sp.get("hair_color", OUT), OUT, 4)
    elif beard in ("goatee", "goatee_grey", "shogun"):
        bc = C("#9A9A9A") if beard == "goatee_grey" else sp.get("hair_color", OUT)
        poly(ctx, [(-14, hcy + 52), (14, hcy + 52), (0, hcy + 88)])
        fs(ctx, bc, OUT, 3.5)

    # gözler
    closed = _blink(t, blink_seed) or expr in ("sleep", "closed")
    gx, gy = gaze
    ey = hcy - 2
    brow = {"neutral": 0, "happy": -6, "sad": 16, "angry": -20, "surprised": -14, "worried": 14,
            "determined": -10, "smirk": -4, "sleep": 0, "closed": 4}.get(expr, 0)
    for sgn in (-1, 1):
        ex = sgn * 28
        if closed:
            ctx.move_to(ex - 15, ey + 2)
            ctx.curve_to(ex - 8, ey + 10, ex + 8, ey + 10, ex + 15, ey + 2)
            fs(ctx, None, OUT, 5)
        else:
            ry = 20 if expr != "surprised" else 23
            ellipse(ctx, ex, ey, 17, ry)
            fs(ctx, (1, 1, 1), OUT, 4.5)
            pr = 7.5 if expr != "surprised" else 5.5
            px, py = ex + gx * 6, ey + 2 + gy * 7
            ctx.arc(px, py, pr, 0, 2 * math.pi)
            set_c(ctx, OUT)
            ctx.fill()
            ctx.arc(px - 2.5, py - 2.5, 2.2, 0, 2 * math.pi)
            set_c(ctx, (1, 1, 1))
            ctx.fill()
            if expr == "angry" or expr == "determined":
                # üst göz kapağı
                poly(ctx, [(ex - 20, ey - 24), (ex + 20, ey - 24), (ex + 20, ey - 10 - sgn * 0),
                           (ex - 20, ey - 10)])
                set_c(ctx, sp["skin"])
                ctx.fill()
                line(ctx, ex - 17, ey - 9 - (-sgn) * 4, ex + 17, ey - 9 + (-sgn) * 4, OUT, 4)
        # kaş
        a = math.radians(brow) * -sgn
        bx, by = ex, ey - 32 - (6 if expr == "surprised" else 0)
        dx, dy = math.cos(a) * 16, math.sin(a) * 16
        line(ctx, bx - dx, by - dy, bx + dx, by + dy, sp.get("hair_color", OUT) if sp.get("hair") != "bald" else OUT, 7)

    # burun
    ctx.move_to(-4, hcy + 18)
    ctx.curve_to(2, hcy + 24, 8, hcy + 22, 8, hcy + 16)
    fs(ctx, None, shade(skin, -0.35), 3.5)

    # bıyık
    if beard in ("mustache", "full", "shogun"):
        bc = sp.get("hair_color", OUT)
        for sgn in (-1, 1):
            ctx.move_to(sgn * 4, hcy + 32)
            ctx.curve_to(sgn * 20, hcy + 28, sgn * 34, hcy + 34, sgn * 40, hcy + 46)
            fs(ctx, None, bc, 6)

    # ağız
    my = hcy + 42
    open_k = 0
    if talk:
        open_k = 0.5 + 0.5 * math.sin(t * 15) * math.sin(t * 7.3 + 1)
        open_k = max(0, open_k)
    if expr == "surprised":
        ellipse(ctx, 0, my + 4, 9, 12)
        fs(ctx, C("#5A1E1E"), OUT, 4)
    elif open_k > 0.15:
        ctx.move_to(-16, my - 2)
        ctx.curve_to(-14, my + 6 + 14 * open_k, 14, my + 6 + 14 * open_k, 16, my - 2)
        ctx.close_path()
        fs(ctx, C("#6A2222"), OUT, 4)
    elif expr in ("happy", "smirk"):
        ctx.move_to(-18, my - 4)
        ctx.curve_to(-10, my + 12, 10, my + 12, 18, my - 4)
        if expr == "happy":
            ctx.close_path()
            fs(ctx, C("#7A2828"), OUT, 4)
        else:
            fs(ctx, None, OUT, 4.5)
    elif expr in ("sad", "worried"):
        ctx.move_to(-14, my + 6)
        ctx.curve_to(-6, my - 4, 6, my - 4, 14, my + 6)
        fs(ctx, None, OUT, 4.5)
    elif expr == "angry":
        rrect(ctx, -16, my - 4, 32, 12, 4)
        fs(ctx, (1, 1, 1), OUT, 4)
        line(ctx, -16, my + 2, 16, my + 2, OUT, 2)
    elif expr == "sleep":
        ellipse(ctx, 0, my + 2, 6, 7)
        fs(ctx, C("#6A2222"), OUT, 3.5)
    else:
        ctx.move_to(-12, my + 1)
        ctx.curve_to(-4, my + 6, 4, my + 6, 12, my + 1)
        fs(ctx, None, OUT, 4.5)

    if sp.get("scar"):
        line(ctx, 40, hcy - 30, 58, hcy + 6, C("#B0605A"), 4)

    # kasa gölgesi
    if sp.get("hat") == "kasa":
        ctx.save()
        ellipse(ctx, 0, hcy, 82, 78)
        ctx.clip()
        ctx.rectangle(-90, hcy - 90, 180, 70)
        set_c(ctx, (0.1, 0.05, 0.0, 0.28))
        ctx.fill()
        ctx.restore()


# --------------------------------------------------------------------------- eşyalar
def draw_prop(ctx, name, hand_r, hand_l, t, ang=None):
    if not name:
        return
    if name in ("katana", "bokken", "oar", "nodachi"):
        hx = (hand_r[0] + hand_l[0]) / 2 if name != "nodachi" else hand_l[0]
        hy = (hand_r[1] + hand_l[1]) / 2 if name != "nodachi" else hand_l[1]
        a = math.radians(-60 if ang is None else ang)
        ctx.save()
        ctx.translate(hx, hy)
        ctx.rotate(a)
        L = {"katana": 210, "bokken": 200, "oar": 250, "nodachi": 260}[name]
        # sap
        rrect(ctx, -34, -7, 50, 14, 6)
        fs(ctx, C("#2A2A35") if name in ("katana", "nodachi") else C("#8A5A2E"), OUT, 4)
        if name in ("katana", "nodachi"):
            ellipse(ctx, 18, 0, 5, 15)
            fs(ctx, C("#C9A24A"), OUT, 3.5)
            ctx.move_to(22, -5)
            ctx.line_to(22 + L, -5)
            ctx.curve_to(22 + L + 14, -3, 22 + L + 14, 4, 22 + L, 5)
            ctx.line_to(22, 5)
            ctx.close_path()
            fs(ctx, lin(0, -5, 0, 5, [(0, C("#FFFFFF")), (0.5, C("#C9D3DC")), (1, C("#8D99A6"))]), OUT, 3.5)
            line(ctx, 30, -1, 18 + L, -1, (1, 1, 1, 0.7), 1.5)
        else:
            col = C("#B07A45") if name == "bokken" else C("#9A6A3A")
            ctx.move_to(14, -6)
            ctx.line_to(14 + L, -7 if name == "bokken" else -12)
            ctx.curve_to(14 + L + 12, -5, 14 + L + 12, 5, 14 + L, 7 if name == "bokken" else 12)
            ctx.line_to(14, 6)
            ctx.close_path()
            fs(ctx, col, OUT, 4)
        ctx.restore()
    elif name == "spear":
        hx, hy = hand_l
        line(ctx, hx, hy + 120, hx, hy - 260, OUT, 11)
        line(ctx, hx, hy + 120, hx, hy - 260, C("#7A4E2A"), 6)
        poly(ctx, [(hx - 9, hy - 258), (hx, hy - 320), (hx + 9, hy - 258)])
        fs(ctx, C("#C9D3DC"), OUT, 3.5)
    elif name == "fan":
        hx, hy = hand_l
        ctx.save()
        ctx.translate(hx, hy)
        ctx.rotate(math.radians(-30 + math.sin(t * 5) * 8))
        ctx.move_to(0, 0)
        ctx.arc(0, 0, 70, math.radians(-160), math.radians(-20))
        ctx.close_path()
        fs(ctx, lin(-60, -60, 60, 0, [(0, C("#F2C94C")), (1, C("#C9902A"))]), OUT, 4)
        for k in range(7):
            a = math.radians(-160 + k * 140 / 6)
            line(ctx, 0, 0, math.cos(a) * 68, math.sin(a) * 68, shade(C("#C9902A"), -0.3), 2)
        ctx.arc(0, -40, 12, 0, 6.3)
        set_c(ctx, C("#C8202A"))
        ctx.fill()
        ctx.restore()
    elif name == "bowl":
        hx = (hand_r[0] + hand_l[0]) / 2
        hy = (hand_r[1] + hand_l[1]) / 2 - 8
        ctx.move_to(hx - 36, hy - 10)
        ctx.curve_to(hx - 34, hy + 26, hx + 34, hy + 26, hx + 36, hy - 10)
        ctx.close_path()
        fs(ctx, C("#7A2E22"), OUT, 4)
        ellipse(ctx, hx, hy - 10, 36, 9)
        fs(ctx, C("#F6F1E6"), OUT, 3.5)
        line(ctx, hx + 10, hy - 16, hx + 46, hy - 62, C("#B07A45"), 4)
        line(ctx, hx + 18, hy - 14, hx + 56, hy - 56, C("#B07A45"), 4)
    elif name == "umbrella":
        hx, hy = hand_l
        line(ctx, hx, hy + 30, hx - 10, hy - 170, OUT, 8)
        line(ctx, hx, hy + 30, hx - 10, hy - 170, C("#6A4A2A"), 4)
        cx, cy = hx - 10, hy - 170
        ctx.move_to(cx - 150, cy + 40)
        ctx.curve_to(cx - 120, cy - 30, cx + 120, cy - 30, cx + 150, cy + 40)
        ctx.close_path()
        fs(ctx, lin(cx - 150, 0, cx + 150, 0, [(0, C("#B3283A")), (0.5, C("#D9483A")), (1, C("#8E1E2C"))]), OUT, 5)
        for k in range(-4, 5):
            line(ctx, cx, cy - 14, cx + k * 36, cy + 38, shade(C("#B3283A"), -0.35), 2)
    elif name == "scroll":
        hx = (hand_r[0] + hand_l[0]) / 2
        hy = (hand_r[1] + hand_l[1]) / 2
        rrect(ctx, hx - 70, hy - 50, 140, 70, 4)
        fs(ctx, C("#F6EBD2"), OUT, 4)
        for k in range(5):
            line(ctx, hx + 50 - k * 22, hy - 40, hx + 50 - k * 22, hy + 6 - (k % 2) * 12, OUT, 3)
        for sx in (-74, 74):
            rrect(ctx, hx + sx - 6, hy - 56, 12, 82, 5)
            fs(ctx, C("#8A5A2E"), OUT, 3)
    elif name == "permit":
        hx, hy = hand_l
        ctx.save()
        ctx.translate(hx, hy - 30)
        ctx.rotate(math.radians(-8))
        rrect(ctx, -34, -48, 68, 96, 4)
        fs(ctx, C("#F6EBD2"), OUT, 4)
        for k in range(3):
            line(ctx, 18 - k * 18, -36, 18 - k * 18, 20, OUT, 3)
        ctx.arc(-14, 30, 10, 0, 6.3)
        set_c(ctx, C("#C8202A"))
        ctx.fill()
        ctx.restore()
    elif name == "sake":
        hx, hy = hand_l
        ctx.save()
        ctx.translate(hx, hy - 20)
        ctx.rotate(math.radians(20))
        ctx.move_to(-8, -40)
        ctx.line_to(8, -40)
        ctx.curve_to(10, -20, 30, -10, 26, 20)
        ctx.curve_to(20, 40, -20, 40, -26, 20)
        ctx.curve_to(-30, -10, -10, -20, -8, -40)
        fs(ctx, C("#E9E1D0"), OUT, 4)
        ctx.restore()
    elif name == "lantern":
        hx, hy = hand_l
        line(ctx, hx, hy, hx + 30, hy - 70, C("#6A4A2A"), 5)
        cx, cy = hx + 30, hy - 20
        from core import glow
        glow(ctx, cx, cy + 20, 110, C("#FFB347"), 0.45)
        ellipse(ctx, cx, cy + 20, 26, 34)
        fs(ctx, C("#F4C04A"), OUT, 4)
        for k in range(-2, 3):
            line(ctx, cx - 26, cy + 20 + k * 11, cx + 26, cy + 20 + k * 11, shade(C("#F4C04A"), -0.3), 2)
    elif name == "hoe":
        hx, hy = hand_l
        line(ctx, hx - 10, hy + 90, hx + 10, hy - 150, OUT, 10)
        line(ctx, hx - 10, hy + 90, hx + 10, hy - 150, C("#8A5A2E"), 5)
        poly(ctx, [(hx + 10, hy - 150), (hx + 60, hy - 140), (hx + 62, hy - 120), (hx + 12, hy - 134)])
        fs(ctx, C("#9AA3AD"), OUT, 3.5)
    elif name == "abacus":
        hx = (hand_r[0] + hand_l[0]) / 2
        hy = (hand_r[1] + hand_l[1]) / 2
        rrect(ctx, hx - 60, hy - 30, 120, 50, 5)
        fs(ctx, C("#6A3A1F"), OUT, 4)
        for k in range(6):
            x = hx - 48 + k * 19
            line(ctx, x, hy - 24, x, hy + 14, C("#3A2414"), 2)
            for j in range(3):
                ellipse(ctx, x, hy - 14 + j * 11, 7, 4.5)
                fs(ctx, C("#2A1A10"), None)
    elif name == "staff":
        hx, hy = hand_l
        line(ctx, hx, hy + 120, hx, hy - 230, OUT, 10)
        line(ctx, hx, hy + 120, hx, hy - 230, C("#7A4E2A"), 5)
        ctx.arc(hx, hy - 250, 22, 0, 6.3)
        fs(ctx, None, C("#C9A24A"), 5)
    elif name == "nobori":
        hx, hy = hand_l
        line(ctx, hx, hy + 120, hx, hy - 330, OUT, 9)
        line(ctx, hx, hy + 120, hx, hy - 330, C("#4A3020"), 4)
        rrect(ctx, hx + 4, hy - 320, 60, 210, 3)
        fs(ctx, C("#F1E8D8"), OUT, 4)
        mon_circle(ctx, hx + 34, hy - 270, 18, C("#A3191F"))
    elif name == "brush":
        hx, hy = hand_l
        line(ctx, hx - 6, hy + 10, hx + 30, hy - 50, C("#6A4A2A"), 6)
        poly(ctx, [(hx - 6, hy + 10), (hx - 18, hy + 30), (hx + 2, hy + 18)])
        fs(ctx, OUT, None)


# --------------------------------------------------------------------------- ana fonksiyon
def draw_char(ctx, x, y, sp, t=0.0, s=1.0, face=1, pose="rest", expr="neutral", gaze=(0.0, 0.2), talk=False,
              walk=None, prop=None, prop_ang=None, seed=0, tilt=0.0, shadow=True, breathe=True, arms=None):
    ctx.save()
    ctx.translate(x, y)
    if shadow:
        ellipse(ctx, 0, 0, 95 * s * sp.get("fat", 1), 16 * s)
        set_c(ctx, (0, 0, 0, 0.22))
        ctx.fill()
    ctx.scale(s * face, s)
    if tilt:
        ctx.rotate(math.radians(tilt))
    bob = 0
    if walk is not None:
        bob = -abs(math.sin(walk)) * 9
    elif breathe:
        bob = math.sin(t * 2.1 + seed) * 1.6
    ctx.translate(0, bob)

    a = POSES.get(pose, POSES["rest"]) if arms is None else arms
    if walk is not None and pose == "rest":
        sw = math.sin(walk) * 18
        a = (10 + sw, 6 + sw, 10 - sw, 6 - sw)
    fat = sp.get("fat", 1.0)
    sxr, sxl, shy = -58 * fat, 58 * fat, -176
    arm_r = _arm_pts(-1, a[0], a[1], sxr, shy)
    arm_l = _arm_pts(1, a[2], a[3], sxl, shy)
    sleeve = sp.get("haori") or sp["robe"]
    arm_w = 30

    _hair_back(ctx, sp, t)
    # arkadaki uzun eşyalar
    if prop in ("spear", "nobori", "staff", "hoe"):
        draw_prop(ctx, prop, arm_r[2], arm_l[2], t, prop_ang)
    _belt_swords_back(ctx, sp.get("swords", 0), fat)
    _body(ctx, sp, walk, t)
    _belt_swords_front(ctx, sp.get("swords", 0), fat)

    for arm in (arm_r, arm_l):
        _limb(ctx, arm, sleeve, arm_w)
        # yen ağzı
        hx, hy = arm[2]
        ctx.arc(hx, hy, 14, 0, 2 * math.pi)
        fs(ctx, sp["skin"], OUT, 4.5)

    if prop and prop not in ("spear", "nobori", "staff", "hoe"):
        draw_prop(ctx, prop, arm_r[2], arm_l[2], t, prop_ang)

    _face_base(ctx, sp)
    _hair_front(ctx, sp, t)
    _features(ctx, sp, t, expr, gaze, talk, seed + 11)
    _hat(ctx, sp, t)
    ctx.restore()
    hr = (x + arm_r[2][0] * s * face, y + (arm_r[2][1] + bob) * s)
    hl = (x + arm_l[2][0] * s * face, y + (arm_l[2][1] + bob) * s)
    return dict(hand_r=hr, hand_l=hl, head=(x, y + (-262 + bob) * s))


def silhouette(ctx, x, y, s=1.0, col=(0.1, 0.08, 0.1), kind="samurai", walk=None, spear=False, banner=None):
    """Uzak ordular için hızlı siluet."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    bob = -abs(math.sin(walk)) * 6 if walk is not None else 0
    ctx.translate(0, bob)
    set_c(ctx, col)
    if spear:
        ctx.rectangle(30, -330, 5, 330)
        ctx.fill()
        poly(ctx, [(28, -330), (32.5, -370), (37, -330)])
        ctx.fill()
    if banner:
        ctx.rectangle(-34, -400, 5, 400)
        ctx.fill()
        ctx.rectangle(-30, -396, 48, 150)
        set_c(ctx, banner)
        ctx.fill()
        set_c(ctx, col)
    poly(ctx, [(-70, -8), (70, -8), (50, -110), (-50, -110)])
    ctx.fill()
    poly(ctx, [(-60, -186), (60, -186), (52, -100), (-52, -100)])
    ctx.fill()
    ellipse(ctx, 0, -262, 80, 76)
    ctx.fill()
    if kind == "samurai":
        rrect(ctx, -10, -366, 20, 30, 6)
        ctx.fill()
    elif kind == "kasa":
        poly(ctx, [(-150, -310), (150, -310), (0, -390)])
        ctx.fill()
    elif kind == "kabuto":
        ctx.arc(0, -316, 84, math.pi, 2 * math.pi)
        ctx.fill()
        poly(ctx, [(-120, -262), (-86, -320), (86, -320), (120, -262)])
        ctx.fill()
    ctx.restore()
