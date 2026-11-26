# -*- coding: utf-8 -*-
"""Tamamen kodla üretilen ses: Japon tarzı müzik, ortam sesleri, efektler ve miks.

Çıktı: build/mix.wav (48 kHz, stereo, 16 bit)
"""
import json
import os
import sys
import wave

import numpy as np
from scipy.signal import butter, lfilter, sosfilt, fftconvolve

sys.path.insert(0, os.path.dirname(__file__))
from script import SCENES as SCRIPT  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")
SR = 48000


# =========================================================================== yardımcılar
def T(sec):
    return np.arange(int(sec * SR)) / SR


def env_adsr(n, a=0.01, d=0.1, s=0.7, r=0.2):
    a_n, d_n, r_n = int(a * SR), int(d * SR), int(r * SR)
    s_n = max(0, n - a_n - d_n - r_n)
    e = np.concatenate([np.linspace(0, 1, max(1, a_n)), np.linspace(1, s, max(1, d_n)), np.full(s_n, s),
                        np.linspace(s, 0, max(1, r_n))])
    return e[:n] if len(e) >= n else np.pad(e, (0, n - len(e)))


def bp(x, lo, hi, order=2):
    sos = butter(order, [lo / (SR / 2), min(hi / (SR / 2), 0.99)], btype="band", output="sos")
    return sosfilt(sos, x)


def lp(x, f, order=2):
    sos = butter(order, min(f / (SR / 2), 0.99), btype="low", output="sos")
    return sosfilt(sos, x)


def hp(x, f, order=2):
    sos = butter(order, f / (SR / 2), btype="high", output="sos")
    return sosfilt(sos, x)


def midi_hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def add(buf, x, start, gain=1.0, pan=0.0):
    """Stereo tampona (2, N) mono/stereo sinyal ekle."""
    i = int(start * SR)
    if i >= buf.shape[1] or i + len(x if x.ndim == 1 else x[0]) <= 0:
        return
    if x.ndim == 1:
        l = np.cos((pan + 1) * np.pi / 4)
        r = np.sin((pan + 1) * np.pi / 4)
        x2 = np.stack([x * l * 1.414, x * r * 1.414])
    else:
        x2 = x
    n = x2.shape[1]
    j0 = max(0, -i)
    j1 = min(n, buf.shape[1] - i)
    buf[:, i + j0:i + j1] += x2[:, j0:j1] * gain


