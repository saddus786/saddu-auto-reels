#!/usr/bin/env python3
"""Look at a reference video the user likes: contact sheet + dominant colours + background tone -> palette.json.
python palette_from_ref.py reference.mp4 project_dir
Then VIEW the sheet yourself and describe layout/motion; edit palette.json if the automatic colours look off."""
import sys, os, json, subprocess
import numpy as np, cv2
ref, proj = sys.argv[1], sys.argv[2]
os.makedirs(proj, exist_ok=True)
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=nw=1:nk=1', ref]))
step = max(dur / 16, 0.5)
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', ref, '-vf', f'fps=1/{step:.3f},scale=368:-1,tile=4x4', '-frames:v', '1',
                       os.path.join(proj, 'reference_sheet.jpg')])
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', ref, '-vf', f'fps=1/{step:.3f},scale=160:-1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                     capture_output=True).stdout
probe = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', ref]).decode().strip().split(',')
w0, h0 = int(probe[0]), int(probe[1])
h = int(round(160 * h0 / w0 / 2)) * 2 if False else int(160 * h0 / w0)
fsz = 160 * h * 3
frames = [np.frombuffer(raw[i * fsz:(i + 1) * fsz], np.uint8).reshape(h, 160, 3) for i in range(len(raw) // fsz)]
px = np.concatenate([f.reshape(-1, 3) for f in frames]).astype(np.float32)
lum = px.mean(1)
# background tone = median of bright/dark majority
bg = np.median(px, axis=0)
sat = (px.max(1) - px.min(1))
vivid = px[sat > 60]
cols = []
if len(vivid) > 200:
    k = 5
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5)
    _, labels, centers = cv2.kmeans(vivid[::max(len(vivid) // 20000, 1)], k, None, crit, 3, cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(labels.flatten(), minlength=k)
    order = np.argsort(-cnt)
    cols = [tuple(int(x) for x in centers[i]) for i in order]
dark_bg = float(np.mean(lum)) < 110
pal = {'BG_BASE': [int(x) for x in bg], 'ACCENT_COLORS_BY_FREQUENCY': [list(c) for c in cols], 'DARK_BACKGROUND': dark_bg}
if cols:
    pal['VIOLET'] = list(cols[0])
    pal['MAGENTA'] = list(cols[1] if len(cols) > 1 else cols[0])
    pal['BLUE'] = list(cols[2] if len(cols) > 2 else cols[0])
json.dump(pal, open(os.path.join(proj, 'palette.json'), 'w'), indent=1)
print(json.dumps(pal))
print('wrote', os.path.join(proj, 'reference_sheet.jpg'), 'and palette.json')
print('NOTE: the engine is a LIGHT-background style. If DARK_BACKGROUND is true, the user probably wants a dark variant: '
      'set BG_BASE/BG_BLOBS_* in palette.json and NAVY (text) to a light colour - see references/style-guide.md')
