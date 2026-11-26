# -*- coding: utf-8 -*-
"""Zaman çizelgesine göre kareleri çizer ve ffmpeg ile videoya kodlar.

Kullanım:
  python src/render.py                 # tüm video (paralel)
  python src/render.py --stills        # her satırın ortasından kontrol kareleri
  python src/render.py --at 12.5 40    # belirli saniyelerden PNG
"""
import json
import math
import os
import subprocess
import sys
import time
from multiprocessing import Process

import cairo

sys.path.insert(0, os.path.dirname(__file__))
from core import SafeContext, W, H, FPS, overlays, ink_wipe, fade, prog, ease, set_c, C, R, lerp, ease_in, ease_out  # noqa
from scene_util import SCENES as FUNCS, Info  # noqa
import scenes1  # noqa: F401  (sahneleri kaydeder)
import scenes2  # noqa: F401
from script import SCENES as SCRIPT  # noqa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
TRANS_IN = 0.42
TRANS_OUT = 0.28

# Varsayılan: ana video. Reels gibi başka çıktılar bu ayarları değiştirir.
CFG = dict(timeline=os.path.join(BUILD, "timeline.json"), script=SCRIPT, post=None, fade_in=True,
           chunk_dir=os.path.join(BUILD, "chunks"), out=os.path.join(BUILD, "video_noaudio.mp4"))


def load_timeline():
    with open(CFG["timeline"], encoding="utf-8") as f:
        tl = json.load(f)
    by_id = {s["id"]: s for s in CFG["script"]}
    infos = []
    for e in tl["scenes"]:
        info = Info(e, e["start"])
        info.chapter = by_id[e["id"]].get("chapter")
        info.vis = e["vis"]
        infos.append(info)
    return tl["total"], infos


def ink_cover(ctx, k, seed=0, color=C("#14100C")):
    if k <= 0:
        return
    rng = R(seed)
    x_edge = lerp(-300, W + 260, ease_in(k) * 0.5 + ease_out(k) * 0.5)
    ctx.save()
    ctx.move_to(-400, -50)
    ctx.line_to(x_edge - 120, -50)
    n = 14
    for i in range(n + 1):
        y = -50 + (H + 100) * i / n
        ctx.line_to(x_edge + rng.uniform(-60, 60) - (i % 2) * 40, y)
    ctx.line_to(-400, H + 50)
    ctx.close_path()
    set_c(ctx, color)
    ctx.fill()
    ctx.restore()


def draw_frame(ctx, tg, total, infos):
    # sahneyi bul
    idx = 0
    for i, inf in enumerate(infos):
        if inf.start <= tg:
            idx = i
    inf = infos[idx]
    tl = tg - inf.start
    ctx.save()
    ctx.set_source_rgb(0, 0, 0)
    ctx.paint()
    try:
        FUNCS[inf.vis](ctx, tl, inf.dur, inf)
    except Exception as ex:  # hata olursa render durmasın, ama raporla
        import traceback
        traceback.print_exc()
        raise ex
    ctx.restore()
    overlays(ctx, tg, vignette=0.9 if inf.vis not in ("chapter", "endcard") else 0.5)
    # geçişler
    if idx > 0 and tl < TRANS_IN:
        ink_wipe(ctx, prog(tl, 0, TRANS_IN), seed=idx)
    if idx < len(infos) - 1 and tl > inf.dur - TRANS_OUT:
        ink_cover(ctx, prog(tl, inf.dur - TRANS_OUT, inf.dur), seed=idx + 100)
    if CFG["post"] is not None:
        CFG["post"](ctx, tg, infos, idx)
    if CFG["fade_in"] and tg < 1.2:
        fade(ctx, 1 - ease(prog(tg, 0.0, 1.2)))


def new_surface():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    return s, SafeContext(s)


def render_chunk(k, f0, f1, out_path, total, infos):
    s, ctx = new_surface()
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
           "-threads", "2", out_path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(f0, f1):
        tg = f / FPS
        draw_frame(ctx, tg, total, infos)
        s.flush()
        p.stdin.write(bytes(s.get_data()))
        if (f - f0) % 300 == 0:
            el = time.time() - t0
            done = f - f0 + 1
            eta = el / done * (f1 - f)
            print(f"[parça {k}] {done}/{f1 - f0} kare, kalan ~{eta/60:.1f} dk", flush=True)
    p.stdin.close()
    p.wait()


def render_all(workers=4):
    total, infos = load_timeline()
    nframes = int(math.ceil(total * FPS))
    os.makedirs(CFG["chunk_dir"], exist_ok=True)
    bounds = [round(nframes * i / workers) for i in range(workers + 1)]
    procs = []
    paths = []
    for k in range(workers):
        path = os.path.join(CFG["chunk_dir"], f"part{k}.mp4")
        paths.append(path)
        pr = Process(target=render_chunk, args=(k, bounds[k], bounds[k + 1], path, total, infos))
        pr.start()
        procs.append(pr)
    failed = False
    for pr in procs:
        pr.join()
        failed = failed or pr.exitcode != 0
    if failed:
        raise SystemExit("render hatası")
    lst = os.path.join(CFG["chunk_dir"], "list.txt")
    with open(lst, "w") as f:
        for p in paths:
            f.write(f"file '{p}'\n")
    out = CFG["out"]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out],
                   check=True)
    print("Görüntü hazır:", out)
    return out


def stills(times=None, prefix="still"):
    total, infos = load_timeline()
    os.makedirs(os.path.join(BUILD, "stills"), exist_ok=True)
    s, ctx = new_surface()
    if times is None:
        times = []
        for inf in infos:
            if inf.lines:
                for i, (st, du, _) in enumerate(inf.lines):
                    times.append((f"{inf.id}_{i}", inf.start + st + du * 0.75))
            else:
                times.append((inf.id, inf.start + inf.dur * 0.6))
    else:
        times = [(f"{prefix}_{t:07.2f}", t) for t in times]
    paths = []
    for name, tg in times:
        draw_frame(ctx, tg, total, infos)
        p = os.path.join(BUILD, "stills", f"{name}.png")
        s.write_to_png(p)
        paths.append(p)
    return paths


if __name__ == "__main__":
    if "--stills" in sys.argv:
        only = [a for a in sys.argv[2:] if not a.startswith("--")]
        total, infos = load_timeline()
        if only:
            ts = []
            for inf in infos:
                if inf.id in only:
                    if inf.lines:
                        for i, (st, du, _) in enumerate(inf.lines):
                            ts.append((f"{inf.id}_{i}", inf.start + st + du * 0.75))
                    else:
                        ts.append((inf.id, inf.start + inf.dur * 0.6))
            s, ctx = new_surface()
            os.makedirs(os.path.join(BUILD, "stills"), exist_ok=True)
            for name, tg in ts:
                draw_frame(ctx, tg, total, infos)
                s.write_to_png(os.path.join(BUILD, "stills", f"{name}.png"))
        else:
            stills()
    elif "--at" in sys.argv:
        ts = [float(a) for a in sys.argv[sys.argv.index("--at") + 1:]]
        print(stills(ts))
    else:
        w = int(os.environ.get("WORKERS", "4"))
        render_all(w)
