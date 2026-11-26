# -*- coding: utf-8 -*-
"""Sahneler 1: giriş → Bölüm 3."""
import math

from core import *  # noqa: F401,F403
from core import C, W, H, OUT
from chars import (draw_char, silhouette, RONIN, RONIN_KASA, SHOGUN, DAIMYO, SAMURAI, PEASANT, MERCHANT,
                   TASTER, NEIGHBOR, mon_aoi, mon_circle)
import chars as CH
from bgs import *  # noqa: F401,F403
from scene_util import *  # noqa: F401,F403

KANJI_NUM = "一二三四五六七八九"


# =========================================================================== GİRİŞ
def _bf_static(c):
    sky(c, C("#7D8DA0"), C("#E9C9A8"), mid=C("#B8B4B4"))
    glow(c, 1300, 360, 380, C("#FFE2B0"), 0.55)
    c.arc(1300, 360, 70, 0, 2 * math.pi)
    set_c(c, (1, 0.93, 0.8, 0.8))
    c.fill()
    mountains(c, 560, 220, C("#8A95A8"), seed=4, n=10)
    mountains(c, 640, 140, C("#6E7A86"), seed=7, n=8)
    ground(c, 700, C("#7A7456"))
    rng = R(12)
    # dağınık sancaklar ve mızraklar
    cols = [C("#F1E8D8"), C("#2A2A30"), C("#A3191F"), C("#E2B54A"), C("#3E5A7A")]
    for i in range(16):
        x = rng.uniform(40, W - 40)
        y = rng.uniform(720, 1060)
        s = 0.45 + (y - 700) / 380 * 0.7
        if rng.random() < 0.55:
            nobori(c, x, y, h=300 * s, col=rng.choice(cols), mon=rng.choice(cols), tilt=rng.uniform(-35, 35), torn=True)
        else:
            c.save()
            c.translate(x, y)
            c.rotate(math.radians(rng.uniform(-40, 40)))
            line(c, 0, 0, 0, -260 * s, OUT, 8 * s)
            line(c, 0, 0, 0, -260 * s, C("#5A3A22"), 4 * s)
            poly(c, [(-6 * s, -258 * s), (0, -300 * s), (6 * s, -258 * s)])
            fs(c, C("#B8C2CC"), OUT, 3)
            c.restore()
    # yerde miğfer
    c.save()
    c.translate(1520, 990)
    c.arc(0, 0, 60, math.pi, 2 * math.pi)
    c.close_path()
    fs(c, C("#3A3A44"), OUT, 5)
    c.move_to(-40, -50)
    c.curve_to(-20, -20, 20, -20, 40, -50)
    fs(c, None, C("#C9A24A"), 6)
    c.restore()


@scene
def battlefield(ctx, t, d, sc):
    t3 = sc.L(3)
    zoom_k = ease(prog(t, t3 - 0.5, t3 + 2.5))
    z = 1.0 + 0.06 * (t / d) + 0.34 * zoom_k
    with Cam(ctx, z, 0, 0, cx=lerp(W / 2, 900, zoom_k), cy=lerp(H / 2, 720, zoom_k)):
        paint_layer(ctx, "bf", _bf_static)
        for i, (x, y) in enumerate(((300, 700), (1650, 690), (980, 710))):
            smoke(ctx, t + i * 3, x, y, scale=1.0, col=(0.35, 0.33, 0.33), alpha=0.35, seed=i)
        birds(ctx, t, n=5, y=260, speed=45, col=(0.15, 0.13, 0.13), s=0.9)
        fog(ctx, t, 720, alpha=0.45, n=7, seed=3, speed=18)
        # ronin sisten çıkar
        a = ease(prog(t, sc.L(2) - 0.2, sc.L(2) + 1.8))
        if a > 0:
            walk = None
            x = 900
            if t < sc.L(2) + 2.2:
                walk = t * 5.5
                x = 900 - (1 - ease_out(prog(t, sc.L(2) - 0.2, sc.L(2) + 2.2))) * 260
            faded(ctx, a, lambda c: draw_char(c, x, 1000, RONIN, t, s=1.2, pose="rest",
                                               expr="sad" if t < t3 else "determined", gaze=(0.2, 0.6), walk=walk,
                                               seed=1))
        fog(ctx, t + 40, 980, alpha=0.4, n=6, seed=8, speed=25, h=120)
    caption(ctx, "SEKİGAHARA · 1600", t, 0.6, y=120, size=44, dur=sc.L(1) + 1.0)
    k = pop(t, sc.word(3, "ronin") + 0.2)
    if k > 0:
        label(ctx, 1260, 380, "RONİN", 72, scale=k, tilt=-4)
        ctx.save()
        text(ctx, "浪人", 1260, 500, 90, F_JP, C("#FFF4D6"), outline=OUT, ow=4, alpha=clamp(k))
        ctx.restore()


def _split_bg(ctx, t, pts, rain_on=True):
    ctx.save()
    clip_left(ctx, pts)
    sky(ctx, C("#3E4A5A"), C("#8C96A0"))
    mountains(ctx, 760, 160, C("#4E5866"), seed=3, n=6, x1=1100)
    ground(ctx, 800, C("#5A5E52"))
    if rain_on:
        rain(ctx, t, n=120, alpha=0.35)
    ctx.restore()
    ctx.save()
    clip_right(ctx, pts)
    sky(ctx, C("#F7D774"), C("#F2A24A"))
    rays(ctx, 1500, 420, t, a=0.35)
    castle(ctx, 1500, 800, s=0.62)
    ground(ctx, 800, C("#C9A060"))
    ctx.restore()


@scene
def hook_split(ctx, t, d, sc):
    pts = crack_pts()
    z = 1.04 - 0.04 * (t / d)
    with Cam(ctx, z):
        _split_bg(ctx, t, pts)
        split_crack(ctx, t)
        draw_char(ctx, 470, 1010, RONIN, t, s=1.35, pose="rest", expr="worried", gaze=(0.6, -0.3), seed=1)
        draw_char(ctx, 1460, 1010, SHOGUN, t, s=1.35, pose="fan", expr="smirk", gaze=(-0.6, 0), prop="fan", seed=2)
    # sorular
    items = [("yerdin", "bowl"), ("uyurdun", "house"), ("kazanırdın", "coin")]
    for i, (w, kind) in enumerate(items):
        t0 = sc.word(0, w) - 0.3
        k = pop(t, t0)
        if k <= 0.01:
            continue
        x, y = 170 + i * 220, 230 + (i % 2) * 70
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(k, k)
        ctx.arc(0, 0, 80, 0, 2 * math.pi)
        fs(ctx, C("#FFF4D6"), OUT, 6)
        if kind == "bowl":
            bowl_food(ctx, 0, 14, 1.0, "rice", steam_t=t)
        elif kind == "house":
            icon_house(ctx, 0, 30, 0.85)
        else:
            koban(ctx, -16, 4, 0.9)
            coin(ctx, 24, 18, 22)
        icon_question(ctx, 62, -62, 0.45)
        ctx.restore()
    k1 = pop(t, sc.L(1) + 0.2)
    label(ctx, 470, 560, "RONİN", 60, scale=k1, tilt=-3)
    label(ctx, 1460, 520, "ŞOGUN", 60, scale=pop(t, sc.word(1, "Şogun")), tilt=3)
    kv = pop(t, sc.word(1, "karşılaştırıldığında"))
    if kv > 0:
        ctx.save()
        ctx.translate(960, 560)
        ctx.scale(kv, kv)
        ctx.arc(0, 0, 70, 0, 2 * math.pi)
        fs(ctx, C("#C8202A"), OUT, 7)
        text(ctx, "VS", 0, 4, 64, F_NUM, (1, 1, 1), outline=C("#5A0A0E"), ow=3)
        ctx.restore()


