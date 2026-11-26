# -*- coding: utf-8 -*-
"""Tek komutla videoyu baştan üretir.

    python build.py                  # her şey (ses + görüntü + birleştirme + ekstralar)
    python build.py --workers 8      # paralel render işçi sayısı
    python build.py --skip-render    # görüntüyü yeniden çizmeden sadece sesi/miksi güncelle

Çıktılar `output/` klasörüne yazılır.
"""
import glob
import os
import shutil
import subprocess
import sys
import tarfile
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "src"))

MODEL = os.path.join(ROOT, "models", "tr_TR-fahrettin-medium.onnx")
MODEL_URL = ("https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/"
             "vits-piper-tr_TR-fahrettin-medium.tar.bz2")
OUT = os.path.join(ROOT, "output")
FINAL = os.path.join(OUT, "samuray_japonyasinda_bir_ronin_olsaydin.mp4")


def ensure_fonts():
    dst = os.path.expanduser("~/.fonts")
    os.makedirs(dst, exist_ok=True)
    changed = False
    for f in glob.glob(os.path.join(ROOT, "assets", "fonts", "*.ttf")):
        target = os.path.join(dst, os.path.basename(f))
        if not os.path.exists(target):
            shutil.copy(f, target)
            changed = True
    if changed:
        subprocess.run(["fc-cache", "-f"], check=False)


def ensure_model():
    if os.path.exists(MODEL) and os.path.exists(MODEL + ".json"):
        return
    os.makedirs(os.path.dirname(MODEL), exist_ok=True)
    tmp = os.path.join(ROOT, "models", "voice.tar.bz2")
    print("Türkçe ses modeli indiriliyor (Piper / fahrettin)...")
    urllib.request.urlretrieve(MODEL_URL, tmp)
    with tarfile.open(tmp) as tf:
        for m in tf.getmembers():
            if m.name.endswith((".onnx", ".onnx.json")):
                m.name = os.path.basename(m.name)
                tf.extract(m, os.path.dirname(MODEL))
    os.remove(tmp)


def mux(video, audio, out):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
                   check=True)


def main():
    workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else os.cpu_count() or 4
    os.makedirs(OUT, exist_ok=True)
    ensure_fonts()
    ensure_model()

    import tts
    print("1/5 Anlatım seslendiriliyor...")
    tts.synth_all()

    import audio
    print("2/5 Müzik, ortam sesleri ve efektler üretiliyor...")
    mix = audio.build_mix()

    video = os.path.join(ROOT, "build", "video_noaudio.mp4")
    if "--skip-render" not in sys.argv or not os.path.exists(video):
        import render
        print(f"3/5 Kareler çiziliyor ({workers} işçi)...")
        video = render.render_all(workers)

    print("4/5 Görüntü ve ses birleştiriliyor...")
    mux(video, mix, FINAL)

    import extras
    print("5/5 Küçük resim, altyazı ve açıklama...")
    extras.thumbnail(os.path.join(OUT, "kucuk_resim.png"))
    extras.srt(os.path.join(OUT, "altyazi_tr.srt"))
    extras.youtube_meta(os.path.join(OUT, "youtube_aciklama.txt"))
    print("Bitti:", FINAL)


if __name__ == "__main__":
    main()
