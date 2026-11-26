# -*- coding: utf-8 -*-
"""Küçük resim (thumbnail), altyazı (SRT) ve YouTube açıklaması üretir."""
import json
import math
import os
import sys

import cairo

sys.path.insert(0, os.path.dirname(__file__))
from core import (C, W, H, OUT, F_UI, big_number, ribbon, label, sky, overlays, set_c, text, rrect, fs)  # noqa
from chars import draw_char, RONIN, SHOGUN  # noqa
from bgs import castle, mountains, rain, hourglass_logo  # noqa
from scene_util import crack_pts, split_crack, clip_left, clip_right, rays, ground  # noqa
from script import SCENES as SCRIPT, TITLE  # noqa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
OUTDIR = os.path.join(ROOT, "output")


def thumbnail(path):
    tw, th = 1280, 720
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, tw, th)
    from core import SafeContext
    ctx = SafeContext(s)
    ctx.scale(tw / W, th / H)
    t = 2.0
    pts = crack_pts(1010, 930, seed=3)
    ctx.save()
    clip_left(ctx, pts)
    sky(ctx, C("#2E3A4C"), C("#7E8A98"))
    mountains(ctx, 760, 180, C("#465062"), seed=3, n=6, x1=1100)
    ground(ctx, 820, C("#4E5448"))
    rain(ctx, t, n=150, alpha=0.4)
    ctx.restore()
    ctx.save()
    clip_right(ctx, pts)
    sky(ctx, C("#FBDB6E"), C("#F29A40"))
    rays(ctx, 1500, 430, 0, a=0.45)
    castle(ctx, 1560, 820, s=0.62)
    ground(ctx, 820, C("#C99A58"))
    ctx.restore()
    split_crack(ctx, t, 1010, 930, glow_a=1.0, seed=3)
    draw_char(ctx, 470, 1120, RONIN, t, s=1.75, pose="sword_ready", prop="katana", prop_ang=-28,
              expr="determined", gaze=(0.7, -0.1), seed=1)
    draw_char(ctx, 1470, 1120, SHOGUN, t, s=1.75, pose="fan", prop="fan", expr="smirk", gaze=(-0.7, -0.1), seed=5)
    big_number(ctx, "1600", W / 2, 150, 230)
    ribbon(ctx, W / 2, 330, "RONİN OLSAYDIN?", 72, tilt=-2)
    label(ctx, 300, 420, "RONİN", 66, tilt=-5)
    label(ctx, 1660, 420, "ŞOGUN", 66, tilt=5)
    overlays(ctx, 0.0, vignette=0.8, grain=False)
    s.write_to_png(path)
    return path