def reverb(x, sec=2.4, mix=0.3, seed=1, damp=4000):
    rng = np.random.default_rng(seed)
    n = int(sec * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.normal(0, 1, n) * np.exp(-t * 6.9 / sec)
        ir = lp(ir, damp)
        ir[: int(0.012 * SR)] = 0
        ir /= np.sqrt(np.sum(ir ** 2)) + 1e-9
        src = x[ch] if x.ndim == 2 else x
        outs.append(fftconvolve(src, ir)[: len(src)])
    wet = np.stack(outs)
    dry = x if x.ndim == 2 else np.stack([x, x])
    return dry * (1 - mix) + wet * mix * 1.2


# =========================================================================== enstrümanlar
_cache = {}


def koto(m, dur=2.6, bright=0.5, seed=0):
    key = ("koto", m, round(bright, 1), seed % 3)
    if key in _cache:
        return _cache[key]
    f = midi_hz(m)
    N = max(2, int(SR / f))
    rng = np.random.default_rng(seed % 3 + m)
    n = int(dur * SR)
    exc = np.zeros(n)
    burst = rng.uniform(-1, 1, N)
    burst = lp(burst, 1500 + 6000 * bright)
    exc[:N] = burst
    g = 0.996 if m < 60 else 0.993
    a = np.zeros(N + 2)
    a[0] = 1
    a[N] = -g / 2
    a[N + 1] = -g / 2
    y = lfilter([1], a, exc)
    # gövde rezonansı
    y = y + 0.3 * bp(y, 180, 900)
    y *= np.exp(-np.arange(n) / SR * 1.2)
    y /= np.max(np.abs(y)) + 1e-9
    fade = np.ones(n)
    fade[-2000:] = np.linspace(1, 0, 2000)
    y *= fade
    _cache[key] = y
    return y


def shamisen(m, dur=0.9, seed=0):
    key = ("sham", m)
    if key in _cache:
        return _cache[key]
    f = midi_hz(m)
    N = max(2, int(SR / f))
    n = int(dur * SR)
    rng = np.random.default_rng(m)
    exc = np.zeros(n)
    exc[:N] = rng.uniform(-1, 1, N)
    a = np.zeros(N + 2)
    a[0] = 1
    a[N] = -0.985 / 2
    a[N + 1] = -0.985 / 2
    y = lfilter([1], a, exc)
    y = np.tanh(y * 2.2)  # sawari vızıltısı
    y = hp(y, 150)
    y *= np.exp(-np.arange(n) / SR * 4.5)
    y /= np.max(np.abs(y)) + 1e-9
    y[-800:] *= np.linspace(1, 0, 800)
    _cache[key] = y
    return y


def shakuhachi(m, dur, seed=0, vib=1.0):
    f0 = midi_hz(m)
    n = int(dur * SR)
    t = np.arange(n) / SR
    # alttan kayarak giriş (meri)
    bend = 1 - 0.035 * np.exp(-t / 0.08)
    vibr = 1 + 0.008 * vib * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - 0.35) / 0.5, 0, 1)
    ph = 2 * np.pi * np.cumsum(f0 * bend * vibr) / SR
    tone = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    rng = np.random.default_rng(seed)
    breath = bp(rng.normal(0, 1, n), f0 * 0.8, f0 * 3.5) * 0.6
    chiff = bp(rng.normal(0, 1, n), 1500, 6000) * np.exp(-t / 0.05) * 0.8
    e = env_adsr(n, a=0.12, d=0.2, s=0.8, r=min(0.5, dur * 0.4))
    swell = 0.85 + 0.15 * np.sin(np.pi * np.clip(t / dur, 0, 1))
    y = (tone * 0.7 + breath * 0.5) * e * swell + chiff
    return y / (np.max(np.abs(y)) + 1e-9)


def taiko(big=1.0, seed=0):
    key = ("taiko", round(big, 2))
    if key in _cache:
        return _cache[key]
    dur = 1.4 * big
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 52 + 70 * np.exp(-t / 0.05)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (0.32 * big))
    rng = np.random.default_rng(3)
    slap = lp(rng.normal(0, 1, n), 1800) * np.exp(-t / 0.018)
    y = body + 0.45 * slap
    y = np.tanh(y * 1.4)
    y /= np.max(np.abs(y)) + 1e-9
    _cache[key] = y
    return y


def shime(seed=0):
    key = ("shime",)
    if key in _cache:
        return _cache[key]
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(5)
    y = np.sin(2 * np.pi * 330 * t) * np.exp(-t / 0.05) + 0.6 * bp(rng.normal(0, 1, n), 1500, 5000) * np.exp(-t / 0.02)
    y /= np.max(np.abs(y))
    _cache[key] = y
    return y


def bell(f=220, dur=5.0, seed=0):
    t = T(dur)
    parts = [(1.0, 1.0, 1.0), (2.76, 0.5, 0.6), (5.4, 0.25, 0.35), (8.93, 0.12, 0.2), (0.5, 0.4, 1.4)]
    y = sum(a * np.sin(2 * np.pi * f * r * t + r) * np.exp(-t / (dur * d / 2.5)) for r, a, d in parts)
    y *= 1 + 0.1 * np.sin(2 * np.pi * 3 * t)
    att = np.clip(t / 0.003, 0, 1)
    return y * att / np.max(np.abs(y))


def drone(dur, root=38, seed=0, level=1.0, bright=600):
    t = T(dur)
    y = np.zeros_like(t)
    for k, (m, a) in enumerate(((root, 1.0), (root + 7, 0.6), (root + 12, 0.45), (root - 12, 0.5))):
        f = midi_hz(m)
        for h in range(1, 6):
            y += a / h * np.sin(2 * np.pi * f * h * (1 + 0.0015 * k) * t + k + h)
    lfo = 0.65 + 0.35 * np.sin(2 * np.pi * 0.07 * t + seed)
    y = lp(y, bright) * lfo
    fade = np.clip(t / 2.0, 0, 1) * np.clip((dur - t) / 2.0, 0, 1)
    return y * fade / (np.max(np.abs(y)) + 1e-9) * level