@scene
def title_card(ctx, t, d, sc):
    pts = crack_pts()
    sh = shake(t, 14 * (1 - prog(t, 0.0, 0.5))) if t < 0.5 else (0, 0)
    sh2 = shake(t, 10 * (1 - prog(t, 0.9, 1.3))) if 0.9 < t < 1.3 else (0, 0)
    with Cam(ctx, 1.08 - 0.06 * ease(t / d), sh[0] + sh2[0], sh[1] + sh2[1]):
        _split_bg(ctx, t, pts)
        split_crack(ctx, t, glow_a=0.5 + 0.5 * ease(prog(t, 0.9, 1.2)))
        draw_char(ctx, 470, 1060, RONIN, t, s=1.45, pose="sword_ready", expr="determined", gaze=(0.6, 0),
                  prop="katana", prop_ang=-70, seed=1)
        draw_char(ctx, 1460, 1060, SHOGUN, t, s=1.45, pose="fan", expr="smirk", gaze=(-0.6, 0), prop="fan", seed=2)
    # beyaz flaş
    fade(ctx, 0.85 * (1 - prog(t, 0.9, 1.25)) if t > 0.9 else 0, (1, 1, 1))
    # büyük yıl
    k = ease_out(prog(t, 0.0, 0.35))
    if k > 0:
        y = lerp(-200, 170, k)
        big_number(ctx, "1600", W / 2, y, 210)
    ribbon(ctx, W / 2 + (1 - ease_back(prog(t, 0.35, 0.8))) * -1400, 330, "RONİN OLSAYDIN?", 70, tilt=-2)
    label(ctx, 470, 470, "RONİN", 64, scale=pop(t, 1.0), tilt=-4)
    label(ctx, 1460, 430, "ŞOGUN", 64, scale=pop(t, 1.15), tilt=4)
    hourglass_logo(ctx, 1810, 980, 0.5 * pop(t, 1.4), t)


@scene
def chapter(ctx, t, d, sc):
    num, title = sc.chapter
    idx = int(num.split()[-1]) - 1

    def _bg(c):
        c.set_source_rgb(*C("#15100C"))
        c.paint()
        sea_pattern(c, 0, 0, W, H, col=C("#15100C"), line_c=C("#2A2018"))
        kanji(c, KANJI_NUM[idx], 1560, 540, 520, color=C("#2E241C"))
    paint_layer(ctx, f"chapter_bg{idx}", _bg)
    # fırça darbesi
    k = ease_out(prog(t, 0.0, 0.55))
    ctx.save()
    ctx.rectangle(0, 0, W * k, H)
    ctx.clip()
    rng = R(idx + 3)
    ctx.move_to(160, 470)
    for i in range(30):
        x = 160 + i * 54
        ctx.line_to(x, 470 + rng.uniform(-14, 10))
    for i in range(30, -1, -1):
        x = 160 + i * 54
        ctx.line_to(x + rng.uniform(-10, 10), 640 + rng.uniform(-10, 16))
    ctx.close_path()
    set_c(ctx, C("#A3191F"))
    ctx.fill()
    for i in range(8):
        y = 480 + i * 20
        ctx.rectangle(140 + rng.uniform(0, 80), y, rng.uniform(1300, 1700), rng.uniform(2, 5))
        set_c(ctx, (0.45, 0.04, 0.06, 0.5))
        ctx.fill()
    ctx.restore()
    a = ease(prog(t, 0.3, 0.7))
    text(ctx, num, W / 2, 400, 54, F_UI, C("#E2B54A"), alpha=a, spacing=6)
    s = 1.0 + 0.04 * ease(prog(t, 0.3, d))
    ctx.save()
    ctx.translate(W / 2, 556)
    ctx.scale(s, s)
    text(ctx, title, 0, 0, 110, F_UI, C("#FFF4D6"), outline=OUT, ow=6, shadow=(0, 0, 0, 0.5), sdy=8, alpha=a)
    ctx.restore()
    fade(ctx, ease(prog(t, d - 0.35, d)) * 0.6)


# =========================================================================== BÖLÜM 1
@scene
def wave_kanji(ctx, t, d, sc):
    t1 = sc.L(1)
    k_sea = ease(prog(t, t1 - 0.6, t1 + 0.6))
    # kâğıt arka plan
    if k_sea < 1:
        ctx.save()
        ctx.translate(0, -H * k_sea)
        parchment(ctx, seed=4)
        for i, ch in enumerate("浪人"):
            tk = sc.word(0, "Ronin") + i * 0.5
            a = ease(prog(t, tk, tk + 0.6))
            sc_k = 1.15 - 0.15 * ease_out(prog(t, tk, tk + 0.6))
            ctx.save()
            ctx.translate(660 + i * 600, 470)
            ctx.scale(sc_k, sc_k)
            kanji(ctx, ch, 0, 0, 440, color=OUT, alpha=a)
            ctx.restore()
        tw = sc.word(0, "dalga")
        label(ctx, 660, 830, "DALGA", 64, scale=pop(t, tw), bg=C("#FFF4D6"))
        label(ctx, 1260, 830, "ADAM", 64, scale=pop(t, tw + 0.45), bg=C("#FFF4D6"))
        ribbon(ctx, W / 2, 120, "RONİN = DALGA ADAM", 56, alpha=ease(prog(t, tw + 0.6, tw + 1.0)))
        ctx.restore()
    if k_sea > 0:
        ctx.save()
        ctx.translate(0, H * (1 - k_sea))
        lt = t - t1
        sky(ctx, C("#E9D8B4"), C("#F6EBD2"))
        sun(ctx, 1500, 280, 110, C("#D9483A"))
        cloud(ctx, 200, 200, 520, 50, C("#FFFFFF"), 0.8)
        cloud(ctx, 1100, 140, 380, 40, C("#FFFFFF"), 0.7)
        fuji(ctx, 1150, 720, 700, 300, col=C("#6E8AA8"))
        waves(ctx, 640, lt, col=C("#2E5E8A"), amp=26, n=6, speed=30, seed=1)
        waves(ctx, 760, lt + 3, col=C("#25507A"), amp=34, n=5, speed=45, seed=2)
        # kaya + ronin
        poly(ctx, [(1300, H + 20), (1360, 880), (1500, 840), (1700, 860), (1820, 920), (1900, H + 20)])
        fs(ctx, lin(0, 840, 0, H, [(0, C("#6A635A")), (1, C("#3A3530"))]), OUT, 6)
        draw_char(ctx, 1580, 870, RONIN_KASA, t, s=0.95, pose="rest", expr="neutral", gaze=(-0.8, 0), seed=4,
                  face=-1)
        waves(ctx, 900, lt + 6, col=C("#1E446A"), amp=40, n=4, speed=65, seed=3)
        ctx.restore()
        caption(ctx, "SÜRÜKLENEN İNSAN", t, t1 + 1.2, y=980, size=50)


