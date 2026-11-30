#!/usr/bin/env python3
"""Very light synthetic SFX mixed under the voiceover -> proj/mix.wav
python sfx.py <project_dir>
Auto: soft whoosh at every scene boundary (read from proj/scene_bounds.json written by render.py info, or sfx.json).
Manual: proj/sfx.json = {"events":[{"t":12.3,"type":"pop|click|ding|tick|whoosh","gain":0.06}], "bounds":[...seconds]}
Keep it subtle: SFX peak about -24 dBFS, voiceover stays dominant."""
import sys, os, json, wave
import numpy as np
from scipy import signal
proj = sys.argv[1]
SR = 48000
cfg = json.load(open(os.path.join(proj, 'sfx.json'))) if os.path.exists(os.path.join(proj, 'sfx.json')) else {}
tim = json.load(open(os.path.join(proj, 'timing.json')))
dur = tim['n_frames'] / 30.0
rng = np.random.default_rng(7)
N = int((dur + 1) * SR)
buf = np.zeros((N, 2), np.float32)


def add(t, x, g=1.0):
    i = int(t * SR)
    n = min(len(x), N - i)
    if n > 0 and i >= 0:
        buf[i:i + n, 0] += x[:n] * g
        buf[i:i + n, 1] += x[:n] * g


def env(n, a=0.01, d=6):
    e = np.ones(n)
    a = int(a * SR)
    e[:a] = np.linspace(0, 1, a)
    e[a:] = np.exp(-np.linspace(0, d, n - a))
    return e


def whoosh(d=0.35):
    n = int(d * SR)
    b, a_ = signal.butter(2, [300 / (SR / 2), 2500 / (SR / 2)], 'band')
    return (signal.lfilter(b, a_, rng.standard_normal(n)) * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.5).astype(np.float32)


def pop():
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(520 + 380 * np.exp(-t * 30)) / SR) * env(n, 0.002, 7)).astype(np.float32)


def click():
    n = int(0.06 * SR)
    b, a_ = signal.butter(2, [1800 / (SR / 2), 6000 / (SR / 2)], 'band')
    return (signal.lfilter(b, a_, rng.standard_normal(n)) * env(n, 0.001, 9)).astype(np.float32)


def ding():
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 988 * t) + 0.5 * np.sin(2 * np.pi * 1480 * t) + 0.25 * np.sin(2 * np.pi * 1976 * t)
    return (y * env(n, 0.004, 5) * 0.5).astype(np.float32)


def tick():
    n = int(0.03 * SR)
    b, a_ = signal.butter(2, [2500 / (SR / 2), 7000 / (SR / 2)], 'band')
    return (signal.lfilter(b, a_, rng.standard_normal(n)) * env(n, 0.0005, 10)).astype(np.float32)


KINDS = {'pop': (pop, 0.07), 'click': (click, 0.12), 'ding': (ding, 0.06), 'tick': (tick, 0.05), 'whoosh': (whoosh, 0.05)}
bounds = cfg.get('bounds')
if bounds is None:
    bounds = [s[0] for s in tim['sent'][1:]]          # sentence boundaries as a fallback
for t in bounds:
    add(max(t - 0.12, 0), whoosh(), 0.05)
for e in cfg.get('events', []):
    fn, g = KINDS[e['type']]
    add(e['t'], fn(), e.get('gain', g))
vo = wave.open(os.path.join(proj, 'vo.wav'))
v = np.frombuffer(vo.readframes(vo.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768
vo.close()
n = int(dur * SR)
out = np.zeros((n, 2), np.float32)
m = min(n, len(v))
out[:m] += v[:m]
out += buf[:n]
pk = np.abs(out).max()
if pk > 0.97:
    out *= 0.97 / pk
w = wave.open(os.path.join(proj, 'mix.wav'), 'wb')
w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
print('wrote mix.wav  peak', round(float(pk), 3), ' boundaries', len(bounds), ' events', len(cfg.get('events', [])))
