# -*- coding: utf-8 -*-
"""Sahneler 2: Bölüm 4 → kapanış."""
import math

from core import *  # noqa: F401,F403
from core import C, W, H, OUT
from chars import (draw_char, silhouette, RONIN, RONIN_KASA, SHOGUN, DAIMYO, SAMURAI, PEASANT, MERCHANT, MONK,
                   BANDIT, GUARD, MUSASHI, KOJIRO, CHILD, CHILD2, WOMAN, SANADA, TOKU_SOLDIER, ASANO, KIRA,
                   RONIN47, YUI, mon_circle, mon_aoi)
from bgs import *  # noqa: F401,F403
from scene_util import *  # noqa: F401,F403
from scenes1 import _room_static, _poor_room, _low_table


# =========================================================================== BÖLÜM 4
def _market(c):
    sky(c, C("#A8D0E6"), C("#F6EBD2"))
    cloud(c, 120, 140, 500, 50, (1, 1, 1), 0.9)
    cloud(c, 1200, 100, 420, 44, (1, 1, 1), 0.85)
    for i in range(6):
        house(c, -80 + i * 360, 800, 330, 230, roof_col=C("#56606E"), wall=C("#F1E6CF"), wood=C("#7A5A3E"),
              noren=[C("#2E4A7A"), C("#A3191F"), C("#4A6A3A")][i % 3], two_floor=(i % 2 == 1))
    ground(c, 800, C("#D2BC92"))


@scene
def job_yojimbo(ctx, t, d, sc):
    t1, t2 = sc.L(1), sc.L(2)
    pan = -prog(t, 0, d) * 34
    with Cam(ctx, 1.04, pan, 0):
        paint_layer(ctx, "market", _market)
        for i, x in enumerate((240, 960, 1680)):
            ellipse(ctx, x, 560, 24, 32)
            fs(ctx, C("#E8452E"), OUT, 4)
        if t < t2:
            walk_t = t * 6
            x = lerp(500, 1100, prog(t, 0, t2))
            draw_char(ctx, x + 330, 1010, MERCHANT, t, s=1.05, walk=walk_t, pose="hold", prop="abacus", expr="happy",
                      gaze=(0.6, 0), seed=3)
            draw_char(ctx, x, 1010, RONIN_KASA, t, s=1.1, walk=walk_t + 1.2, expr="determined", gaze=(0.7, 0), seed=1)
        else:
            lt = t - t2
            draw_char(ctx, 1260, 1010, MERCHANT, t, s=1.05, pose="beg", expr="happy", gaze=(-0.7, 0), seed=3, face=-1)
            draw_char(ctx, 820, 1010, RONIN_KASA, t, s=1.1, pose="hips", expr="smirk", gaze=(0.7, 0), seed=1)
            tc = sc.word(2, "maaş") - 0.3
            for k in range(6):
                kk = prog(t, tc + k * 0.12, tc + k * 0.12 + 0.6)
                if 0 < kk < 1:
                    x = lerp(1200, 880, kk)
                    y = lerp(780, 760, kk) - math.sin(kk * math.pi) * 200
                    coin(ctx, x, y, 22)
                elif kk >= 1:
                    coin(ctx, 860 + k * 8, 1030 - k * 10, 22)
    if t < t1:
        caption(ctx, "BİR RONİN NE İŞ YAPABİLİRDİ?", t, 0.4, y=160, size=50, dur=t1 - 0.2)
    num_card(ctx, t, t1 + 0.2, 1, "YOJİMBO", "KORUMA / BEDEL ALAN KILIÇ")
    if t > t2:
        # ters dünya mini merdiveni
        kk = pop(t, sc.word(2, "en altındaki"))
        if kk > 0.01:
            ctx.save()
            ctx.translate(1600, 470)
            ctx.scale(kk, kk)
            panel(ctx, -170, -150, 340, 300, fill=C("#FFF4D6"))
            for i, (nm, col) in enumerate((("SAMURAY", C("#3E6FA8")), ("KÖYLÜ", C("#5E9A4E")), ("TÜCCAR", C("#8C8C8C")))):
                rrect(ctx, -130, -120 + i * 80, 260, 64, 10)
                fs(ctx, col, OUT, 4)
                text(ctx, nm, 0, -88 + i * 80, 32, F_UI, (1, 1, 1), outline=OUT, ow=2)
            arrow(ctx, 150, 90, 150, -90, k=prog(t, sc.word(2, "maaş") - 0.5, sc.word(2, "maaş")), c=C("#E2B54A"))
            ctx.restore()
            stamp(ctx, t, sc.word(2, "ödüyordu"), "İRONİ!", 1600, 760, 60)


def _terakoya(c):
    c.set_source_rgb(*C("#4A3626"))
    c.paint()
    shoji_wall(c, 0, 60, W, 640, lit=True)
    tatami(c, 700, H)
    scroll_paper(c, 160, 120, 240, 420)
    for k, ch in enumerate("読書"):
        kanji(c, ch, 280, 240 + k * 160, 120)


def _dojo(c):
    c.set_source_rgb(*C("#5A3A22"))
    c.paint()
    for i in range(24):
        c.rectangle(i * 80, 0, 80, 720)
        set_c(c, shade(C("#8A5A32"), (i % 3) * 0.04 - 0.04))
        c.fill()
        line(c, i * 80, 0, i * 80, 720, C("#4A2E1A"), 3)
    rrect(c, 760, 100, 400, 300, 8)
    fs(c, C("#F6EBD2"), OUT, 6)
    kanji(c, "武道", 960, 250, 150)
    # bokken rafı
    for k in range(6):
        line(c, 1400 + k * 60, 200, 1400 + k * 60, 560, OUT, 14)
        line(c, 1400 + k * 60, 200, 1400 + k * 60, 560, C("#B07A45"), 8)
    c.rectangle(1360, 560, 380, 24)
    fs(c, C("#4A2E1A"), OUT, 4)
    c.rectangle(0, 720, W, H - 720)
    fs(c, lin(0, 720, 0, H, [(0, C("#C99A5E")), (1, C("#A6763E"))]), None)
    for k in range(12):
        line(c, 0, 720 + k * 32 + k * k * 2, W, 720 + k * 32 + k * k * 2, C("#8A5A32"), 2)


@scene
def job_teacher(ctx, t, d, sc):
    t1 = sc.L(1)
    if t < t1 - 0.2:
        paint_layer(ctx, "terakoya", _terakoya)
        draw_char(ctx, 1500, 960, RONIN, t, s=1.15, pose="hold", prop="scroll", expr="happy", gaze=(-0.7, 0.2), seed=1)
        for i in range(3):
            x = 520 + i * 300
            draw_char(ctx, x, 1000, [CHILD, CHILD2, CHILD][i], t, s=0.7, pose="write", prop="brush",
                      expr="neutral" if i != 1 else "happy", gaze=(0.2, 0.8), seed=5 + i)
            rrect(ctx, x - 120, 920, 240, 30, 6)
            fs(ctx, C("#6B3A1F"), OUT, 5)
            ctx.rectangle(x - 90, 950, 20, 60)
            fs(ctx, C("#4A2814"), OUT, 3)
            ctx.rectangle(x + 70, 950, 20, 60)
            fs(ctx, C("#4A2814"), OUT, 3)
            rrect(ctx, x - 60, 904, 120, 20, 3)
            fs(ctx, C("#F6EBD2"), OUT, 3)
        num_card(ctx, t, 0.2, 2, "ÖĞRETMENLİK", "TAPINAK OKULU (TERAKOYA)")
    else:
        paint_layer(ctx, "dojo", _dojo)
        lt = t - t1
        for i in range(3):
            ph = (lt * 1.1 + i * 0.05) % 1.0
            up = ph < 0.5
            draw_char(ctx, 420 + i * 300, 1000, SAMURAI if i != 1 else dict(SAMURAI, robe=C("#F1E8D8"), hakama=C("#2D3446")),
                      t, s=0.9, pose="raise" if up else "sword_ready", prop="bokken", prop_ang=-100 if up else -55,
                      expr="determined", gaze=(0.8, 0), seed=8 + i)
        draw_char(ctx, 1520, 1010, RONIN, t, s=1.15, pose="point", expr="determined", gaze=(-0.8, 0), face=-1, seed=1)
        num_card(ctx, t, t1, 2, "DOJO", "KILIÇ OKULU")


