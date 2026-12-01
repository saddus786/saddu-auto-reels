#!/usr/bin/env python3
"""Synthesizes a clean, modern 118-BPM upbeat commercial ad background music bed,
mixes light synced SFX cues, and ducks music smoothly underneath the voiceover -> mix.wav."""
import sys, os, json, wave
import numpy as np
from scipy import signal

proj = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
SR = 48000
tim = json.load(open(os.path.join(proj, 'timing.json')))
dur = tim['n_frames'] / 30.0
N = int(dur * SR)

# 1. Load voiceover
with wave.open(os.path.join(proj, 'vo.wav')) as wf:
    vo = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768.0
v_buf = np.zeros((N, 2), np.float32)
m = min(N, len(vo))
v_buf[:m] = vo[:m]

# Compute smooth speech envelope for automatic sidechain ducking
v_mono = np.abs(v_buf).mean(axis=1)
b_env, a_env = signal.butter(2, 3.5 / (SR / 2), 'low')
speech_env = np.clip(signal.filtfilt(b_env, a_env, v_mono) * 9.0, 0.0, 1.0)
# Ducking gain: 0.13 during active speech, 0.25 during pauses & intro/outro
duck = 0.25 - 0.12 * speech_env

# 2. Synthesize upbeat 118 BPM modern corporate/ad music bed (F major: F - C - Dm - Bb)
BPM = 118.0
beat_s = 60.0 / BPM
t = np.arange(N, dtype=np.float32) / SR
bgm_L = np.zeros(N, np.float32)
bgm_R = np.zeros(N, np.float32)

# Chord progression (4 beats each, 16-beat loop): Fmaj, Cmaj, Dmin, Bbmaj
chords = [
    [174.61, 220.00, 261.63, 349.23],  # F
    [130.81, 196.00, 261.63, 329.63],  # C
    [146.83, 220.00, 293.66, 349.23],  # Dm
    [116.54, 174.61, 233.08, 293.66],  # Bb
]
arp_notes = [
    [349.23, 440.00, 523.25, 698.46],
    [329.63, 392.00, 523.25, 659.25],
    [349.23, 440.00, 587.33, 698.46],
    [293.66, 349.23, 466.16, 587.33],
]

# Warm stereo pad + gentle bass pulse
n_beats = int(dur / beat_s) + 2
for b in range(n_beats):
    bar = (b // 4) % 4
    i0 = int(b * beat_s * SR)
    if i0 >= N:
        break
    # Pad every 4 beats
    if b % 4 == 0:
        plen = min(int(4 * beat_s * SR), N - i0)
        tp = np.arange(plen, dtype=np.float32) / SR
        env_p = np.minimum(1.0, tp / 0.15) * np.minimum(1.0, (plen / SR - tp) / 0.25)
        pad_l = np.zeros(plen, np.float32)
        pad_r = np.zeros(plen, np.float32)
        for ci, freq in enumerate(chords[bar]):
            # slight stereo detune for rich commercial width
            pad_l += np.sin(2 * np.pi * freq * tp) * 0.12
            pad_r += np.sin(2 * np.pi * (freq * 1.0025) * tp) * 0.12
        bgm_L[i0:i0 + plen] += pad_l * env_p
        bgm_R[i0:i0 + plen] += pad_r * env_p

    # Punchy soft kick on beats 0, 1, 2, 3 (four-on-the-floor modern ad energy)
    klen = min(int(0.18 * SR), N - i0)
    tk = np.arange(klen, dtype=np.float32) / SR
    k_freq = 115.0 * np.exp(-tk * 28.0) + 46.0
    kick = np.sin(2 * np.pi * np.cumsum(k_freq) / SR) * np.exp(-tk * 14.0) * 0.34
    bgm_L[i0:i0 + klen] += kick
    bgm_R[i0:i0 + klen] += kick

    # Crisp soft clap/snare on beats 1 and 3
    if b % 2 == 1:
        rng = np.random.default_rng(100 + b)
        slen = min(int(0.11 * SR), N - i0)
        ts = np.arange(slen, dtype=np.float32) / SR
        bs, as_ = signal.butter(2, [900 / (SR / 2), 4500 / (SR / 2)], 'band')
        sn = signal.lfilter(bs, as_, rng.standard_normal(slen)) * np.exp(-ts * 26.0) * 0.14
        bgm_L[i0:i0 + slen] += sn
        bgm_R[i0:i0 + slen] += sn

    # Eighth-note bright synth pluck + soft hi-hat
    for sub in (0, 1):
        isub = int((b + sub * 0.5) * beat_s * SR)
        if isub >= N:
            break
        # Pluck arpeggio
        plen = min(int(0.24 * SR), N - isub)
        tp = np.arange(plen, dtype=np.float32) / SR
        nf = arp_notes[bar][(b * 2 + sub) % 4]
        pluck = (np.sin(2 * np.pi * nf * tp) + 0.3 * np.sin(4 * np.pi * nf * tp)) * np.exp(-tp * 14.0) * 0.11
        pan = 0.65 if sub == 0 else 0.35
        bgm_L[isub:isub + plen] += pluck * pan
        bgm_R[isub:isub + plen] += pluck * (1.0 - pan)

        # Soft off-beat hi-hat
        if sub == 1:
            rng = np.random.default_rng(500 + b)
            hlen = min(int(0.045 * SR), N - isub)
            th = np.arange(hlen, dtype=np.float32) / SR
            bh, ah = signal.butter(2, [6500 / (SR / 2), 14000 / (SR / 2)], 'band')
            hh = signal.lfilter(bh, ah, rng.standard_normal(hlen)) * np.exp(-th * 55.0) * 0.08
            bgm_L[isub:isub + hlen] += hh
            bgm_R[isub:isub + hlen] += hh

# Smooth fade-in (0.4s) & fade-out (1.4s) on BGM
fi = int(0.4 * SR)
fo = int(1.4 * SR)
bgm_L[:fi] *= np.linspace(0, 1, fi)
bgm_R[:fi] *= np.linspace(0, 1, fi)
bgm_L[-fo:] *= np.linspace(1, 0, fo)
bgm_R[-fo:] *= np.linspace(1, 0, fo)

bgm = np.stack([bgm_L * duck, bgm_R * duck], axis=1)

# 3. Add synced SFX cues from sfx.json
sfx_cfg = json.load(open(os.path.join(proj, 'sfx.json'))) if os.path.exists(os.path.join(proj, 'sfx.json')) else {}
sfx_buf = np.zeros((N, 2), np.float32)
rng = np.random.default_rng(7)

def add_sfx(ts, x, g=1.0):
    i = int(ts * SR)
    n = min(len(x), N - i)
    if n > 0 and i >= 0:
        sfx_buf[i:i + n, 0] += x[:n] * g
        sfx_buf[i:i + n, 1] += x[:n] * g

def env(n, a=0.01, d=6):
    e = np.ones(n)
    a = int(a * SR)
    e[:a] = np.linspace(0, 1, a)
    e[a:] = np.exp(-np.linspace(0, d, n - a))
    return e

def whoosh(d=0.32):
    n = int(d * SR)
    b, a_ = signal.butter(2, [300 / (SR / 2), 2500 / (SR / 2)], 'band')
    return (signal.lfilter(b, a_, rng.standard_normal(n)) * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.5).astype(np.float32)

def pop():
    n = int(0.15 * SR)
    tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(520 + 400 * np.exp(-tt * 30)) / SR) * env(n, 0.002, 7)).astype(np.float32)