_TIERS = [("İMPARATOR · ŞOGUN", C("#E2B54A")), ("DAİMYO", C("#8E5AA8")), ("SAMURAY", C("#3E6FA8")),
          ("KÖYLÜ", C("#5E9A4E")), ("ZANAATKÂR", C("#B8743A")), ("TÜCCAR", C("#8C8C8C"))]


@scene
def pyramid(ctx, t, d, sc):
    parchment(ctx, seed=7)
    ribbon(ctx, W / 2, 95, "TOPLUM MERDİVENİ", 52, alpha=ease(prog(t, 0.2, 0.6)))
    times = [sc.word(0, "En tepede"), sc.word(1, "daimyo"), sc.word(1, "samuraylar"), sc.word(1, "köylüler"),
             sc.word(1, "zanaatkâr"), sc.word(1, "tüccar")]
    top, step = 190, 136
    heads = [SHOGUN, DAIMYO, SAMURAI, PEASANT, dict(PEASANT, hat=None, robe=C("#7A5A8A")), MERCHANT]
    for i, ((name, col), tt) in enumerate(zip(_TIERS, times)):
        k = ease_back(prog(t, tt, tt + 0.45), 1.6)
        if k <= 0.01:
            continue
        hw = 330 + i * 105
        y = top + i * step
        ctx.save()
        ctx.translate(W / 2, y + step / 2)
        ctx.scale(clamp(k, 0, 1.2), 1)
        ctx.translate(-W / 2, -y - step / 2)
        poly(ctx, [(W / 2 - hw + 60, y), (W / 2 + hw - 60, y), (W / 2 + hw, y + step - 10), (W / 2 - hw, y + step - 10)])
        fs(ctx, lin(0, y, 0, y + step, [(0, shade(col, 0.15)), (1, shade(col, -0.15))]), OUT, 6)
        text(ctx, name, W / 2, y + step / 2 - 4, 50, F_UI, (1, 1, 1), outline=OUT, ow=4)
        ctx.restore()
        # küçük karakter başı
        hk = pop(t, tt + 0.2)
        if hk > 0.01:
            ctx.save()
            ctx.translate(W / 2 - hw - 70 + 40 * (i == 0), y + step - 6)
            ctx.scale(hk, hk)
            draw_char(ctx, 0, 0, heads[i], t, s=0.36, pose="rest", expr="happy" if i != 2 else "determined",
                      shadow=False, seed=i)
            ctx.restore()
    # şogun parıltısı
    if t > times[0]:
        glow(ctx, W / 2, top + 60, 260, C("#FFE38A"), 0.35 * (0.6 + 0.4 * math.sin(t * 3)))


def _room_static(c):
    c.set_source_rgb(*C("#3A2A1E"))
    c.paint()
    for i in range(4):
        fusuma_gold(c, 80 + i * 440, 120, 420, 560, seed=i)
    c.rectangle(0, 100, W, 22)
    fs(c, C("#4A2E1A"), OUT, 4)
    tatami(c, 680, H)
    # yükseltilmiş kürsü
    c.rectangle(1080, 640, 900, 90)
    fs(c, lin(0, 640, 0, 730, [(0, C("#7A4A2A")), (1, C("#4A2A16"))]), OUT, 6)
    c.rectangle(1080, 610, 900, 40)
    fs(c, C("#C9B57A"), OUT, 5)


@scene
def lord_bond(ctx, t, d, sc):
    t1 = sc.L(1)
    with Cam(ctx, 1.02 + 0.03 * t / d):
        paint_layer(ctx, "room", _room_static)
        # efendi
        lord_a = 1 - ease(prog(t, t1 + 0.3, t1 + 1.3))
        if lord_a > 0:
            faded(ctx, lord_a, lambda c: draw_char(c, 1480, 630, DAIMYO, t, s=1.15, pose="fan", expr="neutral",
                                                    gaze=(-0.7, 0.2), prop="fan", seed=3))
        if t1 + 0.3 < t < t1 + 2.0:
            smoke(ctx, t - t1, 1480, 640, 0.8, col=(0.9, 0.9, 0.9), alpha=0.6 * (1 - prog(t, t1 + 1.2, t1 + 2.0)),
                  seed=5, n=8)
        sam = dict(SAMURAI) if t < t1 + 1.5 else dict(RONIN)
        bow_k = 1 - ease(prog(t, t1, t1 + 0.6))
        draw_char(ctx, 560, 1000, sam, t, s=1.25, pose="bow" if bow_k > 0.5 else "rest",
                  expr="closed" if bow_k > 0.5 else ("surprised" if t < t1 + 3.5 else "sad"), tilt=10 * bow_k,
                  gaze=(0.6, 0), seed=4)
    # akan hediyeler: maaş, ev, onur
    gifts = [("Maaşını", "MAAŞ", "rice"), ("evini", "EV", "house"), ("onurunu", "ONUR", "mon")]
    for i, (w, lab, kind) in enumerate(gifts):
        t0 = sc.word(0, w)
        k = ease_out(prog(t, t0, t0 + 0.9))
        if k <= 0:
            continue
        fall = ease_in(prog(t, t1 + 0.6 + i * 0.15, t1 + 1.5 + i * 0.15))
        x0, y0 = 1400, 380
        x1, y1 = 330 + i * 230, 260
        x = lerp(x0, x1, k)
        y = lerp(y0, y1, k) - math.sin(k * math.pi) * 160 + fall * 900
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(fall * 2)
        if kind == "rice":
            rice_bale(ctx, 0, 0, 0.8)
        elif kind == "house":
            icon_house(ctx, 0, 24, 0.9)
        else:
            ctx.arc(0, 0, 52, 0, 2 * math.pi)
            fs(ctx, C("#2A2A30"), OUT, 5)
            mon_circle(ctx, 0, 0, 36, C("#E2B54A"))
        ctx.restore()
        if fall < 0.2:
            label(ctx, x1, y1 + 95, lab, 40, scale=pop(t, t0 + 0.8) * (1 - fall * 5))
    lab = "SAMURAY" if t < t1 + 1.5 else "RONİN"
    label(ctx, 560, 470 if t < t1 + 1.5 else 470, lab, 56, scale=pop(t, 0.3) if t < t1 + 1.5 else pop(t, t1 + 1.5),
          bg=C("#FFF4D6"))
    if t > t1 + 2.2:
        for i in range(3):
            icon_question(ctx, 380 + i * 150, 330 - (i % 2) * 40, 0.55 * pop(t, t1 + 2.2 + i * 0.25))