# =========================================================================== müzik üretimi
IN_SCALE = [0, 1, 5, 7, 8]     # Miyako-bushi (In)
YO_SCALE = [0, 2, 5, 7, 9]     # Yo


def scale_notes(root, sc, lo, hi):
    out = []
    for o in range(-3, 4):
        for s in sc:
            m = root + 12 * o + s
            if lo <= m <= hi:
                out.append(m)
    return sorted(out)


MOODS = {
    #           bpm, scale, root, drone, koto_rate, sham, taiko, flute, perc_pattern
    "mystery":    dict(bpm=64, sc=IN_SCALE, root=50, drone=1.0, koto=0.25, sham=0, taiko="slow", flute=0.6),
    "calm":       dict(bpm=76, sc=YO_SCALE, root=50, drone=0.5, koto=0.9, sham=0, taiko=None, flute=0.4),
    "playful":    dict(bpm=104, sc=YO_SCALE, root=52, drone=0.2, koto=0.5, sham=0.8, taiko="light", flute=0.2),
    "tense":      dict(bpm=92, sc=IN_SCALE, root=45, drone=1.0, koto=0.45, sham=0.3, taiko="ostinato", flute=0.2),
    "tense_soft": dict(bpm=72, sc=IN_SCALE, root=45, drone=0.9, koto=0.3, sham=0, taiko="heart", flute=0.3),
    "epic":       dict(bpm=96, sc=IN_SCALE, root=50, drone=0.8, koto=0.8, sham=0.3, taiko="epic", flute=0.6),
    "epic_soft":  dict(bpm=84, sc=IN_SCALE, root=50, drone=0.7, koto=0.6, sham=0, taiko="slow", flute=0.6),
    "sad":        dict(bpm=60, sc=IN_SCALE, root=50, drone=0.7, koto=0.45, sham=0, taiko=None, flute=0.7),
    "night":      dict(bpm=66, sc=IN_SCALE, root=52, drone=0.5, koto=0.5, sham=0, taiko=None, flute=0.5),
    "battle":     dict(bpm=120, sc=IN_SCALE, root=45, drone=1.0, koto=0.5, sham=0.6, taiko="battle", flute=0.3),
    "battle_soft": dict(bpm=96, sc=IN_SCALE, root=45, drone=0.9, koto=0.3, sham=0, taiko="ostinato", flute=0.3),
    "ending":     dict(bpm=80, sc=YO_SCALE, root=50, drone=0.5, koto=0.9, sham=0, taiko=None, flute=0.7),
}