def click():
    n = int(0.06 * SR)
    b, a_ = signal.butter(2, [1800 / (SR / 2), 6000 / (SR / 2)], 'band')
    return (signal.lfilter(b, a_, rng.standard_normal(n)) * env(n, 0.001, 9)).astype(np.float32)

def tick():
    n = int(0.03 * SR)
    b, a_ = signal.butter(2, [2500 / (SR / 2), 7000 / (SR / 2)], 'band')
    return (signal.lfilter(b, a_, rng.standard_normal(n)) * env(n, 0.0005, 10)).astype(np.float32)


def ding():
    n = int(0.85 * SR)
    tt = np.arange(n) / SR
    y = np.sin(2 * np.pi * 988 * tt) + 0.5 * np.sin(2 * np.pi * 1480 * tt) + 0.25 * np.sin(2 * np.pi * 1976 * tt)
    return (y * env(n, 0.004, 5) * 0.5).astype(np.float32)

KINDS = {'pop': (pop, 0.07), 'click': (click, 0.11), 'ding': (ding, 0.06), 'tick': (tick, 0.045), 'whoosh': (whoosh, 0.05)}
for s in tim['sent'][1:]:
    add_sfx(max(s[0] - 0.12, 0), whoosh(), 0.055)
for sc in tim.get('scenes', []):
    for ci, ch in enumerate(sc.get('chunks', [])[1:], 1):
        add_sfx(ch['start_s'], tick(), 0.04)
for e in sfx_cfg.get('events', []):
    fn, g = KINDS.get(e['type'], (pop, 0.07))
    add_sfx(e['t'], fn(), e.get('gain', g))

# 4. Final master mix (voiceover dominant + ducked upbeat ad BGM + crisp SFX)
out = v_buf * 1.05 + bgm + sfx_buf
pk = float(np.abs(out).max())
if pk > 0.96:
    out *= 0.96 / pk
with wave.open(os.path.join(proj, 'mix.wav'), 'wb') as wf:
    wf.setnchannels(2)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    wf.writeframes((out * 32767).astype(np.int16).tobytes())
print(f"Wrote mix.wav with 118 BPM upbeat ad BGM + SFX + voiceover ducking (peak={pk:.3f})")