_DAIMYO_PTS = [(130.4, 33.6), (131.5, 32.2), (130.7, 31.8), (132.5, 34.4), (133.9, 34.7), (134.6, 34.2),
               (133.0, 33.5), (135.5, 35.0), (136.9, 36.6), (138.2, 36.6), (140.1, 38.2), (140.9, 37.8),
               (139.6, 35.9), (137.3, 35.2), (138.5, 35.0), (136.2, 36.1), (135.2, 34.7), (131.9, 34.2),
               (140.5, 40.4), (141.1, 39.7), (134.0, 35.4), (132.6, 35.4)]


@scene
def map_sekigahara(ctx, t, d, sc):
    cx, cy, scl = 1000, 560, 96
    paint_layer(ctx, "map_bg", lambda c: sea_pattern(c, 0, 0, W, H, col=C("#D9C9A0"), line_c=C("#C9B78A")))
    with Cam(ctx, 1.0 + 0.05 * t / d):
        draw_japan(ctx, cx, cy, scl, land=C("#E8D6A8"), outline=C("#5A4632"))
        # şehirler
        for name, lon, lat, dy in (("EDO", 139.77, 35.68, -40), ("KYOTO", 135.77, 35.01, 40),
                                   ("OSAKA", 135.5, 34.69, 60)):
            x, y = map_proj(lon, lat, cx, cy, scl)
            ctx.arc(x, y, 9, 0, 6.3)
            fs(ctx, OUT, None)
            text(ctx, name, x, y + dy, 30, F_UI, OUT, alpha=ease(prog(t, 0.5, 1.0)))
        # daimyo armaları
        x_start = sc.word(0, "cezalandırdı")
        for i, (lon, lat) in enumerate(_DAIMYO_PTS):
            x, y = map_proj(lon, lat, cx, cy, scl)
            k = pop(t, 0.3 + i * 0.05)
            if k > 0.01:
                ctx.save()
                ctx.translate(x, y)
                ctx.scale(k, k)
                ctx.arc(0, 0, 24, 0, 6.3)
                fs(ctx, C("#2A2A30"), OUT, 4)
                mon_circle(ctx, 0, 0, 16, C("#E2B54A"))
                ctx.restore()
            if i % 5 != 2:
                red_x(ctx, x, y, 22, prog(t, x_start + i * 0.18, x_start + i * 0.18 + 0.25))
        # Sekigahara
        sx, sy = map_proj(136.47, 35.36, cx, cy, scl)
        kk = max(0.02, pop(t, 0.6))
        ctx.save()
        ctx.translate(sx, sy)
        ctx.scale(kk * (1 + 0.06 * math.sin(t * 5)), kk * (1 + 0.06 * math.sin(t * 5)))
        ctx.arc(0, 0, 40, 0, 6.3)
        fs(ctx, C("#C8202A"), OUT, 5)
        line(ctx, -22, -22, 22, 22, (1, 1, 1), 7)
        line(ctx, 22, -22, -22, 22, (1, 1, 1), 7)
        ctx.restore()
        label(ctx, sx - 40, sy - 90, "SEKİGAHARA", 40, scale=pop(t, 0.8))
        # ronin kalabalığı
        t1 = sc.L(1)
        rng = R(9)
        n = int(clamp(prog(t, t1 + 0.5, t1 + 6.0)) * 70)
        for i in range(n):
            lon, lat = rng.choice(_DAIMYO_PTS)
            x, y = map_proj(lon + rng.uniform(-0.7, 0.7), lat + rng.uniform(-0.5, 0.5), cx, cy, scl)
            silhouette(ctx, x, y + 14, 0.09, col=(0.12, 0.1, 0.12), kind="kasa")
    label(ctx, 330, 240, "~90 DAİMYO AİLESİ", 46, scale=pop(t, x_start + 0.4), bg=C("#FFF4D6"), tilt=-3)
    if t > sc.L(1):
        ctx.save()
        panel(ctx, 1260, 760, 560, 200, alpha=ease(prog(t, sc.word(1, "yüz binlerce") - 0.3, sc.word(1, "yüz binlerce"))))
        counter_text(ctx, t, sc.word(1, "yüz binlerce") - 0.3, sc.word(1, "yüz binlerce") + 1.5, 0, 100000,
                     1540, 840, 90, suffix="+")
        text(ctx, "RONİN", 1540, 920, 40, F_UI, OUT, alpha=ease(prog(t, sc.word(1, "yüz binlerce"), sc.word(1, "yüz binlerce") + 0.4)))
        ctx.restore()


