#!/usr/bin/env python3
"""Timestamped contact sheet of a video, to read what happens when (use before mapping recordings to the script).
python make_sheets.py video.mp4 out.jpg [--start 0] [--dur 100] [--step 5] [--cols 5] [--w 480]"""
import argparse, subprocess
ap = argparse.ArgumentParser()
ap.add_argument('video'); ap.add_argument('out')
ap.add_argument('--start', type=float, default=0); ap.add_argument('--dur', type=float, default=100)
ap.add_argument('--step', type=float, default=5); ap.add_argument('--cols', type=int, default=5)
ap.add_argument('--w', type=int, default=480)
a = ap.parse_args()
n = int(a.dur / a.step) + 1
rows = (n + a.cols - 1) // a.cols
vf = (f"fps=1/{a.step},scale={a.w}:-1,drawtext=text='%{{pts\\:flt\\:{a.start}}}':x=8:y=6:fontsize=26:fontcolor=yellow:"
      f"box=1:boxcolor=black@0.7,tile={a.cols}x{rows}")
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-ss', str(a.start), '-t', str(a.dur), '-i', a.video, '-vf', vf,
                       '-frames:v', '1', a.out])
print('wrote', a.out, f'(tiles every {a.step}s from {a.start}s, row-major)')