def fmt_ts(sec):
    h = int(sec // 3600)
    m = int(sec % 3600 // 60)
    s = sec % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int((s - int(s)) * 1000):03d}"


def split_text(txt, maxlen=84):
    """Cümleleri ~2 satırlık parçalara böl."""
    import re
    sents = re.split(r"(?<=[.?!:])\s+", txt)
    chunks = []
    for s in sents:
        while len(s) > maxlen:
            cut = s.rfind(",", 0, maxlen)
            if cut < 30:
                cut = s.rfind(" ", 0, maxlen)
            chunks.append(s[: cut + 1].strip())
            s = s[cut + 1:].strip()
        if s:
            chunks.append(s)
    merged = []
    for c in chunks:
        if merged and (len(merged[-1]) < 22 or len(c) < 14) and len(merged[-1]) + len(c) + 1 <= maxlen:
            merged[-1] = merged[-1] + " " + c
        else:
            merged.append(c)
    return merged


def wrap2(s, width=42):
    if len(s) <= width:
        return s
    mid = len(s) // 2
    l = s.rfind(" ", 0, mid + 6)
    r = s.find(" ", mid - 6)
    cut = l if (l > 0 and (r < 0 or mid - l <= r - mid)) else r
    return s[:cut].strip() + "\n" + s[cut:].strip()


def srt(path):
    with open(os.path.join(BUILD, "timeline.json"), encoding="utf-8") as f:
        tl = json.load(f)
    idx = 1
    out = []
    for sc in tl["scenes"]:
        for ln in sc["lines"]:
            chunks = split_text(ln["text"])
            total_chars = sum(len(c) for c in chunks)
            t = ln["start"]
            for c in chunks:
                d = ln["dur"] * len(c) / total_chars
                out.append(f"{idx}\n{fmt_ts(t)} --> {fmt_ts(t + d - 0.05)}\n{wrap2(c)}\n")
                idx += 1
                t += d
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    return path


def tr_title(s):
    def low(w):
        return w.replace("I", "ı").replace("İ", "i").lower()
    out = []
    for i, w in enumerate(s.split()):
        lw = low(w)
        if i > 0 and lw in ("ve", "ile", "ya", "da", "de"):
            out.append(lw)
        else:
            out.append(w[0] + low(w[1:]))
    return " ".join(out)


def youtube_meta(path):
    with open(os.path.join(BUILD, "timeline.json"), encoding="utf-8") as f:
        tl = json.load(f)
    by_id = {s["id"]: s for s in SCRIPT}

    def ts(sec):
        sec = int(sec)
        return f"{sec // 60}:{sec % 60:02d}"

    chapters = ["0:00 Giriş: Sekigahara, 1600"]
    for sc in tl["scenes"]:
        ch = by_id[sc["id"]].get("chapter")
        if ch:
            chapters.append(f"{ts(sc['start'])} {tr_title(ch[0])}: {tr_title(ch[1])}")
    outro = next(s for s in tl["scenes"] if s["id"] == "outro")
    chapters.append(f"{ts(outro['start'])} Kapanış")
    desc = f"""{TITLE}

Yıl 1600. Sekigahara Savaşı bitti ve efendin her şeyini kaybetti. Artık bir samuray değil, bir roninsin: efendisi olmayan, "dalga gibi" sürüklenen bir savaşçı.

Bu videoda Samuray Japonya'sında bir ronin olarak ne yiyeceğini, nerede uyuyacağını, nasıl para kazanacağını ve bütün bunların Edo kalesindeki Şogun'un hayatıyla nasıl karşılaştırıldığını anlatıyoruz. Miyamoto Musashi'nin düellolarından Osaka Kuşatması'na ve efsanevi 47 Ronin hikâyesine kadar.

⏳ BÖLÜMLER
""" + "\n".join(chapters) + """

📚 Kısa notlar
• Ronin (浪人): "dalga adam"; efendisiz samuray.
• Samuray maaşları pirinçle, "koku" birimiyle ödenirdi (1 koku ≈ 150 kg pirinç).
• Sekigahara'dan sonra onlarca daimyo ailesinin toprakları alındı ya da küçültüldü.
• Musashi'nin Ganryujima düellosu (1612) ve "Beş Halka Kitabı" (Go Rin no Sho, 1645).
• Osaka Kuşatması (1614–1615), Keian Olayı (1651), 47 Ronin / Ako Olayı (1701–1703).

Sen olsaydın ne yapardın? Yorumlarda yaz! 👇
Abone olmayı ve bildirimleri açmayı unutma.

#ZamanKırığı #Samuray #Ronin #Japonya #Tarih #47Ronin #Musashi
"""
    tags = ("samuray, ronin, japonya tarihi, samuray japonyası, 47 ronin, miyamoto musashi, şogun, tokugawa, "
            "sekigahara, osaka kuşatması, edo dönemi, bushido, tarih, zaman kırığı, olsaydın, "
            "bir ronin olsaydın, japon tarihi, katana")
    with open(path, "w", encoding="utf-8") as f:
        f.write("BAŞLIK:\n" + TITLE + "\n\nAÇIKLAMA:\n" + desc + "\nETİKETLER:\n" + tags + "\n")
    return path


if __name__ == "__main__":
    os.makedirs(OUTDIR, exist_ok=True)
    print(thumbnail(os.path.join(OUTDIR, "kucuk_resim.png")))
    print(srt(os.path.join(OUTDIR, "altyazi_tr.srt")))
    print(youtube_meta(os.path.join(OUTDIR, "youtube_aciklama.txt")))
