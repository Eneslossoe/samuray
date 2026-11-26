# -*- coding: utf-8 -*-
"""Anlatımı yerel Piper (Türkçe 'fahrettin' sesi) ile üretir ve zaman çizelgesini çıkarır.

Çıktılar:
  build/voice/<sahne>_<i>.wav  (48 kHz mono float)
  build/timeline.json          (sahne ve satır zamanları)
"""
import json
import os
import sys
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from script import SCENES, tts_text  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
VOICE_DIR = os.path.join(BUILD, "voice")
SR = 48000

HEAD = 0.55   # sahne başında sessizlik
GAP = 0.45    # satırlar arası
TAIL = 0.75   # sahne sonunda sessizlik


def find_model():
    cands = [
        os.environ.get("PIPER_MODEL", ""),
        os.path.join(ROOT, "models", "tr_TR-fahrettin-medium.onnx"),
    ]
    for c in cands:
        if c and os.path.exists(c):
            return c
    raise SystemExit("Piper modeli bulunamadı. `python build.py` modeli indirir "
                     "ya da PIPER_MODEL ortam değişkenini ayarla.")


def resample(x, sr_in, sr_out):
    if sr_in == sr_out:
        return x
    n_out = int(round(len(x) * sr_out / sr_in))
    t_in = np.arange(len(x)) / sr_in
    t_out = np.arange(n_out) / sr_out
    return np.interp(t_out, t_in, x).astype(np.float32)


def polish(x, sr):
    """Hafif ses işleme: DC temizleme, alçak kesim, yumuşak kompresyon, normalize."""
    x = x - np.mean(x)
    # 1. derece yüksek geçiren (80 Hz) — gürültüyü azaltır
    from scipy.signal import butter, lfilter
    b, a = butter(2, 80 / (sr / 2), btype="high")
    y = lfilter(b, a, x).astype(np.float32)
    # yumuşak kompresyon
    peak = np.max(np.abs(y)) + 1e-9
    y = y / peak
    y = np.tanh(1.6 * y) / np.tanh(1.6)
    return (y * 0.89).astype(np.float32)


def synth_all(force=False, scenes=None, voice_dir=None, out_json=None, length_scale=1.07, head=HEAD, tail=TAIL,
              gap_fn=None):
    from piper import PiperVoice, SynthesisConfig

    scenes = scenes or SCENES
    voice_dir = voice_dir or VOICE_DIR
    out_json = out_json or os.path.join(BUILD, "timeline.json")
    gap_fn = gap_fn or (lambda line: GAP)
    os.makedirs(voice_dir, exist_ok=True)
    voice = PiperVoice.load(find_model())
    cfg = SynthesisConfig(length_scale=length_scale, noise_scale=0.6, noise_w_scale=0.75)
    sr_model = voice.config.sample_rate

    timeline = []
    t = 0.0
    for sc in scenes:
        entry = dict(id=sc["id"], vis=sc["vis"], start=t, lines=[])
        if sc["lines"]:
            cur = t + head
            for i, line in enumerate(sc["lines"]):
                path = os.path.join(voice_dir, f"{sc['id']}_{i}.wav")
                txt = tts_text(line)
                meta = path + ".txt"
                if force or not os.path.exists(path) or open(meta, encoding="utf-8").read() != txt:
                    chunks = []
                    for ch in voice.synthesize(txt, syn_config=cfg):
                        chunks.append(ch.audio_float_array)
                        chunks.append(np.zeros(int(0.18 * sr_model), np.float32))
                    audio = np.concatenate(chunks) if chunks else np.zeros(1, np.float32)
                    audio = resample(audio, sr_model, SR)
                    audio = polish(audio, SR)
                    # baş/son sessizliği kırp
                    nz = np.where(np.abs(audio) > 0.01)[0]
                    if len(nz):
                        audio = audio[max(0, nz[0] - 800): nz[-1] + 2400]
                    with wave.open(path, "wb") as w:
                        w.setnchannels(1)
                        w.setsampwidth(2)
                        w.setframerate(SR)
                        w.writeframes((np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes())
                    with open(meta, "w", encoding="utf-8") as f:
                        f.write(txt)
                    print(f"  ses: {sc['id']}_{i}  {len(audio)/SR:5.2f}s", flush=True)
                with wave.open(path, "rb") as w:
                    dur = w.getnframes() / w.getframerate()
                entry["lines"].append(dict(text=line, start=cur, dur=dur, wav=os.path.relpath(path, ROOT)))
                cur += dur + gap_fn(line)
            end = cur - gap_fn(sc["lines"][-1]) + sc.get("tail", tail)
        else:
            end = t + sc.get("dur", 3.0)
        entry["end"] = end
        timeline.append(entry)
        t = end
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(dict(total=t, scenes=timeline), f, ensure_ascii=False, indent=1)
    print(f"Toplam süre: {int(t // 60)} dk {t % 60:.1f} sn")
    return timeline


if __name__ == "__main__":
    synth_all(force="--force" in sys.argv)