@scene
def shogun_rise(ctx, t, d, sc):
    t1 = sc.L(1)
    ks = ease(prog(t, t1 - 0.3, t1 + 0.5))
    pts = crack_pts(1040, 980, seed=5)
    # altın gökyüzü + kale
    sky(ctx, C("#F7D774"), C("#F29A4A"))
    rays(ctx, 960, 420, t, a=0.35, n=18)
    cloud(ctx, 100, 300, 600, 60, C("#FFF4D6"), 0.8)
    cloud(ctx, 1300, 220, 500, 50, C("#FFF4D6"), 0.8)
    castle(ctx, 960, 900, s=0.95)
    ground(ctx, 900, C("#C9A060"))
    if ks > 0:
        ctx.save()
        pts2 = [(lerp(-60, x, ks), y) for x, y in pts]
        clip_left(ctx, pts2)
        sky(ctx, C("#5A4A6A"), C("#D98A5A"))
        sun(ctx, 300, 640, 90, C("#E8603A"))
        mountains(ctx, 760, 160, C("#4A3E5A"), seed=8, n=6)
        lt = t - t1
        off = (lt * 120) % 240
        ground(ctx, 860, C("#6A5A4A"))
        for k in range(10):
            x = k * 240 - off
            line(ctx, x, 940, x + 90, 940, C("#8A7A62"), 6)
        draw_char(ctx, 520, 1010, RONIN_KASA, t, s=1.1, walk=lt * 6.5, expr="sad", gaze=(0.6, 0.3), seed=1)
        ctx.restore()
        split_crack(ctx, t, x_top=lerp(-60, 1040, ks), x_bot=lerp(-60, 980, ks), seed=5)
    x_sh = lerp(960, 1480, ks)
    draw_char(ctx, x_sh, 1040, SHOGUN, t, s=1.15, pose="fan" if t > 1.0 else "rest", expr="smirk",
              gaze=(-0.4, 0), prop="fan" if t > 1.0 else None, seed=2)
    big_number(ctx, "1603", 960 if ks < 0.5 else 1480, 150, 140, alpha=ease(prog(t, 0.3, 0.7)))
    ribbon(ctx, lerp(960, 1480, ks), 290, "ŞOGUN IEYASU", 48, alpha=ease(prog(t, sc.word(0, "Şogun"), sc.word(0, "Şogun") + 0.4)))
    if t < t1:
        caption(ctx, "TOKUGAWA DÖNEMİ: 1603 – 1868", t, sc.word(0, "iki yüz") - 0.2, y=980, size=44, dur=t1 - sc.word(0, "iki yüz") + 0.2)
    label(ctx, 520, 470, "SEN", 56, scale=pop(t, t1 + 0.5), tilt=-4)
    label(ctx, 1480, 360 + 120, "EN GÜÇLÜ ADAM", 44, scale=pop(t, sc.word(1, "güçlü")), tilt=3, bg=C("#FFF4D6"))


# =========================================================================== BÖLÜM 2
def _village_soft(c):
    sky(c, C("#BFD6E0"), C("#F3E6CC"))
    mountains(c, 620, 180, C("#A9B9C6"), seed=2, n=8)
    for i in range(5):
        house(c, -60 + i * 420, 820, 360, 220, roof_col=C("#7C8590"), wall=C("#F1E6CF"), wood=C("#9A7A5A"),
              noren=C("#5A7A9A") if i % 2 else C("#9A4A3A"))
    ground(c, 820, C("#CDB68E"))
    # yumuşatma
    c.rectangle(0, 0, W, H)
    set_c(c, (0.98, 0.95, 0.88, 0.45))
    c.fill()


@scene
def appearance(ctx, t, d, sc):
    paint_layer(ctx, "village_soft", _village_soft)
    t2, t3 = sc.L(2), sc.L(3)
    x, y, s = 640, 1080, 1.75
    tk = sc.word(3, "hasır")
    spec = RONIN_KASA if t > tk else RONIN
    with Cam(ctx, 1.0 + 0.04 * t / d):
        drop = 0
        if t > tk:
            drop = (1 - ease_out(prog(t, tk, tk + 0.35))) * -260
        if t > tk and drop < 0:
            draw_char(ctx, x, y, RONIN, t, s=s, pose="hips", expr="determined", gaze=(0.5, 0), seed=1)
            ctx.save()
            ctx.translate(0, drop)
            ctx.push_group()
            draw_char(ctx, x, y, RONIN_KASA, t, s=s, pose="hips", expr="determined", gaze=(0.5, 0), seed=1,
                      shadow=False)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(ease(prog(t, tk, tk + 0.15)))
            ctx.restore()
        else:
            draw_char(ctx, x, y, spec, t, s=s, pose="hips", expr="determined", gaze=(0.5, 0), seed=1)
        if t < t2 or t > t3:
            pass
    # kılıç etiketleri (karakter koordinatından ekrana)
    def P(px, py):
        return x + px * s, y + py * s
    if t < t2:
        hx, hy = P(14, -124)
        callout(ctx, t, sc.word(0, "katana"), hx, hy, 1250, 400, "KATANA")
        wx, wy = P(10, -108)
        callout(ctx, t, sc.word(0, "wakizashi"), wx, wy, 1300, 560, "WAKIZASHI")
        ribbon(ctx, 1380, 760, "DAISHO = İKİ KILIÇ", 46, alpha=ease(prog(t, sc.word(1, "daisho"), sc.word(1, "daisho") + 0.4)))
        tp = sc.word(1, "Köylülerin")
        kp = pop(t, tp)
        if kp > 0.01:
            ctx.save()
            ctx.translate(1560, 480)
            ctx.scale(kp, kp)
            ctx.arc(0, 0, 150, 0, 6.3)
            fs(ctx, C("#FFF4D6"), OUT, 6)
            draw_char(ctx, 0, 120, PEASANT, t, s=0.55, pose="side_hold", expr="sad", prop="katana", prop_ang=-80,
                      shadow=False, seed=7)
            crossout(ctx, 0, 0, 140, prog(t, tp + 0.3, tp + 0.9))
            ctx.restore()
            label(ctx, 1560, 680, "KÖYLÜYE YASAK", 34, scale=kp)
    elif t < t3:
        # samuray vs ronin saç karşılaştırması
        k1 = pop(t, t2 + 0.3)
        k2 = pop(t, sc.word(2, "Ronin"))
        if k1 > 0.01:
            ctx.save()
            ctx.translate(1300, 760)
            ctx.scale(k1, k1)
            panel(ctx, -180, -420, 360, 470)
            draw_char(ctx, 0, 30, SAMURAI, t, s=0.95, pose="rest", expr="neutral", shadow=False, seed=8)
            ctx.restore()
            label(ctx, 1300, 860, "SAMURAY", 40, scale=k1)
            callout(ctx, t, sc.word(2, "tıraş"), 1300, 760 - 300 * k1 - 30, 1120, 300, "TIRAŞLI", size=30)
        if k2 > 0.01:
            ctx.save()
            ctx.translate(1700, 760)
            ctx.scale(k2, k2)
            panel(ctx, -180, -420, 360, 470, fill=C("#F3E1C8"))
            draw_char(ctx, 0, 30, RONIN, t, s=0.95, pose="rest", expr="neutral", shadow=False, seed=1)
            ctx.restore()
            label(ctx, 1700, 860, "RONİN", 40, scale=k2)
            callout(ctx, t, sc.word(2, "bırakırdı"), 1700, 760 - 300 * k2 - 30, 1800, 300, "UZAMIŞ", size=30)
    else:
        callout(ctx, t, sc.word(3, "Dağınık"), *P(-70, -300), 1250, 260, "DAĞINIK SAÇ")
        callout(ctx, t, sc.word(3, "eskimiş"), *P(-36, -150), 1290, 470, "ESKİ KİMONO")
        callout(ctx, t, tk + 0.3, *P(60, -340), 1310, 660, "HASIR ŞAPKA")
        tw = sc.word(3, "İnsanlar")
        for i in range(2):
            kk = pop(t, tw + i * 0.3)
            if kk > 0.01:
                ctx.save()
                ctx.translate(1580 + i * 190, 1060)
                ctx.scale(kk, kk)
                draw_char(ctx, 0, 0, [PEASANT, dict(PEASANT, robe=C("#6A7A5A"), hat=None)][i], t, s=0.55,
                          pose="think", expr="worried", gaze=(-0.8, 0), seed=10 + i)
                ctx.restore()
        bubble(ctx, 1660, 680, 380, 90, "Efendisi yok...", 36, a=ease(prog(t, sc.word(3, "efendisi"), sc.word(3, "efendisi") + 0.3)), tail=(0, 1))


