#!/usr/bin/env python3
"""Render driver.  python render.py <project_dir> <command> [args]
commands:
  test T1 T2 ...      render single PNG frames at those times -> <project>/shots/
  render [names...]   render scene segments (all missing ones, or only the named ones; delete a seg to re-render)
  mux                 concat segments + audio -> <project>/out/final.mp4
  info                print scene table / coverage check
Run long renders DETACHED:  (setsid nohup python render.py proj render > proj/render.log 2>&1 < /dev/null &)
"""
import os, sys, json, time, subprocess, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
proj = os.path.abspath(sys.argv[1])
cmd = sys.argv[2] if len(sys.argv) > 2 else 'info'
cfg = json.load(open(os.path.join(proj, 'config.json')))
os.environ['VIDEO_FORMAT'] = cfg.get('format', 'landscape')
os.environ['VIDEO_FPS'] = str(cfg.get('fps', 30))
if cfg.get('palette'):
    os.environ['VIDEO_PALETTE'] = os.path.join(proj, cfg['palette']) if not os.path.isabs(cfg['palette']) else cfg['palette']
for _k, _e in (('sub_font_medium', 'VIDEO_SUBFONT_M'), ('sub_font_bold', 'VIDEO_SUBFONT_B')):
    if cfg.get(_k):
        os.environ[_e] = cfg[_k] if os.path.isabs(cfg[_k]) else os.path.join(proj, cfg[_k])
if cfg.get('logo'):
    os.environ['VIDEO_LOGO'] = os.path.join(proj, cfg['logo']) if not os.path.isabs(cfg['logo']) else cfg['logo']
sys.path.insert(0, os.path.join(HERE, 'engine'))
sys.path.insert(0, proj)

import numpy as np
from PIL import Image
import core
from core import *
import common as C
import scene as SCN

C.init(os.path.join(proj, 'timing.json'), os.path.join(proj, 'brand.json'))


def rpath(p):
    return p if os.path.isabs(p) else os.path.join(proj, p)


RECS = {k: rpath(v) for k, v in cfg.get('recordings', {}).items()}
VIEWS = {k: C.RecView(*C.probe_size(v)) for k, v in RECS.items()}
sc_mod = importlib.import_module('scenes')
SC = sorted(sc_mod.build(), key=lambda s: s.t0)
for s in SC:
    if s.kind == 'r':
        s.rc.views = VIEWS
PIPS = cfg.get('pip', [])
N = C.N_FRAMES


def check():
    probs = []
    if SC[0].f0 != 0:
        probs.append(f'first scene starts at frame {SC[0].f0}, must be 0')
    for a, b in zip(SC, SC[1:]):
        if a.f1 != b.f0:
            probs.append(f'gap/overlap between {a.name} (ends {a.f1}) and {b.name} (starts {b.f0})')
    if SC[-1].f1 != N:
        probs.append(f'last scene ends at frame {SC[-1].f1}, video has {N}')
    return probs


def pip_for(T):
    for p in PIPS:
        if p['t'][0] <= T < p['t'][1]:
            return p
    return None


def compose(sc, T, src=None, pip_img=None, pipcfg=None, last=False):
    fr = background(T).copy()
    if sc.kind == 'g':
        bgonly = fr.copy()
        sc.fn(fr, T, sc.t1 - sc.t0, sc.t0)
        if not last:
            a = e_in(prog(T, sc.t1 - 0.2, 0.2))
            if a > 0.003:
                fr = np.clip(fr.astype(np.float32) * (1 - a) + bgonly.astype(np.float32) * a + 0.5, 0, 255).astype(np.uint8)
    else:
        rc = sc.rc
        z, fx, fy = rc.zoom_at(T)
        a, s = C.rec_alpha(T, rc.t0, rc.t1, rc.fade_in, rc.fade_out)
        if a > 0.003:
            rc.view_at(T).render(fr, src, z, fx, fy, a, s)
        if rc.overlay:
            rc.overlay(fr, T, rc)
    if pip_img is not None and pipcfg:
        C.draw_pip(fr, T, pip_img, pipcfg['t'][0], pipcfg['t'][1], pipcfg.get('label'))
    C.draw_sub(fr, T)
    C.draw_progress(fr, T)
    return fr


def encoder(path):
    c = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
         '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast',
         '-crf', '15', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', path]
    return subprocess.Popen(c, stdin=subprocess.PIPE)