@scene
def job_craft(ctx, t, d, sc):
    t1 = sc.L(1)
    paint_layer(ctx, "poor_room", _poor_room)
    # pencereden yağmur
    ctx.save()
    ctx.rectangle(1300, 180, 420, 340)
    ctx.clip()
    ctx.rectangle(1300, 180, 420, 340)
    set_c(ctx, C("#1A2238"))
    ctx.fill()
    rain(ctx, t, n=60, alpha=0.6)
    ctx.restore()
    ctx.rectangle(1300, 180, 420, 340)
    fs(ctx, None, C("#3A2A1E"), 14)
    candle(ctx, 300, 900, t, 1.4)
    # kuruyan şemsiyeler
    for i, (x, col) in enumerate(((620, C("#B3283A")), (1550, C("#2E5E8A")), (1800, C("#C9902A")))):
        ctx.save()
        ctx.translate(x, 740)
        ctx.move_to(-130, 30)
        ctx.curve_to(-100, -40, 100, -40, 130, 30)
        ctx.close_path()
        fs(ctx, col, OUT, 5)
        for k in range(-3, 4):
            line(ctx, 0, -20, k * 36, 30, shade(col, -0.35), 2)
        line(ctx, 0, 30, 0, 200, C("#6A4A2A"), 6)
        ctx.restore()
    draw_char(ctx, 1040, 1010, RONIN, t, s=1.2, pose="hold", expr="sad" if t > t1 else "neutral", gaze=(0, 0.7), seed=1)
    # elde yarım şemsiye iskeleti
    ctx.save()
    ctx.translate(1040, 870)
    ctx.scale(0.8, 0.8)
    ctx.rotate(math.sin(t * 1.5) * 0.08)
    for k in range(-5, 6):
        line(ctx, 0, 40, k * 22, -60, C("#C9A46A"), 3)
    ctx.move_to(-110, -60)
    ctx.curve_to(-60, -90, 0, -90, 20, -70)
    ctx.line_to(0, 40)
    ctx.close_path()
    fs(ctx, (0.95, 0.9, 0.8, 0.9), OUT, 3)
    ctx.restore()
    num_card(ctx, t, 0.2, 3, "EL İŞİ", "ŞEMSİYE · FENER · SANDALET")
    if t > t1:
        lt = t - t1
        a = ease(prog(t, t1, t1 + 0.5))
        thought(ctx, 1420, 380, 300, 190, a=a, src=(1120, 640))
        if a > 0:
            ctx.save()
            ellipse(ctx, 1420, 380, 290, 180)
            ctx.clip()
            ctx.push_group()
            sky(ctx, C("#E8A060"), C("#F6D8A0"), x=1120, y=200, w=600, h=380)
            ground(ctx, 470, C("#8A6A4A"), h=120)
            # at ve binici siluet
            hx = 1400 + math.sin(lt * 3) * 10
            gal = math.sin(lt * 9)
            ctx.translate(hx, 470 - abs(gal) * 8)
            set_c(ctx, C("#3A2418"))
            ellipse(ctx, 0, -78, 92, 38)                     # gövde
            ctx.fill()
            poly(ctx, [(60, -100), (96, -150), (112, -160), (150, -150), (152, -132), (118, -126), (92, -80)])  # boyun+baş
            ctx.fill()
            poly(ctx, [(104, -160), (110, -180), (118, -158)])  # kulak
            ctx.fill()
            poly(ctx, [(-88, -92), (-130, -60 + gal * 10), (-120, -50 + gal * 10), (-84, -70)])  # kuyruk
            ctx.fill()
            for k, (lx, ph) in enumerate(((-60, 0), (-40, 1.6), (44, 0.8), (64, 2.4))):
                a1 = math.sin(lt * 9 + ph) * 0.45
                ctx.save()
                ctx.translate(lx, -60)
                ctx.rotate(a1)
                ctx.rectangle(-6, 0, 12, 62)
                ctx.fill()
                ctx.restore()
            ellipse(ctx, 0, -132, 20, 34)                    # binici
            ctx.fill()
            ctx.arc(4, -182, 20, 0, 6.3)
            ctx.fill()
            poly(ctx, [(-40, -192), (48, -192), (4, -226)])  # kabuto
            ctx.fill()
            line(ctx, 14, -150, 96, -236, C("#3A2418"), 6)  # mızrak
            nobori(ctx, -40, -120, 170, col=C("#F1E8D8"), mon=C("#A3191F"), wave_t=lt)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(a)
            ctx.restore()


def _forest_road(c):
    sky(c, C("#5A3E5A"), C("#E8905A"))
    sun(c, 960, 560, 130, C("#F2A24A"), glow_c=C("#FFC87A"), glow_r=420)
    mountains(c, 640, 150, C("#5A4060"), seed=11, n=7)
    for i in range(14):
        bamboo(c, 40 + i * 140, 840, 900, seed=i, col=C("#3E5A3A"))
    ground(c, 840, C("#6A5236"))
    c.rectangle(0, 0, W, H)
    set_c(c, (0.2, 0.05, 0.15, 0.25))
    c.fill()


@scene
def job_bandit(ctx, t, d, sc):
    t1 = sc.L(1)
    if t < t1:
        sh = shake(t, 8 * (1 - prog(t, sc.word(0, "haydut"), sc.word(0, "haydut") + 0.4))) if t > sc.word(0, "haydut") else (0, 0)
        with Cam(ctx, 1.03, sh[0], sh[1]):
            paint_layer(ctx, "forest", _forest_road)
            tj = sc.word(0, "haydut") - 0.2
            k = ease_out(prog(t, tj, tj + 0.45))
            bx = lerp(-200, 760, k)
            by = 1010 - math.sin(k * math.pi) * 200
            draw_char(ctx, 1320, 1010, MERCHANT, t, s=1.05, pose="shrug" if t > tj + 0.3 else "hold",
                      expr="surprised" if t > tj + 0.3 else "happy", gaze=(-0.8, 0), seed=3, face=-1)
            if t > tj:
                draw_char(ctx, bx, by, BANDIT, t, s=1.15, pose="sword_ready", prop="katana", prop_ang=-40, expr="angry",
                          gaze=(0.8, 0), seed=7)
            if t > sc.word(0, "soydular"):
                icon_question(ctx, 1320, 520, 0.6 * pop(t, sc.word(0, "soydular")))
        num_card(ctx, t, 0.2, 4, "HAYDUTLUK", "EN KARANLIK YOL")
    else:
        paint_layer(ctx, "village_bg", _village_simple)
        draw_char(ctx, 960, 1020, RONIN_KASA, t, s=1.15, pose="cross", expr="neutral", gaze=(0, 0.3), seed=1)
        for i in range(4):
            sgn = -1 if i < 2 else 1
            x = 960 + sgn * (420 + (i % 2) * 260)
            sp = [PEASANT, WOMAN, dict(PEASANT, hat=None, robe=C("#6A7A5A")), CHILD][i]
            draw_char(ctx, x, 1030, sp, t, s=0.85 if sp is not CHILD else 0.6, pose="cheer" if sgn < 0 and i == 0 else ("think" if sgn > 0 else "rest"),
                      expr="happy" if sgn < 0 else "worried", gaze=(-sgn * 0.8, 0), seed=30 + i)
        label(ctx, 520, 360, "SAYGI", 60, scale=pop(t, sc.word(1, "saygıyla")), bg=C("#DFF2D0"))
        label(ctx, 1400, 360, "KORKU", 60, scale=pop(t, sc.word(1, "korkuyla")), bg=C("#F6D0C8"))