def gen_music(mood, dur, seed):
    P = MOODS[mood]
    rng = np.random.default_rng(seed)
    buf = np.zeros((2, int((dur + 4) * SR)))
    beat = 60.0 / P["bpm"]
    nbeats = int(dur / beat)
    notes = scale_notes(P["root"], P["sc"], P["root"] - 5, P["root"] + 26)
    low = scale_notes(P["root"] - 12, P["sc"], P["root"] - 14, P["root"] + 2)

    # drone
    if P["drone"] > 0:
        dr = drone(dur + 2, root=P["root"] - 12, seed=seed, level=P["drone"],
                   bright=380 if mood in ("tense", "battle", "mystery") else 650)
        add(buf, dr, 0, 0.32)

    # koto: arpej figürleri
    if P["koto"] > 0:
        pat_len = 8
        base_idx = rng.integers(2, len(notes) - 6)
        for b in range(nbeats * 2):
            if rng.random() > P["koto"] * (0.85 if b % 2 == 0 else 0.55):
                continue
            bar = b // (pat_len * 2)
            pos = b % (pat_len * 2)
            if pos == 0:
                base_idx = int(np.clip(base_idx + rng.integers(-2, 3), 1, len(notes) - 6))
            idx = base_idx + [0, 2, 3, 1, 4, 2, 3, 1][pos % 8] - (pos // 8)
            idx = int(np.clip(idx, 0, len(notes) - 1))
            m = notes[idx]
            vel = 0.5 + 0.25 * (pos % 4 == 0) + rng.uniform(-0.1, 0.1)
            add(buf, koto(m, bright=0.45 + 0.3 * vel, seed=b), b * beat / 2 + rng.uniform(0, 0.012), 0.2 * vel,
                pan=rng.uniform(-0.5, 0.5))
            if pos % 8 == 0:
                add(buf, koto(low[int(rng.integers(0, len(low)))], bright=0.3, seed=b + 1), b * beat / 2, 0.16,
                    pan=-0.3)

    # shamisen
    if P["sham"] > 0:
        rhythm = [1, 0, 1, 1, 0, 1, 0, 1]
        for b in range(nbeats * 2):
            if not rhythm[b % 8] or rng.random() > P["sham"]:
                continue
            m = notes[int(rng.integers(0, min(len(notes), 7)))]
            add(buf, shamisen(m), b * beat / 2, 0.17, pan=0.35)

    # davullar
    tk = P["taiko"]
    if tk:
        for b in range(nbeats):
            tb = b * beat
            bar_pos = b % 8
            if tk == "slow" and bar_pos in (0,):
                add(buf, taiko(1.3), tb, 0.35, pan=-0.1)
            elif tk == "heart" and b % 4 in (0, 1):
                add(buf, taiko(0.8), tb + (0.18 if b % 4 == 1 else 0), 0.22 if b % 4 == 0 else 0.15)
            elif tk == "light":
                if b % 2 == 1:
                    add(buf, shime(), tb, 0.12, pan=0.4)
                if b % 4 == 0:
                    add(buf, taiko(0.7), tb, 0.16)
            elif tk == "ostinato":
                if bar_pos in (0, 3, 6):
                    add(buf, taiko(1.0), tb, 0.3)
                if bar_pos in (2, 7):
                    add(buf, shime(), tb + beat / 2, 0.12, pan=0.3)
            elif tk in ("epic", "battle"):
                add(buf, taiko(1.2 if bar_pos == 0 else 0.9), tb, 0.36 if bar_pos in (0, 4) else 0.22, pan=-0.15)
                if tk == "battle" or bar_pos in (3, 7):
                    add(buf, taiko(0.8), tb + beat / 2, 0.18, pan=0.15)
                if bar_pos == 7:
                    for k in range(3):
                        add(buf, shime(), tb + k * beat / 3, 0.12, pan=0.4)

    # shakuhachi melodisi
    if P["flute"] > 0:
        t = rng.uniform(1.0, 3.0)
        fl_notes = scale_notes(P["root"] + 12, P["sc"], P["root"] + 7, P["root"] + 27)
        cur = len(fl_notes) // 2
        while t < dur - 2:
            if rng.random() < P["flute"]:
                phrase = int(rng.integers(2, 5))
                for k in range(phrase):
                    cur = int(np.clip(cur + rng.integers(-2, 3), 0, len(fl_notes) - 1))
                    ln = beat * float(rng.choice([1, 1.5, 2, 3]))
                    add(buf, shakuhachi(fl_notes[cur], ln + 0.3, seed=int(t * 10)), t, 0.13, pan=0.15)
                    t += ln
                t += beat * rng.uniform(2, 5)
            else:
                t += beat * 4
    return buf[:, : int(dur * SR)]


# =========================================================================== ortam sesleri
def amb_wind(dur, seed=0, level=1.0):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = []
    for ch in range(2):
        x = rng.normal(0, 1, n)
        x = lp(x, 500) + 0.3 * bp(x, 600, 1600)
        gust = 0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * t + ch) * np.sin(2 * np.pi * 0.037 * t + 2 + ch)
        out.append(x * (0.4 + 0.6 * gust))
    y = np.stack(out)
    return y / np.max(np.abs(y)) * level


def amb_sea(dur, seed=0):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = []
    for ch in range(2):
        x = lp(rng.normal(0, 1, n), 900 + 300 * ch)
        wave_env = (0.5 + 0.5 * np.sin(2 * np.pi * t / 7.0 + ch * 0.8)) ** 3
        out.append(x * (0.25 + wave_env))
    y = np.stack(out)
    return y / np.max(np.abs(y))


