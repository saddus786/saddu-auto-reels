#!/usr/bin/env python3
"""Align a script to a voiceover WITHOUT a speech recogniser (uses pauses + character counts + dynamic programming).

python align_vo.py --audio voice.mp3 --script script.txt [--subs subs.txt] --project proj [--fps 30]

script.txt : one sentence per line (the words that are spoken, any script/language)
subs.txt   : optional, same number of lines = what to SHOW as subtitles (e.g. Hinglish / English).
             '|' splits a line into timed clauses, *word* highlights a word.  Default: the script line itself,
             auto-split at commas/colons.
Writes proj/vo.wav (48k stereo) and proj/timing.json
"""
import argparse, json, math, os, re, subprocess, sys
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('--audio', required=True)
ap.add_argument('--script', required=True)
ap.add_argument('--subs')
ap.add_argument('--project', required=True)
ap.add_argument('--fps', type=int, default=30)
a = ap.parse_args()
os.makedirs(a.project, exist_ok=True)
vo = os.path.join(a.project, 'vo.wav')
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', a.audio, '-ar', '48000', '-ac', '2', vo])
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of',
                                     'default=nw=1:nk=1', vo]).decode().strip())

S = [l.strip() for l in open(a.script, encoding='utf-8').read().splitlines() if l.strip()]
if a.subs:
    SUBS = [l.strip() for l in open(a.subs, encoding='utf-8').read().splitlines() if l.strip()]
    if len(SUBS) != len(S):
        sys.exit(f'subs has {len(SUBS)} lines but script has {len(S)} - they must match 1:1')
else:
    SUBS = [re.sub(r'(?<=[,;:])\s+', '|', s) for s in S]


def pauses(noise, d):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', vo, '-af', f'silencedetect=noise={noise}dB:d={d}', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\-\d.]+)', out)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
    return [(max(s, 0), e) for s, e in zip(st, en)]


P = pauses(-34, 0.18)
tries = [(-34, 0.18), (-32, 0.14), (-30, 0.10)]
for noise, d in tries:
    P = pauses(noise, d)
    if len(P) >= len(S) * 0.9:
        break
print(f'{len(P)} pauses found for {len(S)} sentences (audio {dur:.2f}s)')
speech_end = dur
if P and P[-1][1] > dur - 0.15:
    speech_end = P[-1][0]
B = [((x + y) / 2, y - x) for x, y in P if 0.8 < (x + y) / 2 < speech_end - 0.5]
L = [max(len(re.sub(r'\W', '', s)), 3) for s in S]
r = speech_end / sum(L)
n = len(S)
times = [0.0] + [b[0] for b in B] + [speech_end]
plen = [0.0] + [b[1] for b in B] + [1.0]
M = len(times)
INF = 1e18
f = np.full((n + 1, M), INF)
bp = np.zeros((n + 1, M), int)
f[0, 0] = 0
T_ = np.array(times)
PL = np.array(plen)
for i in range(1, n + 1):
    e = L[i - 1] * r
    for j in range(1, M):
        if (i == n) != (j == M - 1):
            continue
        d = T_[j] - T_[:j]
        c = f[i - 1, :j] + ((d - e) ** 2) / (e + 0.5) - (1.2 * min(PL[j], 1.0) if i < n else 0)
        k = int(np.argmin(c))
        if c[k] < INF / 2:
            f[i, j] = c[k]
            bp[i, j] = k
if f[n, M - 1] >= INF / 2:
    sys.exit('alignment failed: script has more sentences than the audio has pauses. Merge short lines or re-record with pauses.')
j = M - 1
seg = []
for i in range(n, 0, -1):
    k = bp[i, j]
    seg.append((times[k], times[j]))
    j = k
seg = seg[::-1]


def pause_at(m):
    for x, y in P:
        if abs((x + y) / 2 - m) < 0.02:
            return (x, y)


sent = []
warn = []
for i, (m0, m1) in enumerate(seg):
    p0, p1 = pause_at(m0), pause_at(m1)
    st = p0[1] if p0 else m0
    en = p1[0] if p1 else m1
    sent.append([m0, m1, st, en])
    ratio = (en - st) / (L[i] * r)
    if ratio > 1.7 or ratio < 0.55:
        warn.append((i, round(ratio, 2), S[i][:50]))

cl = []
for i, (m0, m1, st, en) in enumerate(sent):
    clauses = [c.strip() for c in SUBS[i].split('|') if c.strip()]
    lens = [max(len(c.replace('*', '')), 4) for c in clauses]
    tot = sum(lens)
    ips = [(x, y) for x, y in P if x > st + 0.25 and y < en - 0.15]
    bounds, acc = [st], 0
    for k in range(len(clauses) - 1):
        acc += lens[k]
        tt = st + (en - st) * acc / tot
        cand = [(abs((x + y) / 2 - tt), (x + y) / 2) for x, y in ips]
        if cand:
            dd, mid = min(cand)
            if dd < 0.55:
                tt = mid
        bounds.append(tt)
    bounds.append(en)
    for k in range(1, len(bounds)):
        if bounds[k] <= bounds[k - 1] + 0.2:
            bounds[k] = bounds[k - 1] + 0.2
    for k, c in enumerate(clauses):
        cl.append([bounds[k], bounds[k + 1] if k < len(clauses) - 1 else en + 0.25, c, i])

n_frames = int(math.ceil(dur * a.fps)) + 1
json.dump({'sent': sent, 'cl': cl, 'duration': dur, 'n_frames': n_frames, 'script': S, 'subs': SUBS},
          open(os.path.join(a.project, 'timing.json'), 'w'), ensure_ascii=False, indent=1)
print(f'wrote timing.json: {n} sentences, {len(cl)} subtitle clauses, {n_frames} frames @ {a.fps}fps')
for i, (m0, m1, st, en) in enumerate(sent):
    print(f'{i:3d} {st:7.2f}-{en:7.2f}  {S[i][:60]}')
if warn:
    print('\nCHECK (audio length differs a lot from what the script text predicts - maybe script and audio differ here):')
    for w in warn:
        print('  sentence', *w)