def render_scene(sc, outdir):
    path = f'{outdir}/seg_{sc.f0:06d}_{sc.name}.mp4'
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return path
    enc = encoder(path + '.part.mp4')
    clip, cur, pipclip, pipcur = None, None, None, None
    last = sc.f1 == N
    for k in range(sc.f1 - sc.f0):
        f = sc.f0 + k
        T = f / FPS
        src = None
        if sc.kind == 'r':
            s = sc.rc.shot_for(T)
            if s is not cur:
                if clip:
                    clip.close()
                cur = s
                key = s[4] if len(s) > 4 else 'main'
                nf = int(round(s[1] * FPS)) - int(round(s[0] * FPS))
                clip = Clip(RECS[key], s[2], s[3], nf, VIEWS[key].size)
            src = clip.next()
        pc = pip_for(T)
        pimg = None
        if pc:
            if pipcur is not pc:
                if pipclip:
                    pipclip.close()
                pipcur = pc
                n_p = int(round(pc['t'][1] * FPS)) - int(round(pc['t'][0] * FPS))
                v = VIEWS[pc.get('src', 'main')]
                pipclip = Clip(RECS[pc.get('src', 'main')], pc['raw'][0], pc['raw'][1], n_p, v.size)
                for _ in range(f - int(round(pc['t'][0] * FPS))):
                    pipclip.next()
            pimg = pipclip.next()
        enc.stdin.write(compose(sc, T, src, pimg, pc, last).tobytes())
    if clip:
        clip.close()
    if pipclip:
        pipclip.close()
    enc.stdin.close()
    enc.wait()
    os.rename(path + '.part.mp4', path)
    return path


if cmd == 'info':
    for s in SC:
        print(f'{s.name:14s} {s.kind} {s.t0:8.2f} - {s.t1:8.2f}  frames {s.f0}-{s.f1}')
    print('PROBLEMS:' if check() else 'coverage OK', *check(), sep='\n')
elif cmd == 'test':
    probs = check()
    if probs:
        print('WARNING', *probs, sep='\n  ')
    os.makedirs(os.path.join(proj, 'shots'), exist_ok=True)
    for T in [float(x) for x in sys.argv[3:]]:
        sc = [s for s in SC if s.t0 <= T < s.t1][0]
        src = pip = None
        if sc.kind == 'r':
            s = sc.rc.shot_for(T)
            key = s[4] if len(s) > 4 else 'main'
            src = still_frame(RECS[key], sc.rc.raw_time(T), VIEWS[key].size)
        pc = pip_for(T)
        if pc:
            frac = (T - pc['t'][0]) / (pc['t'][1] - pc['t'][0])
            pip = still_frame(RECS[pc.get('src', 'main')], pc['raw'][0] + frac * (pc['raw'][1] - pc['raw'][0]),
                              VIEWS[pc.get('src', 'main')].size)
        fr = compose(sc, T, src, pip, pc, sc is SC[-1])
        out = os.path.join(proj, 'shots', f'{T:07.2f}_{sc.name}.png')
        Image.fromarray(fr).save(out)
        print('wrote', out)
elif cmd == 'render':
    probs = check()
    if probs:
        print('FIX FIRST:', *probs, sep='\n  ')
        sys.exit(1)
    out = os.path.join(proj, 'segs')
    os.makedirs(out, exist_ok=True)
    names = sys.argv[3:]
    t0 = time.time()
    for sc in SC:
        if names and sc.name not in names:
            continue
        t1 = time.time()
        render_scene(sc, out)
        print(f'{sc.name} {sc.t0:.1f}-{sc.t1:.1f} done in {time.time()-t1:.0f}s (total {time.time()-t0:.0f}s)', flush=True)
    print('ALL DONE', flush=True)
elif cmd == 'mux':
    segs = sorted(os.listdir(os.path.join(proj, 'segs')))
    segs = [s for s in segs if s.endswith('.mp4') and not s.endswith('.part.mp4')]
    assert len(segs) == len(SC), f'{len(segs)} segments but {len(SC)} scenes - render everything first'
    lst = os.path.join(proj, 'concat.txt')
    open(lst, 'w').write(''.join(f"file 'segs/{s}'\n" for s in segs))
    os.makedirs(os.path.join(proj, 'out'), exist_ok=True)
    audio = os.path.join(proj, 'mix.wav') if os.path.exists(os.path.join(proj, 'mix.wav')) else os.path.join(proj, 'vo.wav')
    outp = os.path.join(proj, 'out', 'final.mp4')
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', audio, '-map', '0:v',
                           '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', outp])
    print('wrote', outp)