def _village_simple(c):
    sky(c, C("#9FC8E0"), C("#F3E6CC"))
    fuji(c, 1400, 700, 900, 380, col=C("#7E9AB8"))
    mountains(c, 700, 120, C("#7FA070"), seed=3, n=7)
    for i in range(4):
        house(c, -100 + i * 560, 830, 330, 200, roof_col=C("#8A7A5A"), wall=C("#EFE3C8"), wood=C("#7A5A3E"),
              door=True)
    ground(c, 830, C("#9AB070"))


# =========================================================================== BÖLÜM 5
@scene
def road_travel(ctx, t, d, sc):
    sky(ctx, C("#8EC5E8"), C("#F6EBD2"))
    sun(ctx, 300, 200, 70, C("#F2E08A"), glow_c=C("#FFF4C0"), glow_r=260)
    cloud(ctx, 900 - t * 8, 150, 520, 50, (1, 1, 1), 0.9)
    cloud(ctx, 200 - t * 5, 260, 420, 40, (1, 1, 1), 0.8)
    fuji(ctx, 1300 - t * 4, 720, 1100, 480)
    off = t * 60
    ctx.save()
    ctx.translate(-(off * 0.5) % 1400, 0)
    for k in range(3):
        mountains(ctx, 760, 120, C("#7FA070"), seed=5, n=6, x0=k * 1400 - 100, x1=(k + 1) * 1400 + 100)
    ctx.restore()
    ground(ctx, 800, C("#A8B86E"))
    # yol
    poly(ctx, [(-50, 900), (W + 50, 880), (W + 50, 1010), (-50, 1030)])
    fs(ctx, C("#D9C08A"), OUT, 4)
    off2 = (t * 200) % 700
    for k in range(5):
        x = k * 700 - off2
        pine(ctx, x, 880, 0.9, seed=k)
    off3 = (t * 200) % 900
    for k in range(4):
        x = k * 900 - off3 + 450
        stone_lantern(ctx, x, 1060, 0.7)
    draw_char(ctx, 900, 1000, RONIN_KASA, t, s=1.05, walk=t * 6.5, expr="determined", gaze=(0.7, 0), seed=1,
              prop="nobori" if False else None)
    # tabela
    k = pop(t, 0.6)
    if k > 0.01:
        ctx.save()
        ctx.translate(1550, 860)
        ctx.scale(k, k)
        line(ctx, 0, 0, 0, -260, OUT, 14)
        line(ctx, 0, 0, 0, -260, C("#7A5A3A"), 8)
        rrect(ctx, -110, -300, 220, 90, 8)
        fs(ctx, C("#F6EBD2"), OUT, 5)
        kanji(ctx, "東海道", 0, -268, 44)
        text(ctx, "TOKAIDO", 0, -228, 24, F_UI, OUT)
        ctx.restore()
    ribbon(ctx, W / 2, 130, "MUSHA SHUGYO", 56, alpha=ease(prog(t, sc.word(0, "hac") - 0.3, sc.word(0, "hac"))))
    label(ctx, W / 2, 250, "SAVAŞÇI YOLCULUĞU", 40, scale=pop(t, sc.word(0, "hac") + 0.3), bg=C("#FFF4D6"))


def _checkpoint(c):
    sky(c, C("#A0B8C8"), C("#EEE2C8"))
    mountains(c, 640, 220, C("#6E8A7A"), seed=9, n=7)
    mountains(c, 720, 120, C("#5E7A5A"), seed=10, n=6)
    ground(c, 820, C("#B8A272"))
    fence(c, 0, 600, 860, 120)
    fence(c, 1320, W, 860, 120)
    # kapı
    for x in (640, 1280):
        c.rectangle(x - 26, 360, 52, 500)
        fs(c, C("#5A3E2A"), OUT, 6)
    c.rectangle(600, 380, 720, 50)
    fs(c, C("#5A3E2A"), OUT, 6)
    roof(c, 600, 380, 720, 90, C("#3E4652"), over=60, curve=30)
    rrect(c, 880, 440, 160, 70, 6)
    fs(c, C("#F6EBD2"), OUT, 4)
    kanji(c, "関所", 960, 476, 50)


@scene
def checkpoint(ctx, t, d, sc):
    t1 = sc.L(1)
    paint_layer(ctx, "checkpoint", _checkpoint)
    susp = t > t1
    draw_char(ctx, 560, 1010, GUARD, t, s=1.0, pose="side_hold", prop="spear", expr="angry" if susp else "determined",
              gaze=(1, 0), seed=11)
    draw_char(ctx, 1360, 1010, GUARD, t, s=1.0, pose="side_hold", prop="spear", expr="angry" if susp else "determined",
              gaze=(-1, 0), seed=12, face=-1)
    tp = sc.word(0, "izin belgesi")
    x = lerp(-150, 960, ease_out(prog(t, 0, 3.0)))
    walk = t * 6.5 if t < 3.0 else None
    draw_char(ctx, x, 1030, RONIN_KASA, t, s=1.05, walk=walk, pose="write" if t > tp else "rest",
              prop="permit" if t > tp else None, expr="worried" if susp else "neutral", gaze=(0.5, 0), seed=1)
    name_card(ctx, t, 0.8, "SEKISHO", "KONTROL NOKTASI", y=150, dur=tp - 0.6)
    label(ctx, 1140, 640, "TEGATA = İZİN BELGESİ", 38, scale=pop(t, tp + 0.3), bg=C("#FFF4D6"))
    if susp:
        for i, xx in enumerate((560, 1360)):
            k = pop(t, t1 + 0.3 + i * 0.2)
            if k > 0.01:
                text(ctx, "!", xx + 120, 560, 140 * k, F_NUM, C("#E64A3C"), outline=OUT, ow=6)
        stamp(ctx, t, sc.word(1, "şüphelendiği"), "ŞÜPHELİ", 960, 230, 80)


@scene
def musashi(ctx, t, d, sc):
    t1 = sc.L(1)
    sky(ctx, C("#3A1E2E"), C("#E8603A"), mid=C("#A83A3A"))
    sun(ctx, 960, 620, 260, C("#F2A24A"), glow_c=C("#FFB060"), glow_r=600)
    mountains(ctx, 760, 120, C("#2A1622"), seed=2, n=8)
    ground(ctx, 800, C("#3A2230"))
    grass_tufts(ctx, 820, 1080, 90, 4, C("#1E1018"))
    z = 1.0 + 0.06 * t / d
    with Cam(ctx, z):
        draw_char(ctx, 960, 1040, MUSASHI, t, s=1.6, pose="sword_ready", prop="katana", prop_ang=-120,
                  expr="determined", gaze=(0, 0.2), seed=4)
        # ikinci kılıç (Niten Ichi-ryu)
    petals(ctx, t, n=20, col=C("#E8C0A0"), wind=160)
    name_card(ctx, t, 0.5, "MİYAMOTO MUSASHİ", "1584 – 1645", y=150, dur=t1 + 0.3)
    if t > t1:
        k = pop(t, t1 + 0.2)
        if k > 0.01:
            ctx.save()
            ctx.translate(380, 420)
            ctx.scale(k, k)
            panel(ctx, -230, -190, 460, 380, fill=C("#FFF4D6"))
            text(ctx, "DÜELLO", 0, -130, 44, F_UI, OUT)
            n = int(ease_out(prog(t, t1 + 0.4, t1 + 3.0)) * 60)
            big_number(ctx, f"{n}+" if n >= 60 else str(n), 0, 10, 150)
            ctx.restore()
        k2 = pop(t, sc.word(1, "kaybetmedi"))
        if k2 > 0.01:
            ctx.save()
            ctx.translate(1540, 420)
            ctx.scale(k2, k2)
            panel(ctx, -230, -190, 460, 380, fill=C("#FFF4D6"))
            text(ctx, "YENİLGİ", 0, -130, 44, F_UI, OUT)
            big_number(ctx, "0", 0, 10, 170)
            ctx.restore()