@scene
def clothes_split(ctx, t, d, sc):
    pts = crack_pts(820, 760, seed=9)
    ctx.save()
    clip_left(ctx, pts)
    paint_layer(ctx, "village_soft", _village_soft)
    ctx.rectangle(0, 0, W, H)
    set_c(ctx, (0.25, 0.28, 0.35, 0.45))
    ctx.fill()
    draw_char(ctx, 380, 1040, RONIN_KASA, t, s=1.25, pose="sad", expr="sad", gaze=(0.6, 0.2), seed=1)
    ctx.restore()
    ctx.save()
    clip_right(ctx, pts)
    paint_layer(ctx, "room", _room_static)
    rays(ctx, 1380, 400, t, a=0.18)
    for i in range(4):
        sx = 940 + i * 280 if i < 2 else 1560 + (i - 2) * 240
        draw_char(ctx, sx, 1000 + (i % 2) * 30, dict(CH.TASTER, robe=[C("#566B4F"), C("#5A4F6B")][i % 2]), t, s=0.6,
                  pose="bow", expr="closed", tilt=12, seed=20 + i)
    draw_char(ctx, 1380, 760, SHOGUN, t, s=1.15, pose="fan", expr="smirk", gaze=(-0.3, 0), prop="fan", seed=2)
    ctx.restore()
    split_crack(ctx, t, 820, 760, seed=9)
    label(ctx, 1380, 160, "İPEK GİYSİLER", 44, scale=pop(t, sc.word(0, "ipek")), bg=C("#FFF4D6"))
    label(ctx, 1160, 720, "YÜZLERCE HİZMETKÂR", 38, scale=pop(t, sc.word(0, "hizmetkâr")))
    label(ctx, 1640, 300, "DEV BİR KALE", 40, scale=pop(t, sc.word(0, "kalelerinden")), bg=C("#FFF4D6"))
    label(ctx, 380, 420, "RONİN", 52, scale=pop(t, 0.3))


@scene
def koku_chart(ctx, t, d, sc):
    parchment(ctx, seed=11)
    t1, t2 = sc.L(1), sc.L(2)
    if t < t2:
        ta = sc.word(0, "altınla")
        kk = pop(t, ta)
        if kk > 0.01:
            ctx.save()
            ctx.translate(560, 470)
            ctx.scale(kk, kk)
            koban(ctx, 0, 0, 3.0)
            crossout(ctx, 0, 0, 170, prog(t, ta + 0.4, ta + 1.0))
            ctx.restore()
            label(ctx, 560, 720, "ALTIN", 50, scale=kk)
        tp = sc.word(0, "pirinçle")
        kr = pop(t, tp)
        if kr > 0.01:
            ctx.save()
            ctx.translate(1360, 470)
            ctx.scale(kr, kr)
            rice_bale(ctx, 0, 0, 2.4)
            ctx.restore()
            label(ctx, 1360, 720, "PİRİNÇ", 50, scale=kr, bg=C("#FFF4D6"))
        ribbon(ctx, W / 2, 130, "MAAŞ = KOKU", 56, alpha=ease(prog(t, sc.word(0, "koku"), sc.word(0, "koku") + 0.4)))
        if t > t1:
            a = ease(prog(t, t1, t1 + 0.4))
            ctx.save()
            ctx.push_group()
            panel(ctx, 260, 800, 1400, 200)
            rice_bale(ctx, 400, 900, 0.8)
            text(ctx, "1 KOKU ≈ 150 KG PİRİNÇ ≈ 1 KİŞİ × 1 YIL", 1010, 900, 52, F_UI, OUT)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(a)
            ctx.restore()
        return
    # çubuk grafik
    ribbon(ctx, W / 2, 100, "YILLIK GELİR (KOKU)", 50)
    bars = [("SAMURAY", sc.word(2, "samuray"), 0.06, "BİRKAÇ DÜZİNE", SAMURAI),
            ("DAİMYO", sc.word(2, "daimyo"), 0.42, "YÜZ BİNLERCE", DAIMYO),
            ("TOKUGAWA", sc.word(2, "Tokugawa"), 1.0, "MİLYONLARCA", SHOGUN)]
    base = 930
    line(ctx, 200, base, 1720, base, OUT, 8)
    for i, (name, tt, hfrac, lab, head) in enumerate(bars):
        if t < tt:
            continue
        k = ease_out(prog(t, tt, tt + 1.2))
        x = 560 + i * 480
        hgt = 690 * hfrac * k
        bw = 220
        draw_char(ctx, x - 205, base, head, t, s=0.5, expr="happy", seed=i, shadow=False)
        rrect(ctx, x - bw / 2, base - hgt, bw, hgt + 4, 14)
        fs(ctx, lin(x - bw / 2, 0, x + bw / 2, 0, [(0, C("#F2DE9A")), (1, C("#C9A55A"))]), OUT, 6)
        ctx.save()
        rrect(ctx, x - bw / 2, base - hgt, bw, hgt + 4, 14)
        ctx.clip()
        yy = base - 50
        while yy > base - hgt - 60:
            rice_bale(ctx, x, yy, 0.75)
            yy -= 72
        ctx.restore()
        rrect(ctx, x - bw / 2, base - hgt, bw, hgt + 4, 14)
        fs(ctx, None, OUT, 6)
        label(ctx, x, base - hgt - 50, lab, 36, scale=pop(t, tt + 0.6), bg=C("#FFF4D6"))
        text(ctx, name, x, base + 55, 44, F_UI, OUT, alpha=ease(prog(t, tt, tt + 0.3)))