def amb_rain(dur, seed=0):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    out = []
    for ch in range(2):
        x = bp(rng.normal(0, 1, n), 800, 9000) * 0.5
        drops = np.zeros(n)
        idx = rng.integers(0, n, int(dur * 60))
        drops[idx] = rng.uniform(0.3, 1.0, len(idx))
        drops = bp(drops, 2000, 7000) * 3
        out.append(x + drops)
    y = np.stack(out)
    return y / np.max(np.abs(y))


def amb_birds(dur, seed=0):
    rng = np.random.default_rng(seed)
    y = np.zeros((2, int(dur * SR)))
    t = 0.5
    while t < dur - 1:
        f0 = rng.uniform(2500, 4500)
        for k in range(int(rng.integers(2, 6))):
            d = rng.uniform(0.05, 0.12)
            tt = T(d)
            f = f0 * (1 + rng.uniform(-0.25, 0.25) * tt / d)
            ch = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / d) ** 2
            add(y, ch, t + k * rng.uniform(0.09, 0.16), 0.5, pan=rng.uniform(-0.8, 0.8))
        t += rng.uniform(1.0, 3.5)
    y += amb_wind(dur, seed + 1, 0.25)
    return y / (np.max(np.abs(y)) + 1e-9)


def amb_crickets(dur, seed=0):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = np.zeros((2, n))
    for k in range(3):
        f = rng.uniform(4200, 5200)
        rate = rng.uniform(2.5, 4.0)
        pulse = (np.sin(2 * np.pi * 30 * t) > 0) * (np.sin(2 * np.pi * rate * t + k) > 0.3)
        tone = np.sin(2 * np.pi * f * t) * lp(pulse.astype(float), 200)
        pan = rng.uniform(-0.8, 0.8)
        y[0] += tone * (1 - pan) / 2
        y[1] += tone * (1 + pan) / 2
    y += amb_wind(dur, seed + 2, 0.3) * 0.5
    return y / np.max(np.abs(y))