@scene
def ganryujima(ctx, t, d, sc):
    t1, t2 = sc.L(1), sc.L(2)
    if t < t2:
        tc = sc.word(1, "kazandı")
        sh = shake(t, 16 * (1 - prog(t, tc, tc + 0.5))) if t > tc else (0, 0)
        with Cam(ctx, 1.0 + 0.05 * t / t2, sh[0], sh[1]):
            sky(ctx, C("#F6C88A"), C("#FBE8C8"))
            sun(ctx, 1500, 380, 120, C("#E8603A"), glow_c=C("#FFC87A"), glow_r=380)
            cloud(ctx, 200, 180, 600, 50, (1, 1, 1), 0.8)
            # ada
            poly(ctx, [(1050, 820), (1150, 700), (1400, 660), (1700, 690), (1900, 760), (1980, 820)])
            fs(ctx, lin(0, 660, 0, 820, [(0, C("#8A9A5A")), (1, C("#5A6A3A"))]), OUT, 6)
            pine(ctx, 1700, 700, 0.6, seed=3)
            waves(ctx, 780, t, col=C("#3A78A8"), amp=16, n=8, speed=30, seed=1)
            # kojiro
            fallen = t > tc + 0.3
            draw_char(ctx, 1380, 730, KOJIRO, t, s=0.85, pose="sword_ready", prop="nodachi",
                      prop_ang=-150 if not fallen else 20, expr="angry" if not fallen else "closed",
                      gaze=(-0.8, 0), seed=5, tilt=0 if not fallen else -70 * ease_out(prog(t, tc + 0.3, tc + 0.9)),
                      face=-1)
            # kayık + musashi
            bx = lerp(-200, 760, ease_out(prog(t, 0, max(1.0, t1 + 1.0))))
            if t > tc - 0.5:
                bx = 760
            boat(ctx, bx, 900, 1.0, t)
            mx = bx if t < tc - 0.6 else lerp(bx, 1150, ease_out(prog(t, tc - 0.6, tc)))
            my = 880 if t < tc - 0.6 else lerp(880, 760, ease_out(prog(t, tc - 0.6, tc)))
            draw_char(ctx, mx, my, MUSASHI, t, s=0.85, pose="raise" if t < tc else "slash", prop="oar",
                      prop_ang=-95 if t < tc else 10, expr="determined", gaze=(0.8, 0), seed=4)
            waves(ctx, 930, t + 2, col=C("#2E6A98"), amp=22, n=6, speed=50, seed=2)
        fade(ctx, (1 - prog(t, tc, tc + 0.4)) * 0.9 if t > tc else 0, (1, 1, 1))
        name_card(ctx, t, 0.5, "1612 · GANRYUJIMA", "MUSASHI vs. SASAKI KOJIRO", y=150, dur=t1)
        label(ctx, 700, 420, "KÜREKTEN TAHTA KILIÇ", 38, scale=pop(t, sc.word(1, "kürekten")), bg=C("#FFF4D6"))
    else:
        parchment(ctx, seed=21)
        k = max(0.02, pop(t, t2 + 0.1))
        ctx.save()
        ctx.translate(560, 560)
        ctx.scale(k, k)
        ctx.rotate(-0.05)
        rrect(ctx, -230, -300, 460, 600, 12)
        fs(ctx, lin(-230, 0, 230, 0, [(0, C("#3A4A6A")), (1, C("#24304A"))]), OUT, 7)
        rrect(ctx, 60, -260, 120, 520, 6)
        fs(ctx, C("#F6EBD2"), OUT, 4)
        kanji(ctx, "五輪書", 120, 0, 92)
        for k2 in range(4):
            line(ctx, -230, -220 + k2 * 140, -200, -220 + k2 * 140, C("#C9A24A"), 6)
        ctx.restore()
        ribbon(ctx, 1300, 260, "BEŞ HALKA KİTABI", 52, alpha=ease(prog(t, t2 + 0.4, t2 + 0.8)))
        for i, (ch, nm) in enumerate((("地", "TOPRAK"), ("水", "SU"), ("火", "ATEŞ"), ("風", "RÜZGÂR"), ("空", "BOŞLUK"))):
            kk = pop(t, t2 + 0.8 + i * 0.25)
            if kk > 0.01:
                ctx.save()
                ctx.translate(1000 + i * 175, 560)
                ctx.scale(kk, kk)
                ctx.arc(0, 0, 70, 0, 6.3)
                fs(ctx, C("#FFF4D6"), OUT, 5)
                kanji(ctx, ch, 0, 0, 80)
                ctx.restore()
                text(ctx, nm, 1000 + i * 175, 680, 28, F_UI, OUT, alpha=clamp(kk))
        caption(ctx, "1645 · HÂLÂ OKUNUYOR", t, t2 + 1.8, y=900, size=44)


# =========================================================================== BÖLÜM 6
def _osaka_bg(c):
    sky(c, C("#3A3448"), C("#B87A5A"), mid=C("#6A5060"))
    mountains(c, 700, 160, C("#3A3040"), seed=12, n=8)
    ground(c, 820, C("#5A4A3E"))


@scene
def osaka_call(ctx, t, d, sc):
    t1 = sc.L(1)
    paint_layer(ctx, "osaka_bg", _osaka_bg)
    castle(ctx, 960, 820, s=0.72, dark=True, gold=C("#E2B54A"))
    fog(ctx, t, 800, col=(0.8, 0.7, 0.7), alpha=0.25)
    # akın eden ronin'ler
    rng = R(3)
    n = 10 + int(prog(t, t1, t1 + 5) * 30)
    for i in range(n):
        side = -1 if i % 2 == 0 else 1
        sp = rng.uniform(0.5, 1.0)
        lane = rng.uniform(0, 1)
        ph = (t * 0.06 * sp + rng.random()) % 1
        x = 960 + side * (1100 - ph * 760)
        y = 860 + lane * 200
        s = 0.18 + lane * 0.16
        silhouette(ctx, x, y, s, col=(0.12, 0.1, 0.12), kind="kasa" if i % 3 else "samurai", walk=t * 6 + i,
                   spear=(i % 4 == 0), banner=C("#F1E8D8") if i % 7 == 0 else None)
    name_card(ctx, t, 0.6, "OSAKA KALESİ · 1614", "TOYOTOMİ HİDEYORİ", y=150, dur=t1 + 0.3)
    if t > t1:
        ka = ease(prog(t, sc.word(1, "yüz bin") - 0.3, sc.word(1, "yüz bin")))
        if ka > 0:
            panel(ctx, 660, 80, 600, 200, alpha=ka)
            counter_text(ctx, t, sc.word(1, "yüz bin") - 0.3, sc.word(1, "yüz bin") + 1.4, 0, 100000, 960, 160, 100,
                         suffix="")
            text(ctx, "KİŞİLİK ORDU · ÇOĞU RONİN", 960, 240, 32, F_UI, OUT, alpha=ka)
        ribbon(ctx, W / 2, 980, "SON ŞANS", 60, alpha=ease(prog(t, sc.word(1, "son şans") - 0.2, sc.word(1, "son şans") + 0.2)))