@scene
def zero_koku(ctx, t, d, sc):
    sky(ctx, C("#8A8EA0"), C("#E6C8A0"))
    sun(ctx, 1500, 520, 120, C("#E8803A"), glow_c=C("#FFC87A"), glow_r=400)
    mountains(ctx, 720, 140, C("#7A7088"), seed=5, n=7)
    ground(ctx, 800, C("#9A8462"))
    # uçuşan kuru yaprak
    lx = (t * 260) % (W + 400) - 200
    ctx.save()
    ctx.translate(lx, 860 - abs(math.sin(t * 3)) * 90)
    ctx.rotate(t * 5)
    ellipse(ctx, 0, 0, 22, 10)
    fs(ctx, C("#B8743A"), OUT, 3)
    ctx.restore()
    with Cam(ctx, 1.0 + 0.05 * t / d):
        draw_char(ctx, 760, 1030, RONIN, t, s=1.45, pose="shrug", expr="sad", gaze=(0, 0.4), seed=1)
        # boş cepler
        for sgn in (-1, 1):
            ctx.save()
            ctx.translate(760 + sgn * 95, 1030 - 150 * 1.45)
            rrect(ctx, -22, 0, 44, 50, 10)
            fs(ctx, C("#EDE3CF"), OUT, 5)
            ctx.restore()
    t0 = sc.word(0, "Sıfır")
    k = pop(t, t0)
    if k > 0.01:
        ctx.save()
        ctx.translate(1340, 300)
        ctx.scale(k, k)
        big_number(ctx, "0", -150, 0, 300)
        text(ctx, "KOKU", 150, 40, 120, F_NUM, C("#E64A3C"), outline=OUT, ow=6)
        ctx.restore()
    callout(ctx, t, sc.word(1, "giysiler"), 760 - 40 * 1.45, 1030 - 150 * 1.45, 360, 420, "GİYSİLER")
    callout(ctx, t, sc.word(1, "kılıçlar"), 760 + 20 * 1.45, 1030 - 124 * 1.45, 1300, 720, "KILIÇLAR")


# =========================================================================== BÖLÜM 3
def _poor_room(c):
    c.set_source_rgb(*C("#2A2018"))
    c.paint()
    shoji_wall(c, 0, 80, W, 640, lit=False, wood=C("#3A2A1E"))
    c.rectangle(0, 0, W, H)
    set_c(c, (0.12, 0.08, 0.05, 0.62))
    c.fill()
    tatami(c, 720, H, col=C("#A8945A"))
    c.rectangle(0, 720, W, H - 720)
    set_c(c, (0.1, 0.06, 0.03, 0.35))
    c.fill()
    # yırtık shoji
    poly(c, [(300, 240), (360, 230), (340, 300), (290, 290)])
    fs(c, C("#2A2018"), None)


def _rich_room(c):
    c.set_source_rgb(*C("#3A2A1E"))
    c.paint()
    for i in range(5):
        fusuma_gold(c, i * 400, 100, 400, 600, seed=i + 4)
    tatami(c, 700, H)


def _low_table(ctx, x, y, w, col=C("#5A2E1E")):
    rrect(ctx, x - w / 2, y - 20, w, 40, 8)
    fs(ctx, lin(0, y - 20, 0, y + 20, [(0, shade(col, 0.15)), (1, shade(col, -0.2))]), OUT, 5)
    for sx in (-w / 2 + 30, w / 2 - 60):
        ctx.rectangle(x + sx, y + 20, 30, 70)
        fs(ctx, shade(col, -0.25), OUT, 4)