def amb_crowd(dur, seed=0, marching=False):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = np.zeros((2, n))
    for k in range(10):
        lo = rng.uniform(250, 600)
        x = bp(rng.normal(0, 1, n), lo, lo * 2.2)
        syl = lp((rng.random(int(dur * 6) + 2) > 0.45).astype(float).repeat(SR // 6)[:n], 8)
        if len(syl) < n:
            syl = np.pad(syl, (0, n - len(syl)))
        pan = rng.uniform(-0.9, 0.9)
        y[0] += x * syl * (1 - pan) / 2
        y[1] += x * syl * (1 + pan) / 2
    if marching:
        for b in np.arange(0, dur, 0.55):
            add(y, taiko(0.5) * 0.4, b + rng.uniform(0, 0.03), 0.6)
    return y / np.max(np.abs(y))


def amb_fire(dur, seed=0):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    y = np.stack([lp(rng.normal(0, 1, n), 300) * 2 for _ in range(2)])
    clicks = np.zeros(n)
    idx = rng.integers(0, n, int(dur * 25))
    clicks[idx] = rng.uniform(0.2, 1, len(idx))
    clicks = bp(clicks, 1500, 8000) * 6
    y += np.stack([clicks, np.roll(clicks, 1234)])
    y += amb_wind(dur, seed + 3, 0.5)
    return y / np.max(np.abs(y))


def amb_market(dur, seed=0):
    y = amb_crowd(dur, seed) * 0.7 + amb_birds(dur, seed + 5) * 0.3
    return y / np.max(np.abs(y))


def amb_snow(dur, seed=0):
    y = amb_wind(dur, seed, 1.0)
    y = np.stack([hp(c, 300) for c in y])
    return y / np.max(np.abs(y))


AMB = {"wind": (amb_wind, 0.11), "sea": (amb_sea, 0.12), "rain": (amb_rain, 0.09), "birds": (amb_birds, 0.06),
       "crickets": (amb_crickets, 0.035), "crowd": (lambda d, s: amb_crowd(d, s, True), 0.09),
       "market": (amb_market, 0.07), "fire": (amb_fire, 0.12), "snow": (amb_snow, 0.08)}


# =========================================================================== efektler
def sfx(name, seed=0):
    rng = np.random.default_rng(seed + hash(name) % 1000)
    if name == "shing":
        n = int(1.6 * SR)
        t = np.arange(n) / SR
        scrape = bp(rng.normal(0, 1, n), 3000, 9000) * np.clip(t / 0.25, 0, 1) * np.exp(-np.clip(t - 0.25, 0, None) / 0.05)
        ring = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((2150, 1), (3430, 0.7), (5230, 0.5), (7710, 0.3)))
        ring *= np.exp(-np.clip(t - 0.25, 0, None) / 0.45) * (t > 0.25)
        y = scrape * 0.6 + ring * 0.5
        return reverb(y / np.max(np.abs(y)), 1.5, 0.35)
    if name == "clash":
        n = int(1.2 * SR)
        t = np.arange(n) / SR
        hit = rng.normal(0, 1, n) * np.exp(-t / 0.015)
        ring = sum(a * np.sin(2 * np.pi * f * t + f) for f, a in ((1870, 1), (2990, 0.8), (4410, 0.6), (6620, 0.4)))
        y = hit * 0.8 + ring * np.exp(-t / 0.35) * 0.6
        return reverb(y / np.max(np.abs(y)), 1.6, 0.35)
    if name in ("taiko_big", "drum"):
        y = taiko(1.6 if name == "taiko_big" else 1.1)
        return reverb(y, 2.5, 0.35)
    if name == "crack":
        n = int(1.5 * SR)
        t = np.arange(n) / SR
        snap = hp(rng.normal(0, 1, n), 2000) * np.exp(-t / 0.03)
        boom = np.sin(2 * np.pi * np.cumsum(45 + 60 * np.exp(-t / 0.1)) / SR) * np.exp(-t / 0.5)
        glass = sum(np.sin(2 * np.pi * f * t) * np.exp(-t / 0.3) for f in (3100, 4700, 6900)) * 0.2
        y = snap + boom + glass
        return reverb(y / np.max(np.abs(y)), 2.0, 0.3)
    if name == "gong":
        y = bell(110, 4.0) * 0.8
        y[: int(3.0 * SR)] += bell(165, 3.0) * 0.3
        return reverb(y / np.max(np.abs(y)), 3.0, 0.4)
    if name == "bell":
        return reverb(bell(196, 6.0), 3.5, 0.35)
    if name == "pop":
        n = int(0.12 * SR)
        t = np.arange(n) / SR
        f = 500 + 600 * np.exp(-t / 0.03)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.04)
        return y
    if name == "whoosh":
        n = int(0.6 * SR)
        t = np.arange(n) / SR
        x = rng.normal(0, 1, n)
        out = np.zeros(n)
        for k in range(6):
            sl = slice(k * n // 6, (k + 1) * n // 6)
            out[sl] = bp(x, 300 + k * 350, 900 + k * 700)[sl]
        return out * np.sin(np.pi * t / t[-1]) ** 2
    if name == "fail":
        y = np.zeros(int(1.6 * SR))
        for k, m in enumerate((55, 54, 53, 52)):
            d = 0.35 if k < 3 else 0.7
            tt = T(d)
            f = midi_hz(m) * (1 + 0.01 * np.sin(2 * np.pi * 6 * tt) * (k == 3))
            saw = 2 * ((np.cumsum(np.full(len(tt), f)) / SR) % 1) - 1
            tone = lp(saw, 1200) * env_adsr(len(tt), 0.02, 0.05, 0.8, 0.08)
            i = int(k * 0.35 * SR)
            y[i:i + len(tone)] += tone[: len(y) - i]
        return y / np.max(np.abs(y))
    if name == "coins":
        y = np.zeros(int(1.2 * SR))
        for k in range(6):
            n = int(0.25 * SR)
            t = np.arange(n) / SR
            f = rng.uniform(3500, 6000)
            c = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.5 * t)) * np.exp(-t / 0.06)
            i = int(k * 0.12 * SR + rng.uniform(0, 0.03) * SR)
            y[i:i + n] += c
        return y / np.max(np.abs(y))
    if name == "snore":
        y = np.zeros(int(3.0 * SR))
        for k in range(2):
            d = 1.0
            tt = T(d)
            buzz = (np.sin(2 * np.pi * 70 * tt) > 0.6).astype(float)
            noise = lp(rng.normal(0, 1, len(tt)), 600)
            s = (lp(buzz, 400) * 0.7 + noise * 0.4) * np.sin(np.pi * tt / d) ** 2
            i = int(k * 1.4 * SR)
            y[i:i + len(s)] += s
        return y / np.max(np.abs(y))
    if name == "fire_bell":
        y = np.zeros(int(3.0 * SR))
        for k in range(5):
            b = bell(880, 1.0)
            i = int(k * 0.32 * SR)
            y[i:i + len(b)] += b[: len(y) - i]
        return reverb(y / np.max(np.abs(y)), 1.5, 0.3)
    if name == "kiai":
        y = np.zeros(int(1.2 * SR))
        for k in range(3):
            n = int(0.22 * SR)
            t = np.arange(n) / SR
            x = rng.normal(0, 1, n)
            v = (bp(x, 650, 1100) + 0.6 * bp(x, 1100, 1700)) * np.exp(-t / 0.08) * np.clip(t / 0.01, 0, 1)
            knock = np.sin(2 * np.pi * 620 * t) * np.exp(-t / 0.02)
            i = int(k * 0.35 * SR)
            y[i:i + n] += v * 0.7 + knock * 0.6
        return reverb(y / np.max(np.abs(y)), 1.0, 0.25)
    if name == "page":
        n = int(0.5 * SR)
        t = np.arange(n) / SR
        y = hp(rng.normal(0, 1, n), 2500) * np.sin(np.pi * t / t[-1]) * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * t))
        return y / np.max(np.abs(y))
    if name == "stamp":
        n = int(0.5 * SR)
        t = np.arange(n) / SR
        y = np.sin(2 * np.pi * 90 * t) * np.exp(-t / 0.06) + lp(rng.normal(0, 1, n), 2500) * np.exp(-t / 0.02)
        return y / np.max(np.abs(y))
    if name == "battle_cry":
        n = int(2.5 * SR)
        t = np.arange(n) / SR
        y = np.zeros(n)
        for k in range(14):
            f = rng.uniform(140, 260)
            vib = 1 + 0.02 * np.sin(2 * np.pi * rng.uniform(4, 7) * t)
            saw = 2 * ((np.cumsum(f * vib) / SR) % 1) - 1
            v = bp(saw, 500, 1100) + 0.5 * bp(saw, 1100, 2400)
            y += v * np.clip(t / 0.3, 0, 1) * np.clip((2.5 - t) / 0.8, 0, 1)
        y = reverb(y / np.max(np.abs(y)), 2.0, 0.4)
        return y
    if name == "boom":
        n = int(3.0 * SR)
        t = np.arange(n) / SR
        y = lp(rng.normal(0, 1, n), 200) * np.exp(-t / 0.8) * 2 + np.sin(2 * np.pi * 38 * t) * np.exp(-t / 0.6)
        return reverb(y / np.max(np.abs(y)), 2.5, 0.3)
    raise KeyError(name)