@scene
def osaka_battle(ctx, t, d, sc):
    t1 = sc.L(1)
    tf = sc.word(1, "düştü")
    sh = shake(t, 6 + (14 * (1 - prog(t, tf, tf + 0.8)) if t > tf else 0))
    with Cam(ctx, 1.05, sh[0], sh[1]):
        sky(ctx, C("#2A0E12"), C("#E8503A"), mid=C("#8A1E1E"))
        castle(ctx, 1450 if t < t1 else 960, 820, s=0.55 if t < t1 else 0.8, dark=True)
        if t > t1:
            for i, (x, y) in enumerate(((800, 380), (1100, 300), (960, 520), (700, 640), (1200, 600))):
                fire(ctx, x, y, 0.9, t, seed=i)
            smoke(ctx, t, 960, 300, 2.0, col=(0.15, 0.1, 0.1), alpha=0.6, seed=2)
        for i in range(3):
            smoke(ctx, t + i * 2, 300 + i * 600, 760, 1.4, col=(0.18, 0.12, 0.12), alpha=0.5, seed=i + 3)
        ground(ctx, 820, C("#3A2420"))
        embers(ctx, t, n=70)
        if t < t1:
            # Tokugawa hattı
            for i in range(9):
                silhouette(ctx, 1150 + i * 95, 1000 + (i % 2) * 30, 0.42, col=(0.1, 0.08, 0.1), kind="kabuto",
                           spear=True, banner=C("#F1E8D8") if i % 3 == 0 else None)
            # Sanada hücumu
            k = prog(t, 0.2, t1)
            x = lerp(200, 900, ease(k))
            for i in range(4):
                silhouette(ctx, x - 260 - i * 140, 1010 + (i % 2) * 25, 0.45, col=(0.5, 0.06, 0.08), kind="kabuto",
                           walk=t * 9 + i, spear=True, banner=C("#A3191F") if i % 2 == 0 else None)
            draw_char(ctx, x, 1040, SANADA, t, s=1.15, pose="side_hold", prop="spear", walk=t * 9, expr="angry",
                      gaze=(1, 0), seed=6)
    if t < t1:
        name_card(ctx, t, 0.6, "SANADA YUKİMURA", "KIZIL ZIRHLI KOMUTAN", y=150, dur=t1)
        label(ctx, 1500, 400, "IEYASU'NUN KARARGÂHI", 36, scale=pop(t, sc.word(0, "karargâhına")), bg=C("#FFF4D6"))
    else:
        big_number(ctx, "1615", W / 2, 180, 150, alpha=ease(prog(t, sc.word(1, "1615") - 0.2, sc.word(1, "1615") + 0.2)))
        ribbon(ctx, W / 2, 330, "OSAKA DÜŞTÜ", 56, alpha=ease(prog(t, tf - 0.2, tf + 0.2)))


# =========================================================================== BÖLÜM 7
def _spring(c):
    sky(c, C("#BFE0F0"), C("#FBEFE0"))
    cloud(c, 1000, 160, 600, 54, (1, 1, 1), 0.9)
    fuji(c, 1300, 740, 1000, 420, col=C("#8AA4C0"))
    mountains(c, 760, 110, C("#9ABF7A"), seed=14, n=7)
    ground(c, 820, C("#A9C47A"))
    sakura(c, 360, 900, 1.25, seed=2)
    sakura(c, 1700, 880, 0.9, seed=5)


@scene
def peace(ctx, t, d, sc):
    t1 = sc.L(1)
    paint_layer(ctx, "spring", _spring)
    # kılıç standı (tozlanmış)
    ctx.save()
    ctx.translate(1240, 1000)
    rrect(ctx, -120, -20, 240, 30, 6)
    fs(ctx, C("#2A1A14"), OUT, 5)
    for sx in (-80, 80):
        rrect(ctx, sx - 10, -150, 20, 140, 4)
        fs(ctx, C("#2A1A14"), OUT, 4)
    rrect(ctx, -160, -140, 320, 18, 9)
    fs(ctx, C("#1E1716"), OUT, 4)
    rrect(ctx, -200, -142, 60, 22, 8)
    fs(ctx, C("#2A2A35"), OUT, 4)
    # örümcek ağı
    if t > sc.word(0, "işsizlik") - 0.5:
        a = ease(prog(t, sc.word(0, "işsizlik") - 0.5, sc.word(0, "işsizlik") + 0.5))
        for k in range(5):
            ang = math.radians(200 + k * 18)
            line(ctx, 80, -150, 80 + math.cos(ang) * 110, -150 + math.sin(ang) * -110, (1, 1, 1, 0.7 * a), 2)
        for r in (40, 70, 100):
            ctx.arc(80, -150, r, math.radians(200), math.radians(290))
            set_c(ctx, (1, 1, 1, 0.6 * a))
            ctx.set_line_width(2)
            ctx.stroke()
    ctx.restore()
    draw_char(ctx, 640, 1030, RONIN, t, s=1.15, pose="think", expr="sad", gaze=(0.6, -0.2), seed=1)
    petals(ctx, t, n=45)
    caption(ctx, "200+ YIL BARIŞ", t, sc.word(0, "barış") - 0.2, y=160, size=56, dur=t1 - sc.word(0, "barış") + 0.2)
    if t > t1:
        bubble(ctx, 960, 260, 1060, 120, "KILIÇ USTALIĞINA KİMİN İHTİYACI VAR?", 44,
               a=ease(prog(t, t1, t1 + 0.4)), tail=(-4, 1))


def _plot_room(c):
    c.set_source_rgb(*C("#140E0C"))
    c.paint()
    shoji_wall(c, 100, 120, 1720, 560, lit=False, wood=C("#2A1E16"))
    c.rectangle(0, 0, W, H)
    set_c(c, (0.05, 0.03, 0.03, 0.6))
    c.fill()
    tatami(c, 700, H, col=C("#6A5A3A"))


@scene
def keian_plot(ctx, t, d, sc):
    t1, t2 = sc.L(1), sc.L(2)
    if t < t2:
        paint_layer(ctx, "plot_room", _plot_room)
        # nöbetçi gölgeleri (ihanet)
        if t > t1:
            a = ease(prog(t, t1, t1 + 0.6))
            ctx.save()
            ctx.rectangle(100, 120, 1720, 560)
            ctx.clip()
            ctx.push_group()
            for i in range(4):
                silhouette(ctx, 400 + i * 380, 760, 0.95, col=(0.02, 0.02, 0.03), kind="samurai", spear=True)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(0.6 * a)
            ctx.restore()
        candle(ctx, 960, 900, t, 1.5)
        for i, (x, sp, ex) in enumerate(((560, YUI, "determined"), (1360, RONIN, "angry"),
                                         (300, dict(RONIN, robe=C("#4A3A5A")), "determined"),
                                         (1620, dict(RONIN, robe=C("#5A4A3A")), "angry"))):
            draw_char(ctx, x, 1030, sp, t, s=1.0 if i < 2 else 0.85, pose="fan" if i == 0 else "cross",
                      prop="fan" if i == 0 else None, expr=("surprised" if t > t1 + 0.4 else ex),
                      gaze=((960 - x) / 800, 0.4), seed=40 + i, face=1 if x < 960 else -1)
        _low_table(ctx, 960, 980, 700, col=C("#3A2418"))
        rrect(ctx, 760, 930, 400, 50, 4)
        fs(ctx, C("#E9DCB8"), OUT, 4)
        name_card(ctx, t, 0.5, "1651 · KEİAN OLAYI", None, y=130, dur=sc.word(0, "Yui") - 0.2)
        name_card(ctx, t, sc.word(0, "Yui"), "YUI SHOSETSU", "ASKERİ STRATEJİ HOCASI", y=150, dur=t1 - sc.word(0, "Yui"))
        stamp(ctx, t, sc.word(1, "ihanet"), "İHANET!", 960, 400, 110)
    else:
        parchment(ctx, seed=31)
        k = max(0.02, pop(t, t2 + 0.2))
        ctx.save()
        ctx.translate(620, 540)
        ctx.scale(k, k)
        scroll_paper(ctx, -260, -330, 520, 660)
        kanji(ctx, "末期養子", 0, -60, 100)
        text(ctx, "EVLAT EDİNME İZNİ", 0, 150, 40, F_UI, OUT)
        ctx.restore()
        stamp(ctx, t, sc.word(2, "evlat"), "ONAY", 760, 760, 70)
        draw_char(ctx, 1320, 1010, DAIMYO, t, s=1.0, pose="rest", expr="happy", gaze=(0.5, 0.3), seed=3)
        kc = pop(t, sc.word(2, "evlat") + 0.4)
        if kc > 0.01:
            draw_char(ctx, 1600, 1010, dict(CHILD, robe=C("#3E5A7A")), t, s=0.65 * kc, pose="wave", expr="happy",
                      gaze=(-0.6, 0), seed=9)
        label(ctx, 1460, 400, "TOPRAKLAR KORUNDU", 40, scale=pop(t, sc.word(2, "toprakları")), bg=C("#DFF2D0"))
        label(ctx, 1460, 520, "RONİN OLMAYACAKLAR", 40, scale=pop(t, sc.word(2, "olmayacaktı") - 0.6), bg=C("#DFF2D0"))