@scene
def food_split(ctx, t, d, sc):
    t2 = sc.L(2)
    ks = ease(prog(t, t2 - 0.3, t2 + 0.5))
    xr = lerp(0, -480, ks)
    ctx.save()
    if ks > 0:
        clip_left(ctx, [(lerp(W + 100, x, ks), y) for x, y in crack_pts(1000, 940, seed=12)])
    ctx.translate(xr, 0)
    paint_layer(ctx, "poor_room", _poor_room)
    candle(ctx, 1460, 860, t, 1.3)
    draw_char(ctx, 960, 980, RONIN, t, s=1.3, pose="bowl", expr="neutral", gaze=(0, 0.6), prop="bowl", seed=1)
    _low_table(ctx, 960, 960, 760)
    millet = t > sc.word(1, "darı")
    bowl_food(ctx, 760, 925, 1.2, "millet" if millet else "rice", steam_t=t)
    bowl_food(ctx, 960, 925, 1.1, "miso", steam_t=t + 1)
    bowl_food(ctx, 1150, 935, 1.1, "pickle")
    if t < t2:
        label(ctx, 760, 800, "DARI / ARPA" if millet else "PİRİNÇ", 34, scale=pop(t, sc.word(0, "pirinç")))
        label(ctx, 960, 760, "MİSO ÇORBASI", 34, scale=pop(t, sc.word(0, "miso")))
        label(ctx, 1160, 820, "TURŞU", 34, scale=pop(t, sc.word(0, "turşu")))
        tf = sc.word(1, "Balık")
        kf = pop(t, tf)
        if kf > 0.01:
            ctx.save()
            ctx.translate(1550, 380)
            ctx.scale(kf, kf)
            ctx.arc(0, 0, 130, 0, 6.3)
            fs(ctx, C("#FFF4D6"), OUT, 6)
            bowl_food(ctx, 0, 10, 1.6, "fish")
            ctx.restore()
            label(ctx, 1550, 550, "SADECE ÖZEL GÜNLER", 32, scale=kf)
    ctx.restore()
    if ks > 0:
        ctx.save()
        clip_right(ctx, [(lerp(W + 100, x, ks), y) for x, y in crack_pts(1000, 940, seed=12)])
        ctx.translate(lerp(W, 0, ks) + 480, 0)
        paint_layer(ctx, "rich_room", _rich_room)
        cold = t > sc.L(3)
        draw_char(ctx, 940, 900, SHOGUN, t, s=1.1, pose="rest", expr="sad" if cold else "smirk", gaze=(0, 0.6), seed=2)
        _low_table(ctx, 940, 880, 600, col=C("#2A1A14"))
        for i, kind in enumerate(("red", "rice", "fish", "miso", "pickle", "red")):
            bowl_food(ctx, 740 + (i % 3) * 200, 850 - (i // 3) * 0, 0.8, kind, steam_t=None if cold else t + i)
        tt = sc.word(2, "tadılırdı")
        if t > sc.word(2, "zehirlenme") - 0.5:
            draw_char(ctx, 1260, 1000, TASTER, t, s=0.85, pose="bowl", expr="worried", gaze=(-0.6, 0.4),
                      prop="bowl", seed=5)
            label(ctx, 1260, 560, "TADIMCI", 36, scale=pop(t, sc.word(2, "zehirlenme")))
        if cold:
            tc = sc.word(3, "soğumuş")
            kc = pop(t, tc)
            if kc > 0.01:
                ctx.save()
                ctx.translate(780, 400)
                ctx.scale(kc, kc)
                ctx.arc(0, 0, 90, 0, 6.3)
                fs(ctx, C("#CFE8F6"), OUT, 6)
                for a in range(6):
                    ang = a * math.pi / 3
                    line(ctx, 0, 0, math.cos(ang) * 60, math.sin(ang) * 60, C("#3A8AC8"), 8)
                ctx.restore()
                label(ctx, 780, 530, "SOĞUK YEMEK", 34, scale=kc)
        ctx.restore()
        split_crack(ctx, t, lerp(W + 100, 1000, ks), lerp(W + 100, 940, ks), seed=12)
        label(ctx, 260, 160, "RONİN", 48, scale=pop(t, t2 + 0.4))
        label(ctx, 1660, 160, "ŞOGUN", 48, scale=pop(t, t2 + 0.6))


def _edo_static(c):
    sky(c, C("#0E1630"), C("#3A3560"))
    rng = R(4)
    for _ in range(140):
        c.arc(rng.uniform(0, W), rng.uniform(0, 500), rng.uniform(0.8, 2.2), 0, 6.3)
        set_c(c, (1, 1, 1, rng.uniform(0.3, 0.9)))
        c.fill()
    glow(c, 1560, 200, 220, C("#FFF2C8"), 0.35)
    c.arc(1560, 200, 70, 0, 6.3)
    set_c(c, C("#FFF2D0"))
    c.fill()
    # uzak çatılar
    for i in range(14):
        x = i * 150 - 40
        h = rng.uniform(90, 160)
        c.rectangle(x, 640 - h, 140, h + 20)
        set_c(c, C("#1A1A30"))
        c.fill()
        roof_pts = [(x - 20, 640 - h), (x + 70, 640 - h - 50), (x + 160, 640 - h)]
        poly(c, roof_pts)
        c.fill()
    # nagaya sırası
    for i in range(6):
        house(c, -40 + i * 340, 860, 340, 230, roof_col=C("#2A2E40"), wall=C("#8A7E70"), wood=C("#3A2E26"),
              lit=(i % 2 == 0))
    ground(c, 860, C("#4A4236"))


@scene
def edo_night(ctx, t, d, sc):
    t1, t2 = sc.L(1), sc.L(2)
    if t < t1 or t > t2:
        z = 1.0 + 0.04 * (t / d)
        with Cam(ctx, z):
            paint_layer(ctx, "edo", _edo_static)
            for i, x in enumerate((180, 860, 1540)):
                glow(ctx, x, 700, 120, C("#FFB347"), 0.35)
                ellipse(ctx, x, 700, 26, 34)
                fs(ctx, C("#E8452E"), OUT, 4)
                kanji(ctx, "灯", x, 700, 28, (1, 0.9, 0.7))
            if t < t1:
                xr = lerp(-100, 900, prog(t, 0, t1))
                draw_char(ctx, xr, 1010, RONIN_KASA, t, s=1.0, walk=t * 6.5, expr="neutral", gaze=(0.6, 0), seed=1,
                          prop="lantern", pose="carry")
            else:
                # yangın
                fx = 1500
                smoke(ctx, t, fx, 520, 1.6, col=(0.2, 0.18, 0.2), alpha=0.6, seed=3)
                fire(ctx, fx - 120, 650, 1.6, t, seed=1)
                fire(ctx, fx + 90, 650, 1.3, t, seed=2)
                embers(ctx, t, n=40)
                # yangın gözetleme kulesi
                line(ctx, 300, 860, 330, 300, OUT, 12)
                line(ctx, 420, 860, 390, 300, OUT, 12)
                for k in range(5):
                    line(ctx, 310, 820 - k * 110, 410, 820 - k * 110, OUT, 8)
                ctx.rectangle(300, 250, 120, 60)
                fs(ctx, C("#3A2A20"), OUT, 5)
                sw = math.sin(t * 14) * 18
                ellipse(ctx, 360 + sw, 230, 22, 26)
                fs(ctx, C("#C9A24A"), OUT, 4)
                draw_char(ctx, 900, 1010, RONIN, t, s=1.0, pose="point", expr="surprised", gaze=(1, -0.3), seed=1)
        if t < t1:
            name_card(ctx, t, 1.0, "EDO", "bugünkü TOKYO", y=180)
        if t > t2:
            label(ctx, 520, 360, "ORTAK TUVALET", 36, scale=pop(t, sc.word(2, "Tuvalet")))
            label(ctx, 560, 470, "ORTAK KUYU", 36, scale=pop(t, sc.word(2, "kuyusu")))
            ribbon(ctx, 1240, 140, "EDO'NUN ÇİÇEKLERİ = YANGINLAR", 48, alpha=ease(prog(t, sc.word(2, "çiçekleri") - 0.4, sc.word(2, "çiçekleri"))))
    else:
        # nagaya iç kesiti
        lt = t - t1
        ctx.set_source_rgb(*C("#20182A"))
        ctx.paint()
        for i in range(2):
            x0 = 140 + i * 840
            ctx.rectangle(x0, 220, 800, 700)
            fs(ctx, C("#6A5A48") if i == 0 else C("#5A4E44"), OUT, 6)
            ctx.rectangle(x0, 760, 800, 160)
            fs(ctx, C("#A8945A"), OUT, 5)
        # ince duvar (titreşen)
        wob = math.sin(lt * 30) * 4 if t > sc.word(1, "horlamasını") else 0
        ctx.rectangle(930 + wob, 220, 50, 700)
        fs(ctx, C("#C9B79A"), OUT, 5)
        label(ctx, 955 + wob, 180, "İNCE DUVAR", 34, scale=pop(t, sc.word(1, "Duvarlar")))
        andon(ctx, 260, 760, 0.9, t)
        # yatan karakterler
        for i, (sp, ex) in enumerate(((dict(RONIN, swords=0), "worried"), (NEIGHBOR, "sleep"))):
            x0 = 540 + i * 840
            ellipse(ctx, x0, 810, 330, 46)
            fs(ctx, C("#E9E1D0"), OUT, 5)
            sgn = -1 if i == 0 else 1
            ctx.save()
            ctx.translate(x0 - sgn * 170, 800)
            ctx.rotate(math.radians(90 * sgn))
            draw_char(ctx, 0, 0, sp, t, s=0.95, pose="rest", expr=ex if (i == 1 or lt > 3.0) else "closed",
                      shadow=False, gaze=(0, -0.6), seed=3 + i, breathe=False)
            ctx.restore()
            bx0 = x0 - 25 if i == 0 else x0 - 235
            breath = math.sin(lt * (2.4 if i else 1.6)) * 5
            rrect(ctx, bx0, 728 - breath, 270, 124 + breath, 22)
            fs(ctx, C("#5A7A9A") if i == 0 else C("#9A5A5A"), OUT, 5)
        # Zzz
        if t > sc.word(1, "horlamasını") - 0.3:
            for k in range(3):
                ph = (lt * 0.8 + k / 3) % 1
                text(ctx, "Z", 1300 + ph * 200, 600 - ph * 300, 50 + ph * 40, F_NUM, (1, 1, 1), outline=OUT, ow=3,
                     alpha=1 - ph)
        label(ctx, 960, 110, "NAGAYA", 56, scale=pop(t, sc.word(1, "nagaya")), bg=C("#FFF4D6"))