SFX_GAIN = {"shing": 0.32, "clash": 0.38, "taiko_big": 0.6, "drum": 0.38, "crack": 0.45, "gong": 0.35,
            "bell": 0.3, "pop": 0.16, "whoosh": 0.07, "fail": 0.22, "coins": 0.22, "snore": 0.28,
            "fire_bell": 0.18, "kiai": 0.22, "page": 0.18, "stamp": 0.35, "battle_cry": 0.16, "boom": 0.4}


# =========================================================================== miks
def read_wav(path):
    with wave.open(path, "rb") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768
    return x


def build_mix(timeline_json=None, script=None, out=None, music_gain=0.55, duck_depth=0.55):
    with open(timeline_json or os.path.join(BUILD, "timeline.json"), encoding="utf-8") as f:
        tl = json.load(f)
    total = tl["total"]
    N = int((total + 1.0) * SR)
    by_id = {s["id"]: s for s in (script or SCRIPT)}
    scenes = tl["scenes"]

    # --- anlatım
    voice = np.zeros(N)
    for sc in scenes:
        for ln in sc["lines"]:
            x = read_wav(os.path.join(ROOT, ln["wav"]))
            i = int(ln["start"] * SR)
            voice[i:i + len(x)] += x[: N - i]
    # sıcaklık için çok hafif oda yankısı
    v_st = reverb(voice, 0.6, 0.08, seed=9, damp=5000)
    print("  anlatım yerleştirildi", flush=True)

    # --- müzik (aynı ruh halindeki ardışık sahneler tek parça)
    music = np.zeros((2, N))
    segs = []
    for sc in scenes:
        mood = by_id[sc["id"]]["music"]
        if segs and segs[-1][0] == mood:
            segs[-1][2] = sc["end"]
        else:
            segs.append([mood, sc["start"], sc["end"]])
    XF = 1.2
    for k, (mood, s0, s1) in enumerate(segs):
        st = max(0, s0 - XF / 2)
        dur = s1 - st + XF / 2
        m = gen_music(mood, dur + 3.0, seed=100 + k)
        n = m.shape[1]
        fi = np.clip(np.arange(n) / (XF * SR), 0, 1)
        fo = np.clip((dur * SR - np.arange(n)) / (XF * SR), 0, 1)
        add(music, m * (fi * fo), st, 1.0)
        print(f"  müzik: {mood:11s} {s0:6.1f}-{s1:6.1f}", flush=True)
    music = reverb(music, 2.8, 0.38, seed=3, damp=5500)

    # --- ortam
    amb = np.zeros((2, N))
    for k, sc in enumerate(scenes):
        a = by_id[sc["id"]].get("amb", "none")
        if a == "none" or a not in AMB:
            continue
        fn, g = AMB[a]
        dur = sc["end"] - sc["start"] + 1.0
        y = fn(dur, k)
        n = y.shape[1]
        fade = np.clip(np.arange(n) / (0.5 * SR), 0, 1) * np.clip((n - np.arange(n)) / (0.6 * SR), 0, 1)
        add(amb, y * fade, max(0, sc["start"] - 0.3), g)
    print("  ortam sesleri tamam", flush=True)

    # --- efektler
    fx = np.zeros((2, N))
    for k, sc in enumerate(scenes):
        spec = by_id[sc["id"]]
        if k > 0:
            add(fx, sfx("whoosh", k), sc["start"] - 0.25, SFX_GAIN["whoosh"], pan=-0.2)
        for (li, delay, name) in spec.get("sfx", []):
            base = sc["start"] if li < 0 or li >= len(sc["lines"]) else sc["lines"][li]["start"]
            y = sfx(name, k)
            add(fx, y, base + delay, SFX_GAIN[name], pan=0.0)
    print("  efektler tamam", flush=True)

    # --- ducking (anlatım varken müzik/ortam kısılır)
    env = np.abs(voice)
    a_att = np.exp(-1 / (0.03 * SR))
    env = lfilter([1 - a_att], [1, -a_att], env)
    rel = np.exp(-1 / (0.45 * SR))
    env = lfilter([1 - rel], [1, -rel], (env > 0.02).astype(float))
    env = np.clip(env * 1.6, 0, 1)
    duck = 1 - duck_depth * env

    mix = v_st * 1.0 + music * music_gain * duck + amb * (1 - 0.35 * env) + fx
    # son: yumuşak limitleyici
    peak = np.max(np.abs(mix))
    mix = mix / max(peak, 1e-9) * 0.98
    mix = np.tanh(mix * 1.25) / np.tanh(1.25)
    # hedef ~ -15 LUFS'a yakın: anlatım RMS'ine göre ölçekle
    act = np.abs(voice) > 0.02
    rms = np.sqrt(np.mean(mix[0][act[: mix.shape[1]]] ** 2)) if act.any() else 0.1
    target = 10 ** (-15 / 20)
    mix *= min(target / max(rms, 1e-6), 0.98 / np.max(np.abs(mix)))
    mix = mix[:, : int(total * SR) + SR // 2]
    out = out or os.path.join(BUILD, "mix.wav")
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(mix.T, -1, 1) * 32767).astype("<i2").tobytes())
    print("Ses hazır:", out)
    return out


if __name__ == "__main__":
    build_mix()