@scene
def fate(ctx, t, d, sc):
    t1, t2 = sc.L(1), sc.L(2)
    parchment(ctx, seed=41)
    if t < t2:
        ribbon(ctx, W / 2, 90, "RONİNİN KADERİ", 52, alpha=ease(prog(t, 0.2, 0.6)))
        cards = [(sc.word(0, "Çok az"), "YENİ EFENDİ", "NADİR", RONIN, DAIMYO),
                 (sc.word(1, "köylü"), "KÖYLÜ · ZANAATKÂR · TÜCCAR", None, PEASANT, MERCHANT),
                 (sc.word(1, "rahip"), "RAHİP", None, MONK, None),
                 (sc.word(1, "yoksulluk"), "YOKSULLUK", None, RONIN, None)]
        for i, (tt, title, badge, a, b) in enumerate(cards):
            k = pop(t, tt)
            if k <= 0.01:
                continue
            cx = 520 + (i % 2) * 880
            cy = 340 + (i // 2) * 410
            ctx.save()
            ctx.translate(cx, cy)
            ctx.scale(k, k)
            panel(ctx, -400, -170, 800, 360, fill=[C("#FFF4D6"), C("#EEF4DC"), C("#E8EEF4"), C("#E8E0D8")][i])
            ctx.save()
            rrect(ctx, -400, -170, 800, 360, 22)
            ctx.clip()
            if b is not None:
                draw_char(ctx, -150, 190, a, t, s=0.58, pose="bow" if i == 0 else "rest", expr="happy",
                          tilt=10 if i == 0 else 0, gaze=(0.6, 0), seed=50 + i)
                draw_char(ctx, 150, 190, b, t, s=0.58, pose="fan" if i == 0 else "hold",
                          prop="fan" if i == 0 else "abacus", expr="happy", gaze=(-0.6, 0), seed=60 + i)
            elif i == 2:
                draw_char(ctx, 0, 190, a, t, s=0.58, pose="side_hold", prop="staff", expr="closed", seed=70)
            else:
                draw_char(ctx, 0, 190, a, t, s=0.58, pose="sad", expr="sad", gaze=(0, 0.6), seed=71)
                rain(ctx, t, n=40, alpha=0.35)
            ctx.restore()
            label(ctx, 0, -130, title, 34)
            if badge:
                stamp(ctx, t, tt + 0.6, badge, 290, -60, 40, ang=12)
            ctx.restore()
    else:
        lt = t - t2
        ribbon(ctx, W / 2, 120, "15 ŞOGUN · 1603 – 1867", 52, alpha=ease(prog(t, t2, t2 + 0.4)))
        line(ctx, 140, 712, 140 + 1640 * ease_out(prog(t, t2, t2 + 2.0)), 700, OUT, 10)
        for i in range(15):
            tt = t2 + 0.3 + i * 0.22
            k = pop(t, tt)
            if k <= 0.01:
                continue
            x = 190 + i * 110
            ctx.save()
            ctx.translate(x, 690)
            ctx.scale(k, k)
            draw_char(ctx, 0, 0, dict(SHOGUN, robe=[C("#4B2C6E"), C("#2E4A6E"), C("#6E2C3A")][i % 3]), t, s=0.4,
                      shadow=False, expr="neutral", seed=80 + i)
            ctx.restore()
            text(ctx, str(i + 1), x, 760, 34, F_NUM, C("#FFF4D6"), outline=OUT, ow=3, alpha=clamp(k))
        big_number(ctx, "1603", 190, 860, 70, alpha=ease(prog(t, t2 + 0.3, t2 + 0.6)))
        big_number(ctx, "1867", 1730, 860, 70, alpha=ease(prog(t, t2 + 3.4, t2 + 3.8)))


# =========================================================================== BÖLÜM 8
def _pine_corridor(c):
    c.set_source_rgb(*C("#2A1E16"))
    c.paint()
    # perspektif koridor: solda altın çam panelleri
    vx, vy = 1500, 420
    for i in range(6):
        x0 = i * 300
        x1 = x0 + 300
        y0t = lerp(60, vy - 120, x0 / vx)
        y0b = lerp(900, vy + 140, x0 / vx)
        y1t = lerp(60, vy - 120, x1 / vx)
        y1b = lerp(900, vy + 140, x1 / vx)
        if x0 > vx:
            break
        poly(c, [(x0, y0t), (x1, y1t), (x1, y1b), (x0, y0b)])
        fs(c, lin(x0, 0, x1, 0, [(0, C("#F2D27A")), (1, C("#C99A2E"))]), OUT, 5)
        c.save()
        poly(c, [(x0, y0t), (x1, y1t), (x1, y1b), (x0, y0b)])
        c.clip()
        pine(c, x0 + 150, y0b + 30, s=(y0b - y0t) / 520, col=C("#3E6B45"), seed=i)
        c.restore()
    poly(c, [(0, 900), (W, 900), (W, H), (0, H)])
    fs(c, lin(0, 900, 0, H, [(0, C("#8A6A3A")), (1, C("#5A4020"))]), None)
    poly(c, [(0, 900), (vx, vy + 140), (W, vy + 140), (W, 900)])
    fs(c, C("#7A5A32"), None)
    for k in range(8):
        y = lerp(vy + 140, H, (k / 8) ** 1.6)
        line(c, 0, y, W, y, C("#5A3E20"), 3)
    c.rectangle(vx, 0, W - vx, vy + 140)
    fs(c, C("#3A2A1E"), None)


@scene
def ako_incident(ctx, t, d, sc):
    t1 = sc.L(1)
    tk = sc.word(0, "kılıç çekti")
    if t < t1:
        sh = shake(t, 12 * (1 - prog(t, tk, tk + 0.5))) if t > tk else (0, 0)
        with Cam(ctx, 1.02 + 0.04 * t / t1, sh[0], sh[1]):
            paint_layer(ctx, "pine_corridor", _pine_corridor)
            draw_char(ctx, 1320, 1010, KIRA, t, s=1.15, pose="shrug" if t > tk else "fan",
                      prop=None if t > tk else "fan", expr="surprised" if t > tk else "smirk", gaze=(-0.8, 0), seed=2,
                      face=-1)
            draw_char(ctx, 640 if t < tk else 760, 1010, ASANO, t, s=1.15,
                      pose="raise" if t > tk else "cross", prop="katana" if t > tk else None, prop_ang=-100,
                      expr="angry", gaze=(0.8, 0), seed=3)
        fade(ctx, (1 - prog(t, tk, tk + 0.3)) * 0.8 if t > tk else 0, (1, 1, 1))
        label(ctx, 640, 420, "ASANO", 50, scale=pop(t, sc.word(0, "Asano")))
        label(ctx, 1320, 330, "KİRA", 50, scale=pop(t, sc.word(0, "Kira")))
        name_card(ctx, t, 0.5, "1701 · EDO KALESİ", "ÇAM KORİDORU", y=150, dur=sc.word(0, "Asano"))
    else:
        lt = t - t1
        paint_layer(ctx, "ako_bg", lambda c: sea_pattern(c, 0, 0, W, H, col=C("#1A1418"), line_c=C("#2A2228")))
        petals(ctx, t, n=50, col=C("#F4F0F0"), speed=50, wind=30)
        stamp(ctx, t, t1 + 0.1, "SARAYDA KILIÇ = YASAK", 960, 360, 70)
        k = ease(prog(t, sc.word(1, "seppuku") - 0.3, sc.word(1, "seppuku") + 0.3))
        text(ctx, "SEPPUKU", 960, 640, 110, F_UI, C("#FFF4D6"), outline=OUT, ow=5, alpha=k)
        text(ctx, "切腹", 960, 790, 90, F_JP, C("#C8202A"), alpha=k)
        label(ctx, 960, 920, "ONURLU ÖLÜM CEZASI", 36, scale=pop(t, sc.word(1, "onurlu")), bg=C("#FFF4D6"))


def _kyoto_night(c):
    sky(c, C("#101828"), C("#2A3048"))
    for i in range(5):
        house(c, -60 + i * 420, 860, 400, 260, roof_col=C("#1E2230"), wall=C("#5A5048"), wood=C("#2A221E"),
              lit=True, noren=C("#7A2A2A"))
    ground(c, 860, C("#2A2826"))


@scene
def waiting(ctx, t, d, sc):
    t1 = sc.L(1)
    paint_layer(ctx, "kyoto", _kyoto_night)
    for x in (300, 1100, 1700):
        glow(ctx, x, 620, 140, C("#FFB347"), 0.3)
    if t < t1:
        rows = 0
        for i in range(7):
            x = 260 + i * 230
            draw_char(ctx, x, 1010 + (i % 2) * 20, RONIN47 if i != 3 else dict(RONIN47, hat="hachimaki"), t, s=0.72,
                      pose="raise" if t > sc.word(0, "yemin") else "rest", prop="katana" if t > sc.word(0, "yemin") else None,
                      prop_ang=-95, expr="determined", gaze=(0, 0.3), seed=90 + i)
        ribbon(ctx, W / 2, 160, "47 RONİN", 60, alpha=ease(prog(t, sc.word(0, "kırk yedi") - 0.2, sc.word(0, "kırk yedi") + 0.2)))
        label(ctx, W / 2, 300, "İNTİKAM YEMİNİ", 42, scale=pop(t, sc.word(0, "yemin")), bg=C("#FFF4D6"))
    else:
        lt = t - t1
        drunk = t > sc.word(1, "sarhoş") - 0.3
        wob = math.sin(lt * 3) * 10 if drunk else 0
        draw_char(ctx, 640, 1010, dict(RONIN, robe=C("#6A4A5A")), t, s=1.15, pose="carry" if drunk else "rest",
                  prop="sake" if drunk else None, expr="happy" if drunk else "neutral", tilt=wob, gaze=(0.3, 0), seed=1)
        if t > sc.word(1, "ailesinden") - 0.3:
            k = ease(prog(t, sc.word(1, "ailesinden") - 0.3, d))
            draw_char(ctx, 1500, 1010, WOMAN, t, s=0.95, pose="sad", expr="sad", gaze=(-0.8, 0), seed=3)
            draw_char(ctx, 1700, 1010, CHILD, t, s=0.65, pose="sad", expr="sad", gaze=(-0.8, 0), seed=4)
            draw_char(ctx, lerp(1250, 1080, k), 1010, RONIN47, t, s=1.0, walk=lt * 5, expr="sad", gaze=(-0.6, 0),
                      seed=5, face=-1)
        # takvim
        years = ["1701", "1702", "1703"]
        yi = min(2, int(prog(t, t1, t1 + 3.0) * 3))
        ctx.save()
        ctx.translate(1600, 300)
        rrect(ctx, -130, -150, 260, 300, 14)
        fs(ctx, C("#FFF4D6"), OUT, 6)
        rrect(ctx, -130, -150, 260, 70, 14)
        fs(ctx, C("#C8202A"), OUT, 6)
        text(ctx, "TAKVİM", 0, -114, 34, F_UI, (1, 1, 1))
        big_number(ctx, years[yi], 0, 30, 90)
        ctx.restore()
        caption(ctx, "~2 YIL BEKLEYİŞ", t, t1 + 0.3, y=150, size=48)
        if drunk:
            bubble(ctx, 640, 380, 320, 90, "Hık!..", 44, a=ease(prog(t, sc.word(1, "sarhoş"), sc.word(1, "sarhoş") + 0.3)),
                   tail=(0, 1))
    rain(ctx, t, n=110, alpha=0.3)


def _snow_gate(c):
    sky(c, C("#0C1426"), C("#2E3A5A"))
    # konak duvarı
    c.rectangle(0, 520, W, 340)
    fs(c, lin(0, 520, 0, 860, [(0, C("#C9C4BC")), (1, C("#8A8680"))]), OUT, 6)
    roof(c, -40, 520, W + 80, 60, C("#2A2E3E"), over=40, curve=20)
    # kapı
    c.rectangle(720, 440, 480, 420)
    fs(c, C("#4A3426"), OUT, 6)
    line(c, 960, 440, 960, 860, OUT, 6)
    for k in range(4):
        for sx in (720, 960):
            c.arc(sx + 60 + k * 50, 600, 8, 0, 6.3)
            fs(c, C("#C9A24A"), OUT, 2)
    roof(c, 680, 440, 560, 110, C("#2A2E3E"), over=60, curve=30)
    ground(c, 860, C("#DDE4EE"))


@scene
def snow_raid(ctx, t, d, sc):
    t1 = sc.L(1)
    with Cam(ctx, 1.0 + 0.04 * t / d):
        paint_layer(ctx, "snow_gate", _snow_gate)
        # çatılardaki kar
        ctx.rectangle(0, 500, W, 16)
        set_c(ctx, (0.95, 0.97, 1, 0.9))
        ctx.fill()
        snow(ctx, t, n=90, speed=60, big=0.8, alpha=0.7)
        if t < t1:
            k = prog(t, 0.3, t1)
            for row in range(2):
                for i in range(5):
                    x = lerp(-900, 380, ease(k)) + i * 210 - row * 105
                    y = 1000 + row * 50
                    draw_char(ctx, x, y, RONIN47, t, s=0.6 + row * 0.08, walk=t * 6 + i, prop="spear" if i % 2 else None,
                              pose="side_hold" if i % 2 else "rest", expr="determined", gaze=(1, 0), seed=100 + i + row * 7)
        else:
            for i in range(7):
                x = 300 + i * 220
                draw_char(ctx, x, 1010, RONIN47, t, s=0.72, pose="bow", tilt=12 * ease(prog(t, t1 + 0.3, t1 + 0.9)),
                          expr="closed", seed=120 + i)
        snow(ctx, t + 10, n=70, speed=110, big=1.4, alpha=0.9, seed=9)
    big_number(ctx, "1703", W / 2, 170, 140, alpha=ease(prog(t, sc.word(0, "1703") - 0.2, sc.word(0, "1703") + 0.2)) * (1 - ease(prog(t, t1 - 0.4, t1))))
    if t > t1:
        caption(ctx, "TESLİM OLDULAR", t, t1 + 0.2, y=160, size=50, dur=sc.word(1, "Şogunluk") - t1)
        label(ctx, W / 2, 300, "46 RONİN'E SEPPUKU CEZASI", 44, scale=pop(t, sc.word(1, "kırk altı")), bg=C("#FFF4D6"))


def _temple(c):
    sky(c, C("#CFE4F0"), C("#FBF0DC"))
    mountains(c, 640, 120, C("#9AB49A"), seed=21, n=7)
    for i in range(6):
        pine(c, 100 + i * 340, 700, 0.8, seed=i, col=C("#3E6A4A"))
    # tapınak kapısı
    c.rectangle(760, 300, 400, 360)
    fs(c, C("#7A2E22"), OUT, 6)
    c.rectangle(860, 420, 200, 240)
    fs(c, C("#2A1E16"), OUT, 5)
    roof(c, 700, 300, 520, 120, C("#3A3E46"), over=70, curve=40)
    ground(c, 660, C("#C9BC9A"))
    poly(c, [(820, 660), (1100, 660), (1500, H), (420, H)])
    fs(c, C("#E2D6B8"), OUT, 4)


@scene
def sengakuji(ctx, t, d, sc):
    with Cam(ctx, 1.0 + 0.05 * t / d):
        paint_layer(ctx, "temple", _temple)
        for row in range(3):
            for i in range(8):
                for side in (-1, 1):
                    x = 960 + side * (260 + i * 90 + row * 40)
                    y = 760 + row * 110
                    if 0 < x < W:
                        gravestone(ctx, x, y, 0.55 + row * 0.15, seed=i)
        for x in (700, 1220):
            incense(ctx, x, 1040, t, 1.3)
        draw_char(ctx, 960, 1010, WOMAN, t, s=0.9, pose="front", expr="closed", seed=3)
        draw_char(ctx, 1110, 1015, CHILD, t, s=0.6, pose="front", expr="closed", seed=4)
    petals(ctx, t, n=25)
    name_card(ctx, t, 0.5, "SENGAKUJİ TAPINAĞI", "TOKYO", y=150)


# =========================================================================== KAPANIŞ
@scene
def outro(ctx, t, d, sc):
    t1, t2 = sc.L(1), sc.L(2)
    sky(ctx, C("#3A2A5A"), C("#F2A24A"), mid=C("#C8604A"))
    sun(ctx, 1300, 680, 170, C("#F8C46A"), glow_c=C("#FFC87A"), glow_r=600)
    mountains(ctx, 760, 150, C("#4A2E4A"), seed=31, n=7)
    poly(ctx, [(-50, H + 10), (-50, 860), (500, 800), (1100, 830), (W + 50, 900), (W + 50, H + 10)])
    fs(ctx, lin(0, 800, 0, H, [(0, C("#3A2030")), (1, C("#1A1018"))]), None)
    sakura(ctx, 260, 880, 1.1, seed=7, bloom=C("#E89AB0"))
    petals(ctx, t, n=40, col=C("#F7C0D0"))
    if t < t2:
        x = lerp(700, 1000, prog(t, 0, t2))
        draw_char(ctx, x, 990, RONIN_KASA, t, s=1.1, walk=t * 5, expr="determined", gaze=(0.8, 0), seed=1)
    else:
        draw_char(ctx, 1000, 990, RONIN_KASA, t, s=1.1, pose="wave", expr="happy", gaze=(0, 0.2), seed=1)
    if t < t1:
        ka = ease(prog(t, sc.word(0, "özgürlük") - 0.3, sc.word(0, "özgürlük")))
        if ka > 0:
            ctx.save()
            ctx.translate(960, 300)
            tilt = math.sin(t * 1.5) * 0.06
            line(ctx, 0, -40, 0, 180, OUT, 10)
            ctx.rotate(tilt)
            line(ctx, -360, 0, 360, 0, OUT, 12)
            line(ctx, -360, 0, 360, 0, C("#C9A24A"), 6)
            ctx.restore()
            label(ctx, 960 - 360, 330 - math.sin(t * 1.5) * 20, "ÖZGÜRLÜK", 44, alpha=ka, bg=C("#DFF2D0"))
            label(ctx, 960 + 360, 330 + math.sin(t * 1.5) * 20, "YOKSULLUK", 44, alpha=ease(prog(t, sc.word(0, "yoksulluk") - 0.3, sc.word(0, "yoksulluk"))),
                  bg=C("#F6D0C8"))
    elif t < t2:
        k = pop(t, t1 + 0.2)
        if k > 0.01:
            ctx.save()
            ctx.translate(1560, 990)
            ctx.scale(k, k)
            line(ctx, 0, 0, 0, -380, OUT, 16)
            line(ctx, 0, 0, 0, -380, C("#7A5A3A"), 9)
            for j, (txt, sgn, y) in enumerate((("YENİ HAYAT", -1, -330), ("YOLLAR", 1, -230))):
                ctx.save()
                ctx.translate(0, y)
                pts = [(0, -40), (sgn * 230, -40), (sgn * 280, 0), (sgn * 230, 40), (0, 40)]
                poly(ctx, pts)
                fs(ctx, C("#F6EBD2"), OUT, 5)
                text(ctx, txt, sgn * 130, 0, 36, F_UI, OUT)
                ctx.restore()
            ctx.restore()
        bubble(ctx, 600, 240, 520, 110, "YORUMLARDA YAZ!", 50, a=ease(prog(t, sc.word(1, "Yorumlarda") - 0.2, sc.word(1, "Yorumlarda") + 0.2)),
               fill=C("#FFF4D6"))
    else:
        lt = t - t2
        k = max(0.02, pop(t, t2 + 0.2))
        ctx.save()
        ctx.translate(560, 320)
        ctx.scale(k, k)
        # beğen
        ctx.arc(-200, 0, 80, 0, 6.3)
        fs(ctx, (1, 1, 1), OUT, 6)
        rrect(ctx, -236, -10, 26, 56, 6)
        fs(ctx, C("#3A7AE8") if lt > 1.2 else (1, 1, 1), OUT, 4)
        ctx.move_to(-206, 46)
        ctx.line_to(-150, 46)
        ctx.line_to(-142, -4)
        ctx.line_to(-180, -4)
        ctx.line_to(-176, -44)
        ctx.line_to(-196, -44)
        ctx.line_to(-206, -8)
        ctx.close_path()
        fs(ctx, C("#3A7AE8") if lt > 1.2 else (1, 1, 1), OUT, 4)
        # abone ol
        clicked = lt > sc.word(2, "abone") - t2 + 0.4
        rrect(ctx, -60, -70, 460, 140, 30)
        fs(ctx, C("#8A8A8A") if clicked else C("#E62E2E"), OUT, 6)
        text(ctx, "ABONE OLUNDU" if clicked else "ABONE OL", 170, 2, 52 if not clicked else 42, F_UI, (1, 1, 1))
        ctx.restore()
        # imleç
        tc = sc.word(2, "abone") + 0.1
        if t > tc - 0.8:
            kk = ease_out(prog(t, tc - 0.8, tc))
            hx, hy = lerp(900, 760, kk), lerp(620, 350, kk)
            if 0 < t - tc < 0.15:
                hx += 4
            poly(ctx, [(hx, hy), (hx + 10, hy + 60), (hx + 24, hy + 44), (hx + 46, hy + 70), (hx + 56, hy + 60),
                       (hx + 34, hy + 36), (hx + 54, hy + 30)])
            fs(ctx, (1, 1, 1), OUT, 4)


@scene
def endcard(ctx, t, d, sc):
    paint_layer(ctx, "end_bg", lambda c: sea_pattern(c, 0, 0, W, H, col=C("#120C08"), line_c=C("#22180F")))
    rays(ctx, W / 2, 420, t, col=(1, 0.8, 0.4), a=0.15)
    k = max(0.02, pop(t, 0.2, 0.6))
    ctx.save()
    ctx.translate(W / 2, 400)
    ctx.scale(k * 1.4, k * 1.4)
    hourglass_logo(ctx, 0, 0, 1.0, t)
    ctx.restore()
    g = lin(0, 600, 0, 720, [(0, C("#FFE9A0")), (0.5, C("#E2B54A")), (1, C("#9A6A20"))])
    text(ctx, "ZAMAN KIRIĞI", W / 2, 680, 130, F_UI, g, outline=C("#2A1A0A"), ow=6, alpha=ease(prog(t, 0.6, 1.1)),
         shadow=(0, 0, 0, 0.6), sdy=8, spacing=8)
    text(ctx, "İZLEDİĞİN İÇİN TEŞEKKÜRLER", W / 2, 820, 46, F_UI, C("#E9DCC0"), alpha=ease(prog(t, 1.2, 1.7)),
         spacing=4)
    fade(ctx, ease(prog(t, d - 1.2, d)))
