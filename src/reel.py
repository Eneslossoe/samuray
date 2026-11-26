# -*- coding: utf-8 -*-
"""1 dakikalık dikey Reels / Shorts sürümü (1080x1920).

    python src/reel.py            # seslendirme + müzik + render + birleştirme
    python src/reel.py --stills   # kontrol kareleri (build/reel_stills)
"""
import os
import sys

os.environ["VIDEO_FORMAT"] = "vertical"  # core içe aktarılmadan önce
sys.path.insert(0, os.path.dirname(__file__))

import math  # noqa: E402
import subprocess  # noqa: E402

from core import *  # noqa: E402,F401,F403
from core import C, W, H, OUT, F_UI, F_NUM  # noqa: E402
from chars import (draw_char, RONIN, RONIN_KASA, SHOGUN, MERCHANT, BANDIT, MUSASHI, RONIN47, TASTER,  # noqa: E402
                   PEASANT)
from bgs import *  # noqa: E402,F401,F403
from scene_util import (scene, bubble, stamp, crossout, name_card, rays, ground, icon_question,  # noqa: E402
                        icon_house, thought, faded)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
OUTDIR = os.path.join(ROOT, "output")
CAP_Y = 1430  # altyazı dikey merkezi (Reels arayüzünün üstünde)

# =========================================================================== senaryo
REEL = [
    dict(id="r_hook", vis="r_hook", music="epic", amb="wind", lines=[
        "Yıl 1600.",
        "Sekigahara'da efendin öldü,",
        "ve sen artık bir ronin'sin.",
    ], sfx=[(-1, 0.0, "taiko_big"), (2, 1.0, "shing")]),
    dict(id="r_meaning", vis="r_meaning", music="epic", amb="sea", lines=[
        "Ronin, dalga adam demek.",
        "Efendisi olmayan, nereye gideceği belli olmayan bir samuray.",
    ]),
    dict(id="r_money", vis="r_money", music="playful", amb="none", lines=[
        "Samuraylar maaşını pirinçle alırdı.",
        "Ama senin artık ne maaşın var, ne evin.",
        "Sıfır koku!",
    ], sfx=[(0, 0.4, "pop"), (2, 0.1, "fail")]),
    dict(id="r_swords", vis="r_swords", music="playful", amb="birds", lines=[
        "Bütün servetin, belindeki iki kılıç.",
        "Ve onları satmak, en büyük utanç olurdu.",
    ], sfx=[(0, 0.6, "shing"), (1, 1.2, "stamp")]),
    dict(id="r_food", vis="r_food", music="playful", amb="none", lines=[
        "Sofranda darı, miso çorbası ve turşu var.",
        "Şogun ise aynı anda, onlarca tabaktan yemek yiyor.",
    ], sfx=[(1, 0.0, "whoosh")]),
    dict(id="r_jobs", vis="r_jobs", music="playful", amb="market", lines=[
        "Para için zengin tüccarlara koruma olursun,",
        "kâğıt şemsiye yaparsın,",
        "ya da yolları kesen bir haydut.",
    ], sfx=[(0, 0.0, "pop"), (1, 0.0, "pop"), (2, 0.0, "pop"), (2, 0.9, "shing")]),
    dict(id="r_musashi", vis="r_musashi", music="epic", amb="wind", lines=[
        "Ama bazı roninler efsane oldu.",
        "Miyamoto Musashi, altmıştan fazla düello yaptı,",
        "ve hiçbirini kaybetmedi.",
    ], sfx=[(1, 0.2, "drum"), (2, 0.1, "clash")]),
    dict(id="r_47", vis="r_47", music="epic", amb="snow", lines=[
        "Kırk yedi ronin ise, efendilerinin intikamı için",
        "tam iki yıl bekledi,",
        "ve Japonya'nın en ünlü efsanesi oldu.",
    ], sfx=[(0, 0.0, "drum"), (2, 0.3, "gong")]),
    dict(id="r_outro", vis="r_outro", music="ending", amb="wind", tail=2.6, lines=[
        "Sen olsaydın ne yapardın?",
        "Yorumlara yaz.",
        "Tam video kanalımızda!",
    ], sfx=[(2, 0.2, "bell")]),
]


def gap_fn(line):
    return 0.32 if line.rstrip()[-1] in ".?!" else 0.1


# =========================================================================== yardımcılar
def tr_upper(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


def big_title(ctx, t, t0, s, y, size=220):
    k = prog(t, t0, t0 + 0.25)
    if k <= 0:
        return
    sc = 1.35 - 0.35 * ease_out(k)
    ctx.save()
    ctx.translate(W / 2, y)
    ctx.scale(sc, sc)
    big_number(ctx, s, 0, 0, size, alpha=clamp(k * 2))
    ctx.restore()


def card(ctx, x, y, w, h, fill, k=1.0):
    if k <= 0.01:
        return False
    ctx.save()
    ctx.translate(x + w / 2, y + h / 2)
    ctx.scale(k, k)
    ctx.translate(-(x + w / 2), -(y + h / 2))
    panel(ctx, x, y, w, h, fill=fill)
    ctx.restore()
    return True


# =========================================================================== sahneler
def _v_battle(c):
    sky(c, C("#6E7E92"), C("#EAC9A6"), h=1300, mid=C("#B2AEB0"))
    glow(c, 780, 720, 380, C("#FFE2B0"), 0.55)
    c.arc(780, 720, 80, 0, 2 * math.pi)
    set_c(c, (1, 0.93, 0.8, 0.85))
    c.fill()
    mountains(c, 1060, 260, C("#8A95A8"), seed=4, n=6)
    mountains(c, 1170, 160, C("#6E7A86"), seed=7, n=5)
    ground(c, 1230, C("#7A7456"))
    rng = R(12)
    cols = [C("#F1E8D8"), C("#2A2A30"), C("#A3191F"), C("#E2B54A"), C("#3E5A7A")]
    for i in range(12):
        x = rng.uniform(30, W - 30)
        y = rng.uniform(1250, 1880)
        if 330 < x < 750 and y < 1500:
            continue
        s = 0.5 + (y - 1230) / 650 * 0.7
        nobori(c, x, y, h=300 * s, col=rng.choice(cols), mon=rng.choice(cols), tilt=rng.uniform(-35, 35), torn=True)


@scene
def r_hook(ctx, t, d, sc):
    with Cam(ctx, 1.0 + 0.07 * t / d):
        paint_layer(ctx, "v_battle", _v_battle)
        smoke(ctx, t, 150, 1230, 1.0, col=(0.35, 0.33, 0.33), alpha=0.35, seed=1)
        smoke(ctx, t + 3, 920, 1220, 1.0, col=(0.35, 0.33, 0.33), alpha=0.35, seed=2)
        birds(ctx, t, n=4, y=820, speed=50, col=(0.15, 0.13, 0.13), s=0.9)
        fog(ctx, t, 1230, alpha=0.4, n=5, seed=3, speed=22)
        det = t > sc.L(2)
        draw_char(ctx, 540, 1250, RONIN, t, s=1.55, pose="sword_ready" if det else "sad",
                  prop="katana" if det else None, prop_ang=-62, expr="determined" if det else "sad",
                  gaze=(0, 0.3), seed=1)
        fog(ctx, t + 40, 1420, alpha=0.35, n=5, seed=8, speed=30, h=140)
    big_title(ctx, t, 0.0, "1600", 300, 240)
    ribbon(ctx, W / 2 + (1 - ease_back(prog(t, 0.25, 0.65))) * -1300, 500, "RONİN OLSAYDIN?", 64, tilt=-2)
    label(ctx, 540, 650, "RONİN", 64, scale=pop(t, sc.word(2, "ronin")), tilt=-3)
    if t > sc.word(2, "ronin"):
        text(ctx, "浪人", 860, 820, 90, F_JP, C("#FFF4D6"), outline=OUT, ow=4,
             alpha=ease(prog(t, sc.word(2, "ronin"), sc.word(2, "ronin") + 0.4)))


def _v_sea(c):
    sky(c, C("#E9D8B4"), C("#F6EBD2"), y=900, h=500)
    sun(c, 820, 1010, 80, C("#D9483A"))
    fuji(c, 360, 1150, 560, 230, col=C("#6E8AA8"))


@scene
def r_meaning(ctx, t, d, sc):
    paint_layer(ctx, "v_sea", _v_sea)
    waves(ctx, 1130, t, col=C("#2E5E8A"), amp=24, n=4, speed=40, seed=1)
    poly(ctx, [(540, 1420), (600, 1210), (760, 1170), (920, 1190), (1010, 1290), (1080, 1420)])
    fs(ctx, lin(0, 1170, 0, 1420, [(0, C("#6A635A")), (1, C("#3A3530"))]), OUT, 6)
    draw_char(ctx, 790, 1200, RONIN_KASA, t, s=0.9, pose="rest", expr="neutral", gaze=(-0.8, 0), seed=4, face=-1)
    waves(ctx, 1360, t + 3, col=C("#25507A"), amp=34, n=4, speed=60, seed=2)
    waves(ctx, 1560, t + 6, col=C("#1E446A"), amp=40, n=3, speed=80, seed=3)
    # üstte kâğıt + kanji
    ctx.save()
    ctx.rectangle(0, 0, W, 900)
    ctx.clip()
    paint_layer(ctx, "v_parch", lambda c: parchment(c, 0, 0, W, 900, seed=4), w=W, h=900)
    for i, (ch, lab) in enumerate((("浪", "DALGA"), ("人", "ADAM"))):
        tk = 0.1 + i * 0.35
        a = ease(prog(t, tk, tk + 0.4))
        kk = 1.2 - 0.2 * ease_out(prog(t, tk, tk + 0.4))
        ctx.save()
        ctx.translate(380, 270 + i * 380)
        ctx.scale(kk, kk)
        kanji(ctx, ch, 0, 0, 320, color=OUT, alpha=a)
        ctx.restore()
        label(ctx, 800, 270 + i * 380, lab, 70, scale=pop(t, sc.word(0, "dalga") + i * 0.35), bg=C("#FFF4D6"))
    ctx.restore()
    line(ctx, 0, 900, W, 900, OUT, 8)


def _v_road(c):
    sky(c, C("#7A6E8E"), C("#E6B88A"), h=1300)
    sun(c, 820, 900, 110, C("#E8803A"), glow_c=C("#FFC87A"), glow_r=380)
    mountains(c, 1120, 160, C("#7A7088"), seed=5, n=5)
    ground(c, 1230, C("#9A8462"))


@scene
def r_money(ctx, t, d, sc):
    t1 = sc.L(1)
    k2 = ease(prog(t, t1 - 0.2, t1 + 0.3))
    if k2 < 1:
        ctx.save()
        paint_layer(ctx, "v_parch_full", lambda c: parchment(c, 0, 0, W, H, seed=9))
        ribbon(ctx, W / 2, 300, "MAAŞ = PİRİNÇ", 60, alpha=ease(prog(t, 0.2, 0.5)))
        kr = pop(t, sc.word(0, "pirinçle") - 0.2)
        if kr > 0.01:
            ctx.save()
            ctx.translate(540, 760)
            ctx.scale(kr, kr)
            rice_bale(ctx, 0, 0, 3.0)
            ctx.restore()
            label(ctx, 540, 1060, "KOKU", 70, scale=kr, bg=C("#FFF4D6"))
        ctx.restore()
        fade(ctx, k2, (0, 0, 0))
    if k2 > 0:
        def _scene(c):
            paint_layer(c, "v_road", _v_road)
            lx = (t * 300) % (W + 400) - 200
            c.save()
            c.translate(lx, 1290 - abs(math.sin(t * 3)) * 90)
            c.rotate(t * 5)
            ellipse(c, 0, 0, 22, 10)
            fs(c, C("#B8743A"), OUT, 3)
            c.restore()
            draw_char(c, 540, 1260, RONIN, t, s=1.6, pose="shrug", expr="sad", gaze=(0, 0.4), seed=1)
            for sgn in (-1, 1):
                rrect(c, 540 + sgn * 100 - 24, 1260 - 150 * 1.6, 48, 54, 10)
                fs(c, C("#EDE3CF"), OUT, 5)
            icon_house(c, 260, 520, 1.0 * pop(t, sc.word(1, "evin")))
            crossout(c, 260, 480, 90, prog(t, sc.word(1, "evin") + 0.2, sc.word(1, "evin") + 0.7))
            ts = sc.L(2)
            k = pop(t, ts)
            if k > 0.01:
                c.save()
                c.translate(620, 420)
                c.scale(k, k)
                big_number(c, "0", -150, 0, 300)
                text(c, "KOKU", 140, 40, 120, F_NUM, C("#E64A3C"), outline=OUT, ow=6)
                c.restore()
        faded(ctx, k2, _scene)


def _v_village(c):
    sky(c, C("#BFD6E0"), C("#F3E6CC"), h=1200)
    mountains(c, 980, 200, C("#A9B9C6"), seed=2, n=5)
    for i in range(3):
        house(c, -60 + i * 400, 1180, 380, 240, roof_col=C("#7C8590"), wall=C("#F1E6CF"), wood=C("#9A7A5A"),
              noren=C("#5A7A9A") if i % 2 else C("#9A4A3A"))
    ground(c, 1180, C("#CDB68E"))
    c.rectangle(0, 0, W, H)
    set_c(c, (0.98, 0.95, 0.88, 0.4))
    c.fill()


@scene
def r_swords(ctx, t, d, sc):
    paint_layer(ctx, "v_village", _v_village)
    x, y, s = 520, 1480, 2.35
    with Cam(ctx, 1.0 + 0.04 * t / d):
        draw_char(ctx, x, y, RONIN, t, s=s, pose="hips", expr="determined", gaze=(0.5, 0), seed=1)

    def P(px, py):
        return x + px * s, y + py * s
    callout(ctx, t, sc.word(0, "iki kılıç") - 0.3, *P(14, -124), 850, 1010, "KATANA", size=44)
    callout(ctx, t, sc.word(0, "iki kılıç"), *P(30, -96), 840, 1170, "WAKIZASHI", size=44)
    ribbon(ctx, W / 2, 300, "TEK SERVETİN", 60, alpha=ease(prog(t, 0.1, 0.4)))
    stamp(ctx, t, sc.word(1, "utanç") - 0.1, "UTANÇ!", 540, 500, 110)


def _v_poor(c):
    c.set_source_rgb(*C("#2A2018"))
    c.paint()
    shoji_wall(c, 0, 120, W, 640, lit=False, wood=C("#3A2A1E"))
    c.rectangle(0, 0, W, 960)
    set_c(c, (0.12, 0.08, 0.05, 0.55))
    c.fill()
    tatami(c, 760, 960, col=C("#A8945A"))


def _v_rich(c):
    c.set_source_rgb(*C("#3A2A1E"))
    c.paint()
    for i in range(3):
        fusuma_gold(c, i * 360, 960, 360, 500, seed=i + 4)
    tatami(c, 1460, H)


@scene
def r_food(ctx, t, d, sc):
    t1 = sc.L(1)
    # üst yarı: ronin
    ctx.save()
    ctx.rectangle(0, 0, W, 960)
    ctx.clip()
    paint_layer(ctx, "v_poor", _v_poor)
    candle(ctx, 160, 930, t, 1.1)
    draw_char(ctx, 540, 900, RONIN, t, s=1.1, pose="bowl", prop="bowl", expr="neutral", gaze=(0, 0.6), seed=1)
    rrect(ctx, 200, 870, 680, 36, 8)
    fs(ctx, C("#5A2E1E"), OUT, 5)
    bowl_food(ctx, 380, 846, 1.1, "millet", steam_t=t)
    bowl_food(ctx, 560, 846, 1.0, "miso", steam_t=t + 1)
    bowl_food(ctx, 730, 852, 1.0, "pickle")
    label(ctx, 200, 240, "RONİN", 56, scale=pop(t, 0.1), tilt=-3)
    label(ctx, 330, 560, "DARI", 40, scale=pop(t, sc.word(0, "darı")))
    label(ctx, 820, 470, "MİSO", 40, scale=pop(t, sc.word(0, "miso")))
    label(ctx, 860, 620, "TURŞU", 40, scale=pop(t, sc.word(0, "turşu")))
    ctx.restore()
    # alt yarı: şogun (kayarak gelir)
    k = ease_out(prog(t, t1 - 0.3, t1 + 0.25))
    ctx.save()
    ctx.rectangle(0, 960, W, H - 960)
    ctx.clip()
    paint_layer(ctx, "v_rich", _v_rich)
    rays(ctx, 540, 1250, t, a=0.15 * k)
    draw_char(ctx, 470, 1600, SHOGUN, t, s=0.98, pose="rest", expr="smirk", gaze=(0, 0.5), seed=2)
    draw_char(ctx, 900, 1640, TASTER, t, s=0.72, pose="bowl", prop="bowl", expr="worried", gaze=(-0.7, 0.3), seed=5)
    rrect(ctx, 80, 1560, 760, 40, 8)
    fs(ctx, C("#2A1A14"), OUT, 5)
    for i, kind in enumerate(("red", "rice", "fish", "miso", "pickle")):
        bowl_food(ctx, 150 + i * 150, 1540, 0.75, kind, steam_t=t + i)
    ctx.rectangle(0, 960, W, H - 960)
    set_c(ctx, (0.05, 0.03, 0.02, 0.72 * (1 - k)))
    ctx.fill()
    if k < 0.5:
        text(ctx, "?", W / 2, 1300, 200, F_NUM, C("#E2B54A"), outline=OUT, ow=8, alpha=1 - 2 * k)
    label(ctx, 860, 1080, "ŞOGUN", 56, scale=pop(t, t1), tilt=3)
    label(ctx, 290, 1110, "ONLARCA TABAK", 40, scale=pop(t, sc.word(1, "onlarca")), bg=C("#FFF4D6"))
    ctx.restore()
    # yatay kırık
    rng = R(4)
    pts = [(-20, 960)] + [(W * i / 10, 960 + rng.uniform(-24, 24)) for i in range(1, 10)] + [(W + 20, 960)]
    for w_, a in ((30, 0.15), (14, 0.5)):
        poly(ctx, pts, close=False)
        set_c(ctx, (1, 0.85, 0.45, a))
        ctx.set_line_width(w_)
        ctx.stroke()
    poly(ctx, pts, close=False)
    set_c(ctx, OUT)
    ctx.set_line_width(7)
    ctx.stroke()


@scene
def r_jobs(ctx, t, d, sc):
    ctx.set_source_rgb(*C("#1A1410"))
    ctx.paint()
    paint_layer(ctx, "v_jobs_bg", lambda c: sea_pattern(c, 0, 0, W, H, col=C("#1A1410"), line_c=C("#2A2018")))
    ribbon(ctx, W / 2, 200, "PARA NASIL KAZANILIR?", 54, alpha=ease(prog(t, 0.0, 0.3)))
    specs = [(sc.L(0), "KORUMA (YOJİMBO)", C("#FFF4D6")), (sc.L(1), "ŞEMSİYE YAPIMI", C("#EEF4DC")),
             (sc.L(2), "HAYDUTLUK", C("#F2D6CC"))]
    for i, (tt, title, fill) in enumerate(specs):
        k = pop(t, tt)
        if k <= 0.01:
            continue
        x0, y0, w, h = 50, 300 + i * 370, 980, 345
        ctx.save()
        ctx.translate(x0 + w / 2, y0 + h / 2)
        ctx.scale(k, k)
        ctx.translate(-(x0 + w / 2), -(y0 + h / 2))
        panel(ctx, x0, y0, w, h, fill=fill)
        ctx.save()
        rrect(ctx, x0, y0, w, h, 22)
        ctx.clip()
        if i == 0:
            draw_char(ctx, 600, y0 + h + 30, RONIN_KASA, t, s=0.82, pose="hips", expr="determined", gaze=(0.6, 0), seed=1)
            draw_char(ctx, 860, y0 + h + 30, MERCHANT, t, s=0.78, pose="hold", prop="abacus", expr="happy",
                      gaze=(-0.6, 0), seed=3, face=-1)
        elif i == 1:
            for k2, (ux, col) in enumerate(((560, C("#B3283A")), (930, C("#2E5E8A")))):
                ctx.save()
                ctx.translate(ux, y0 + 150)
                ctx.move_to(-90, 30)
                ctx.curve_to(-70, -30, 70, -30, 90, 30)
                ctx.close_path()
                fs(ctx, col, OUT, 4)
                for j in range(-3, 4):
                    line(ctx, 0, -14, j * 25, 30, shade(col, -0.35), 2)
                line(ctx, 0, 30, 0, 140, C("#6A4A2A"), 5)
                ctx.restore()
            draw_char(ctx, 750, y0 + h + 30, RONIN, t, s=0.82, pose="hold", expr="sad", gaze=(0, 0.6), seed=2)
        else:
            sky(ctx, C("#5A3E5A"), C("#E8905A"), x=x0, y=y0, w=w, h=h)
            for bx in range(x0 + 300, x0 + w, 90):
                bamboo(ctx, bx, y0 + h, 400, seed=bx, col=C("#3E5A3A"))
            draw_char(ctx, 760, y0 + h + 30, BANDIT, t, s=0.82, pose="sword_ready", prop="katana", prop_ang=-40,
                      expr="angry", gaze=(0.6, 0), seed=7)
        ctx.restore()
        rrect(ctx, x0, y0, w, h, 22)
        fs(ctx, None, OUT, 6)
        ctx.arc(x0 + 70, y0 + 70, 46, 0, 2 * math.pi)
        fs(ctx, C("#C8202A"), OUT, 5)
        text(ctx, str(i + 1), x0 + 70, y0 + 74, 64, F_NUM, (1, 1, 1), outline=C("#5A0A0E"), ow=3)
        text(ctx, title, x0 + 136, y0 + 70, 44, F_UI, (1, 1, 1), align="left", outline=OUT, ow=5)
        ctx.restore()


@scene
def r_musashi(ctx, t, d, sc):
    sky(ctx, C("#3A1E2E"), C("#E8603A"), mid=C("#A83A3A"), h=1300)
    sun(ctx, 540, 930, 330, C("#F2A24A"), glow_c=C("#FFB060"), glow_r=640)
    mountains(ctx, 1150, 140, C("#2A1622"), seed=2, n=5)
    ground(ctx, 1220, C("#3A2230"))
    with Cam(ctx, 1.0 + 0.06 * t / d):
        draw_char(ctx, 540, 1400, MUSASHI, t, s=2.0, pose="sword_ready", prop="katana", prop_ang=-120,
                  expr="determined", gaze=(0, 0.2), seed=4)
    petals(ctx, t, n=20, col=C("#E8C0A0"), wind=160)
    if t < sc.L(1) + 0.4:
        ribbon(ctx, W / 2, 300, "EFSANE RONİNLER", 60, alpha=ease(prog(t, 0.1, 0.4)))
    else:
        name_card(ctx, t, sc.L(1), "MİYAMOTO MUSASHİ", "1584 – 1645", x=W / 2, y=260)
    tw = sc.word(1, "altmıştan")
    k = pop(t, tw)
    if k > 0.01:
        ctx.save()
        ctx.translate(260, 560)
        ctx.scale(k, k)
        panel(ctx, -200, -150, 400, 300, fill=C("#FFF4D6"))
        text(ctx, "DÜELLO", 0, -95, 42, F_UI, OUT)
        n = int(ease_out(prog(t, tw, tw + 1.4)) * 60)
        big_number(ctx, f"{n}+" if n >= 60 else str(n), 0, 30, 140)
        ctx.restore()
    k2 = pop(t, sc.L(2))
    if k2 > 0.01:
        ctx.save()
        ctx.translate(820, 560)
        ctx.scale(k2, k2)
        panel(ctx, -200, -150, 400, 300, fill=C("#FFF4D6"))
        text(ctx, "YENİLGİ", 0, -95, 42, F_UI, OUT)
        big_number(ctx, "0", 0, 30, 160)
        ctx.restore()
    if sc.L(2) < t < sc.L(2) + 0.35:
        fade(ctx, (1 - prog(t, sc.L(2), sc.L(2) + 0.35)) * 0.7, (1, 1, 1))


def _v_snow(c):
    sky(c, C("#0C1426"), C("#2E3A5A"), h=1300)
    c.rectangle(0, 860, W, 360)
    fs(c, lin(0, 860, 0, 1220, [(0, C("#C9C4BC")), (1, C("#8A8680"))]), OUT, 6)
    roof(c, -40, 860, W + 80, 60, C("#2A2E3E"), over=40, curve=20)
    c.rectangle(300, 780, 480, 440)
    fs(c, C("#4A3426"), OUT, 6)
    line(c, 540, 780, 540, 1220, OUT, 6)
    for k in range(4):
        for sx in (300, 540):
            c.arc(sx + 60 + k * 50, 960, 8, 0, 6.3)
            fs(c, C("#C9A24A"), OUT, 2)
    roof(c, 260, 780, 560, 110, C("#2A2E3E"), over=60, curve=30)
    c.rectangle(0, 840, W, 14)
    set_c(c, (0.95, 0.97, 1, 0.9))
    c.fill()
    ground(c, 1220, C("#DDE4EE"))


@scene
def r_47(ctx, t, d, sc):
    paint_layer(ctx, "v_snow", _v_snow)
    snow(ctx, t, n=70, speed=60, big=0.8, alpha=0.7)
    k = prog(t, 0.0, d * 0.8)
    for row in range(2):
        for i in range(5):
            x = lerp(-700, 260, ease(k)) + i * 190 - row * 95
            draw_char(ctx, x, 1330 + row * 70, RONIN47, t, s=0.62 + row * 0.08, walk=t * 6 + i,
                      prop="spear" if (i + row) % 2 else None, pose="side_hold" if (i + row) % 2 else "rest",
                      expr="determined", gaze=(1, 0), seed=100 + i + row * 7)
    snow(ctx, t + 10, n=60, speed=110, big=1.4, alpha=0.9, seed=9)
    big_title(ctx, t, 0.05, "47", 300, 260)
    label(ctx, 540, 470, "RONİN", 60, scale=pop(t, 0.3))
    kc = pop(t, sc.L(1))
    if kc > 0.01:
        ctx.save()
        ctx.translate(850, 590)
        ctx.scale(kc * 0.9, kc * 0.9)
        rrect(ctx, -120, -120, 240, 240, 14)
        fs(ctx, C("#FFF4D6"), OUT, 6)
        rrect(ctx, -120, -120, 240, 64, 14)
        fs(ctx, C("#C8202A"), OUT, 6)
        text(ctx, "BEKLEYİŞ", 0, -88, 30, F_UI, (1, 1, 1))
        big_number(ctx, "2 YIL", 0, 30, 70)
        ctx.restore()
    ribbon(ctx, W / 2, 800, "EN ÜNLÜ EFSANE", 54,
           alpha=ease(prog(t, sc.word(2, "efsanesi") - 0.5, sc.word(2, "efsanesi"))))


@scene
def r_outro(ctx, t, d, sc):
    sky(ctx, C("#3A2A5A"), C("#F2A24A"), mid=C("#C8604A"), h=1350)
    sun(ctx, 760, 1080, 170, C("#F8C46A"), glow_c=C("#FFC87A"), glow_r=600)
    mountains(ctx, 1180, 150, C("#4A2E4A"), seed=31, n=5)
    poly(ctx, [(-50, H + 10), (-50, 1260), (400, 1220), (W + 50, 1290), (W + 50, H + 10)])
    fs(ctx, lin(0, 1220, 0, H, [(0, C("#3A2030")), (1, C("#1A1018"))]), None)
    sakura(ctx, 120, 1280, 1.0, seed=7, bloom=C("#E89AB0"))
    petals(ctx, t, n=40, col=C("#F7C0D0"))
    t2 = sc.L(2)
    draw_char(ctx, 560, 1300, RONIN_KASA, t, s=1.45, pose="wave" if t > t2 else "think",
              expr="happy" if t > t2 else "neutral", gaze=(0, 0.2), seed=1)
    if t < t2:
        bubble(ctx, W / 2, 330, 860, 130, "SEN OLSAYDIN?", 70, a=ease(prog(t, 0.0, 0.25)), tail=(1, 1),
               fill=C("#FFF4D6"))
        k = pop(t, 0.5)
        if k > 0.01:
            ctx.save()
            ctx.translate(880, 1240)
            ctx.scale(k, k)
            line(ctx, 0, 0, 0, -520, OUT, 16)
            line(ctx, 0, 0, 0, -520, C("#7A5A3A"), 9)
            for j, (txt, sgn, y) in enumerate((("YENİ HAYAT", -1, -470), ("YOLLAR", -1, -360))):
                ctx.save()
                ctx.translate(0, y)
                pts = [(0, -40), (sgn * 250, -40), (sgn * 300, 0), (sgn * 250, 40), (0, 40)]
                poly(ctx, pts)
                fs(ctx, C("#F6EBD2"), OUT, 5)
                text(ctx, txt, sgn * 140, 0, 38, F_UI, OUT)
                ctx.restore()
            ctx.restore()
        if t > sc.L(1):
            ribbon(ctx, W / 2, 520, "YORUMLARA YAZ!", 58, alpha=ease(prog(t, sc.L(1), sc.L(1) + 0.2)))
    else:
        hourglass_logo(ctx, W / 2, 360, 1.1 * pop(t, t2), t)
        g = lin(0, 520, 0, 620, [(0, C("#FFE9A0")), (0.5, C("#E2B54A")), (1, C("#9A6A20"))])
        text(ctx, "ZAMAN KIRIĞI", W / 2, 580, 100, F_UI, g, outline=C("#2A1A0A"), ow=6,
             alpha=ease(prog(t, t2 + 0.2, t2 + 0.5)))
        k = pop(t, t2 + 0.3)
        if k > 0.01:
            ctx.save()
            ctx.translate(W / 2, 740)
            ctx.scale(k * (1 + 0.04 * math.sin(t * 8)), k * (1 + 0.04 * math.sin(t * 8)))
            rrect(ctx, -330, -70, 660, 140, 34)
            fs(ctx, C("#E62E2E"), OUT, 6)
            text(ctx, "TAM VİDEO KANALDA", 0, 2, 52, F_UI, (1, 1, 1))
            ctx.restore()


# =========================================================================== altyazı
def _chunks(txt, maxw=3, maxc=20):
    words = txt.split()
    out, cur = [], []
    for w in words:
        if cur and (len(cur) >= maxw or len(" ".join(cur + [w])) > maxc):
            out.append(cur)
            cur = []
        cur.append(w)
        if w[-1] in ",.?!:" and len(cur) >= 2:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def captions(ctx, tg, infos, idx):
    inf = infos[idx]
    tl = tg - inf.start
    active = None
    for i, (st, du, txt) in enumerate(inf.lines):
        nxt = inf.lines[i + 1][0] if i + 1 < len(inf.lines) else st + du + 0.25
        if st <= tl < nxt:
            active = (st, du, txt)
    if active is None:
        return
    st, du, txt = active
    cap_y = 975 if inf.id == "r_food" else CAP_Y
    chunks = _chunks(txt)
    total = sum(len(" ".join(c)) for c in chunks)
    t = st
    for c in chunks:
        cd = du * len(" ".join(c)) / total
        if t <= tl < t + cd or c is chunks[-1]:
            break
        t += cd
    # kelime vurgusu
    pos = (tl - t) / max(cd, 0.01)
    lens = [len(w) for w in c]
    acc, hi = 0, len(c) - 1
    for i, ln in enumerate(lens):
        acc += ln + 1
        if pos * sum(l + 1 for l in lens) < acc:
            hi = i
            break
    words = [tr_upper(w) for w in c]
    size = 88
    while True:
        sp = text_w(ctx, " ", size, F_UI)
        widths = [text_w(ctx, w, size, F_UI) for w in words]
        tw = sum(widths) + sp * (len(words) - 1)
        if tw < 960 or size < 50:
            break
        size -= 4
    k = ease_back(prog(tl, t, t + 0.14), 2.0)
    ctx.save()
    ctx.translate(W / 2, cap_y)
    ctx.scale(0.8 + 0.2 * k, 0.8 + 0.2 * k)
    x = -tw / 2
    for i, (w, ww) in enumerate(zip(words, widths)):
        col = C("#FFD54A") if i == hi else (1, 1, 1)
        text(ctx, w, x, 0, size, F_UI, col, align="left", outline=OUT, ow=9, shadow=(0, 0, 0, 0.5), sdy=7)
        x += ww + sp
    ctx.restore()


# =========================================================================== üretim hattı
TL_JSON = os.path.join(BUILD, "reel_timeline.json")
MIX = os.path.join(BUILD, "reel_mix.wav")
FINAL = os.path.join(OUTDIR, "ronin_reels_1dk.mp4")


def setup_render():
    import render
    render.CFG.update(timeline=TL_JSON, script=REEL, post=captions, fade_in=False,
                      chunk_dir=os.path.join(BUILD, "reel_chunks"), out=os.path.join(BUILD, "reel_noaudio.mp4"))
    return render


def make_voice():
    import tts
    return tts.synth_all(scenes=REEL, voice_dir=os.path.join(BUILD, "reel_voice"), out_json=TL_JSON,
                         length_scale=1.06, head=0.12, tail=0.32, gap_fn=gap_fn)


def stills():
    render = setup_render()
    total, infos = render.load_timeline()
    s, ctx = render.new_surface()
    d = os.path.join(BUILD, "reel_stills")
    os.makedirs(d, exist_ok=True)
    out = []
    for inf in infos:
        for i, (st, du, _) in enumerate(inf.lines):
            tg = inf.start + st + du * 0.8
            render.draw_frame(ctx, tg, total, infos)
            p = os.path.join(d, f"{inf.id}_{i}.png")
            s.write_to_png(p)
            out.append(p)
    return out


def cover(path):
    """Reels kapak görseli (altyazısız)."""
    render = setup_render()
    render.CFG["post"] = None
    total, infos = render.load_timeline()
    s, ctx = render.new_surface()
    inf = infos[0]
    render.draw_frame(ctx, inf.start + inf.lines[2][0] + inf.lines[2][1] + 0.1, total, infos)
    s.write_to_png(path)
    render.CFG["post"] = captions
    return path


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    print("1/4 Seslendirme...")
    make_voice()
    if "--stills" in sys.argv:
        print("\n".join(stills()))
        return
    import audio
    print("2/4 Müzik ve efektler...")
    audio.build_mix(timeline_json=TL_JSON, script=REEL, out=MIX, music_gain=0.75, duck_depth=0.5)
    render = setup_render()
    print("3/4 Kareler çiziliyor...")
    video = render.render_all(int(os.environ.get("WORKERS", os.cpu_count() or 4)))
    print("4/4 Birleştiriliyor...")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-i", MIX, "-map", "0:v", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", FINAL], check=True)
    cover(os.path.join(OUTDIR, "reels_kapak.png"))
    print("Bitti:", FINAL)


if __name__ == "__main__":
    main()
