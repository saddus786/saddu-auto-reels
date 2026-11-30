"""Common building blocks for scene code (format-aware: landscape 1920x1080 / vertical 1080x1920).

Typical scene file:
    from common import *          # after render.py has called init()
"""
import re, math, json, os, subprocess
import numpy as np
from core import *
from core import _paste
import icons as I

# ------------------------------------------------------------------ timeline (filled by init())
TOTAL = 0.0
N_FRAMES = 0
SENT = []      # [(boundary_mid, boundary_mid_end, speech_start, speech_end)]
S0, E0, B0 = [], [], []   # speech start / end / boundary-before of sentence i
BB = []        # B0 + [TOTAL]  (BB[i1] = end of a scene covering sentences i0..i1-1)
CL = []        # clause list [(ts, te, text, sentence_idx)]
CLS = {}
BRAND = {}
CX, CY = W / 2.0, H / 2.0   # canvas centre


def init(timing_path, brand_path=None):
    global TOTAL, N_FRAMES, SENT, S0, E0, B0, BB, CL, CLS, BRAND
    t = json.load(open(timing_path))
    SENT = [tuple(x) for x in t['sent']]
    CL = [tuple(x) for x in t['cl']]
    N_FRAMES = int(t['n_frames'])
    TOTAL = N_FRAMES / FPS
    S0 = [s[2] for s in SENT]
    E0 = [s[3] for s in SENT]
    B0 = [s[0] for s in SENT]
    B0[0] = 0.0
    BB = list(B0) + [TOTAL]
    CLS = {}
    for ts, te, c, i in CL:
        CLS.setdefault(i, []).append((ts, te))
    if brand_path and os.path.exists(brand_path):
        BRAND = json.load(open(brand_path))
    return t


def cl(i, k=0):
    """start time (s) of clause k of sentence i  (clauses = the '|' parts of the subtitle line)"""
    k = min(k, len(CLS[i]) - 1)
    return CLS[i][k][0]


# ------------------------------------------------------------------ animation helpers
def pop(fr, spr, x, y, T, t0, dur=0.5, dy=34, out=None, outdur=0.3, s=1.0, mode='back', alpha=1.0, drift=0.0):
    """sprite enters at t0 (rise + slight overshoot) and optionally leaves at `out`. returns current alpha."""
    if T < t0:
        return 0.0
    p = prog(T, t0, dur)
    e = e_out(p)
    sc = s * (0.82 + 0.18 * (e_back(p, 1.6) if mode == 'back' else e))
    a = e
    yy = y + (1 - e) * dy
    if out is not None and T > out:
        q = e_in(prog(T, out, outdur))
        a *= (1 - q)
        yy -= q * 22
        sc *= (1 - 0.06 * q)
    if a <= 0.003:
        return 0.0
    blit(fr, spr, x, yy + drift, sc, a * alpha)
    return a


def bob(T, amp=8, sp=1.3, ph=0.0):
    return math.sin(T * sp + ph) * amp


def click_scale(T, tc, d=0.22):
    p = prog(T, tc, d)
    return 1 - 0.08 * math.sin(p * math.pi) if 0 < p < 1 else 1.0


def kf(T, keys):
    """smooth keyframes [(t, val), ...]"""
    if T <= keys[0][0]:
        return keys[0][1]
    for (ta, va), (tb, vb) in zip(keys, keys[1:]):
        if T <= tb:
            return va + (vb - va) * e_io((T - ta) / (tb - ta))
    return keys[-1][1]


def italic_small(txt, size=34, col=GREY):
    return text_spr(txt, size, 'SI', col)


def fs(base):
    """font-size helper: scale a landscape font size down a bit for the narrower vertical canvas"""
    return int(base * (0.86 if FORMAT == 'vertical' else 1.0))


# ------------------------------------------------------------------ subtitles
SUB_SIZE = 44 if FORMAT == 'vertical' else 40
SUB_MAXW = 880 if FORMAT == 'vertical' else 1380
SUB_BOTTOM = (H - SAFE_BOTTOM - 20) if FORMAT == 'vertical' else (H - 150)   # visible bottom edge of the pill
_SUBC = {}


def _parse(clause):
    parts = []
    for i, seg in enumerate(re.split(r'\*', clause)):
        if seg:
            parts.append((seg, i % 2 == 1))
    return parts


def sub_spr(clause):
    if clause in _SUBC:
        return _SUBC[clause]
    size = SUB_SIZE
    words = []
    for txt, hl in _parse(clause):
        for w in txt.split(' '):
            if w:
                words.append((w, hl))
    sp = size * 0.3

    def width(ws):
        return sum(text_w(w, size, 'SB' if h else 'SM') for w, h in ws) + sp * (len(ws) - 1)

    lines = [words]
    if width(words) > SUB_MAXW:
        # greedy balanced wrap, up to 3 lines
        n_lines = 2 if width(words) < SUB_MAXW * 1.9 else 3
        target = width(words) / n_lines
        lines, cur = [], []
        for wd in words:
            cur.append(wd)
            if width(cur) >= target and len(lines) < n_lines - 1:
                lines.append(cur)
                cur = []
        if cur:
            lines.append(cur)
    lw = [width(l) for l in lines]
    w = int(max(lw) + 72)
    lh = int(size * 1.45)
    h = int(lh * len(lines) + 30)
    pill = shape_spr(w, h, min(int(h / 2), 44), (24, 24, 66), None, 0, True, 22, 10, 0.28)
    out = pill.a.copy()
    oy, ox = (pill.h - h) // 2, (pill.w - w) // 2
    for li, l in enumerate(lines):
        x = ox + (w - lw[li]) / 2
        y = oy + 15 + li * lh
        for wd, hl in l:
            t = text_spr(wd, size, 'SB' if hl else 'SM', AMBER if hl else WHITE, pad=2)
            _paste(out, t.a, int(x) - 2, int(y))
            x += text_w(wd, size, 'SB' if hl else 'SM') + sp
    res = (Spr(out), h)
    _SUBC[clause] = res
    return res


def draw_sub(fr, T):
    cur = None
    for ts, te, c, i in CL:
        if ts - 0.05 <= T < te + 0.1:
            cur = (ts, te, c)
    if cur is None:
        return
    ts, te, c = cur
    p = e_out(prog(T, ts - 0.05, 0.22))
    q = e_in(prog(T, te - 0.06, 0.16))
    a = p * (1 - q)
    if a <= 0.01:
        return
    spr, h_vis = sub_spr(c)
    blit(fr, spr, W / 2, SUB_BOTTOM - h_vis / 2 + (1 - p) * 14, 1.0, a)


def sub_top():
    """y of the top edge of the tallest (3-line) subtitle: keep graphics above this."""
    return SUB_BOTTOM - int(SUB_SIZE * 1.45 * 2 + 30)


def draw_progress(fr, T):
    w = int(W * clamp(T / TOTAL))
    if w < 2:
        return
    g = np.linspace(0, 1, w, dtype=np.float32)[None, :, None]
    c0, c1 = np.array(VIOLET, np.float32), np.array(MAGENTA, np.float32)
    bar = c0 * (1 - g) + c1 * g
    reg = fr[0:6, 0:w]
    reg[:] = np.clip(reg * 0.15 + bar * 0.85, 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ recordings (RecView)
def probe_size(path):
    p = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                        '-of', 'csv=p=0', path], capture_output=True, text=True)
    w, h = [int(x) for x in p.stdout.strip().split(',')[:2]]
    return w, h


class RecView:
    """Places a screen recording on the canvas and maps source coordinates to canvas coordinates.
    landscape + 16:9 source  -> full-bleed (zoom with z,fx,fy)
    landscape + other        -> centred card
    vertical  + landscape src-> rounded card (cover crop; use z,fx,fy to zoom on the interesting part)
    vertical  + portrait src -> tall rounded card (whole phone screen)
    Coordinates (x,y) used in overlays are *decoded-source* pixels: view.size == frame size you decode & measure."""

    def __init__(self, src_w, src_h):
        ar = src_w / src_h
        scale = min(1.0, 1920.0 / max(src_w, src_h))
        self.sw, self.sh = int(src_w * scale) // 2 * 2, int(src_h * scale) // 2 * 2
        self.size = (self.sw, self.sh)
        self.full = False
        if FORMAT == 'landscape':
            if abs(ar - 16 / 9) < 0.06:
                self.full = True
                self.cw, self.ch, self.cx, self.cy = W, H, W / 2, H / 2
            else:
                self.ch = H - 200
                self.cw = int(min(self.ch * ar, W - 100))
                self.cx, self.cy = W / 2, H / 2 - 20
        else:
            if ar > 1.2:
                self.cw = W - 80
                self.ch = int(self.cw * 0.86)
                self.cx, self.cy = W / 2, 830
            else:
                self.ch = 1180
                self.cw = int(min(self.ch * ar, W - 120))
                self.cx, self.cy = W / 2, 860
        self.cw, self.ch = int(self.cw), int(self.ch)

    def _crop(self, z, fx, fy):
        car = self.cw / self.ch
        sar = self.sw / self.sh
        if sar >= car:
            bh, bw = self.sh, self.sh * car
        else:
            bw, bh = self.sw, self.sw / car
        w, h = bw / max(z, 1.0), bh / max(z, 1.0)
        fx = self.sw / 2 if fx is None else fx
        fy = self.sh / 2 if fy is None else fy
        x0 = clamp(fx - w / 2, 0, self.sw - w)
        y0 = clamp(fy - h / 2, 0, self.sh - h)
        return x0, y0, w, h

    def map(self, x, y, z=1.0, fx=None, fy=None):
        x0, y0, w, h = self._crop(z, fx, fy)
        k = self.cw / w
        return self.cx - self.cw / 2 + (x - x0) * k, self.cy - self.ch / 2 + (y - y0) * k

    def render(self, fr, src, z=1.0, fx=None, fy=None, a=1.0, s=1.0):
        x0, y0, w, h = self._crop(z, fx, fy)
        k = self.cw / w
        M = np.array([[k, 0, -x0 * k], [0, k, -y0 * k]], dtype=np.float64)
        crop = cv2.warpAffine(src, M, (self.cw, self.ch), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        if self.full:
            if a >= 0.999 and abs(s - 1) < 1e-4:
                fr[:] = crop
                return
            Ms = np.array([[s, 0, W * (1 - s) / 2], [0, s, H * (1 - s) / 2]], dtype=np.float64)
            wr = cv2.warpAffine(crop, Ms, (W, H), flags=cv2.INTER_LINEAR)
            mk = cv2.warpAffine(np.full((H, W), 255, np.uint8), Ms, (W, H), flags=cv2.INTER_LINEAR)
            m = (mk.astype(np.float32) / 255.0 * a)[..., None]
            fr[:] = np.clip(fr * (1 - m) + wr * m + 0.5, 0, 255).astype(np.uint8)
            return
        # card: rounded mask + shadow
        r = 30
        mk = np.zeros((self.ch, self.cw), np.uint8)
        cv2.rectangle(mk, (r, 0), (self.cw - 1 - r, self.ch - 1), 255, -1)
        cv2.rectangle(mk, (0, r), (self.cw - 1, self.ch - 1 - r), 255, -1)
        for (px, py) in ((r, r), (self.cw - 1 - r, r), (r, self.ch - 1 - r), (self.cw - 1 - r, self.ch - 1 - r)):
            cv2.circle(mk, (px, py), r, 255, -1, cv2.LINE_AA)
        mk = cv2.GaussianBlur(mk, (0, 0), 0.8)
        rgba = np.dstack([crop.astype(np.float32) * (mk[..., None] / 255.0), mk]).astype(np.uint8)
        sh = shape_spr(self.cw, self.ch, r, WHITE, None, 0, True, 40, 20, 0.30)
        blit(fr, sh, self.cx, self.cy, s, a)
        blit(fr, Spr(rgba), self.cx, self.cy, s, a)


def rec_alpha(T, t_in, t_out, fade_in=True, fade_out=True):
    a, s = 1.0, 1.0
    if fade_in:
        p = e_out(prog(T, t_in, 0.4))
        a *= p
        s *= 0.95 + 0.05 * p
    if fade_out:
        q = e_in(prog(T, t_out - 0.3, 0.3))
        a *= (1 - q)
        s *= 1 - 0.04 * q
    return a, s


def zinfo(T, keys):
    """zoom keyframes [(t, z, fx, fy), ...] -> (z, fx, fy) at T"""
    return (kf(T, [(t, z) for t, z, _, _ in keys]), kf(T, [(t, x) for t, _, x, _ in keys]),
            kf(T, [(t, y) for t, _, _, y in keys]))


# ------------------------------------------------------------------ overlays on recordings
def step_ui(fr, T, t0, n, label, tag=None, t1=None):
    """'STEP n | label' chips at the top (+ optional tag chip)."""
    p = e_out(prog(T, t0, 0.45))
    q = e_in(prog((T), (t1 or 1e9) - 0.3, 0.3)) if t1 else 0
    a = p * (1 - q)
    if a <= 0.01:
        return
    y = 70 if FORMAT == 'landscape' else SAFE_TOP + 30
    sp = chip(f'STEP {n}', 26, MAGENTA, WHITE, 'B', 22, 9, shadow=True)
    lb = chip(label, 28, WHITE, NAVY, 'B', 26, 10, shadow=True)
    x = 70 + (1 - p) * -40 if FORMAT == 'landscape' else 40 + (1 - p) * -40
    blit(fr, sp, x + sp.w / 2, y, 1, a)
    blit(fr, lb, x + sp.w + 6 + lb.w / 2, y, 1, a)
    if tag:
        tg = chip(tag, 26, MAGENTA, WHITE, 'B', 26, 10, shadow=True)
        if FORMAT == 'landscape':
            blit(fr, tg, W - 70 - tg.w / 2 + (1 - p) * 40, y, 1, a)
        else:
            blit(fr, tg, W / 2, y + 66, 1, a)


def callout(fr, T, t0, t1, txt, x, y, color=MAGENTA, icon=None, size=28):
    a = e_out(prog(T, t0, 0.35)) * (1 - e_in(prog(T, t1 - 0.25, 0.25)))
    if a <= 0.01:
        return
    c = chip(txt, size, color, WHITE, 'B', 26, 11, shadow=True, icon=icon)
    blit(fr, c, x, y + (1 - a) * 14, 1.0, a)


def ring_pulse(fr, T, t0, t1, x, y, r=46, color=MAGENTA):
    if not (t0 <= T <= t1):
        return
    a = e_out(prog(T, t0, 0.2)) * (1 - e_in(prog(T, t1 - 0.2, 0.2)))
    ph = ((T - t0) * 1.15) % 1.0
    ring(fr, x, y, r + ph * 26, a * (1 - ph) * 0.9 + 0.1 * a, color, 5)
    ring(fr, x, y, r * 0.78, a, color, 5)


def typed_bar(fr, T, t0, t1, text, y=None, label=None, width=None):
    """big search/typing bar that types `text` between t0 and t1 (makes tiny typing in a recording readable)."""
    y = y if y is not None else (190 if FORMAT == 'landscape' else SAFE_TOP + 170)
    a = e_out(prog(T, t0 - 0.3, 0.35)) * (1 - e_in(prog(T, t1 + 1.0, 0.3)))
    if a <= 0.01:
        return
    w = width or (1150 if FORMAT == 'landscape' else W - 100)
    bar = shape_spr(w, 92, 46, WHITE, (216, 190, 250), 3, True, 30, 14, 0.22)
    blit(fr, bar, W / 2, y, 1, a)
    blit(fr, I.search(46, MAGENTA), W / 2 - w / 2 + 62, y, 1, a)
    n = int(len(text) * e_io(prog(T, t0, t1 - t0)) + 0.5)
    if n > 0:
        t = text_spr(text[:n], 40 if FORMAT == 'landscape' else 34, 'M', NAVY)
        blit(fr, t, W / 2 - w / 2 + 120 + t.w / 2, y, 1, a)
        if int(T * 3) % 2 == 0 and T < t1 + 0.6:
            x = W / 2 - w / 2 + 120 + t.w + 6
            cv2.line(fr, (int(x), int(y - 24)), (int(x), int(y + 24)), MAGENTA, 3, cv2.LINE_AA)
    if label:
        c = chip(label, 24, MAGENTA, WHITE, 'B', 22, 6, shadow=False)
        blit(fr, c, W / 2, y + 72, 1, a)


def crumbs(fr, T, items, times, y=None, t_end=None):
    """breadcrumb 'A > B > C' chips; chip k turns active at times[k]."""
    y = y if y is not None else (160 if FORMAT == 'landscape' else SAFE_TOP + 140)
    ws = [chip(it, 28, WHITE, NAVY, 'B', 24, 10).w for it in items]
    tot = sum(ws) + 56 * (len(items) - 1)
    x = W / 2 - tot / 2
    for k, it in enumerate(items):
        ta = times[k]
        act = T >= ta
        c = chip(it, 28, MAGENTA if act else WHITE, WHITE if act else NAVY, 'B', 24, 10)
        a = e_out(prog(T, ta - 0.4, 0.35)) * (1 - e_in(prog(T, (t_end or 1e9) - 0.3, 0.3)))
        blit(fr, c, x + ws[k] / 2, y + (1 - a) * 12, 1.0 + (0.04 if act and T < ta + 0.3 else 0), a)
        x += ws[k]
        if k < len(items) - 1:
            cx_ = int(x + 28)
            ov = fr[int(y) - 14:int(y) + 14, cx_ - 12:cx_ + 12]
            o2 = ov.copy()
            cv2.polylines(o2, [np.array([[6, 4], [16, 14], [6, 24]], np.int32)], False, MAGENTA, 4, cv2.LINE_AA)
            cv2.addWeighted(o2, a, ov, 1 - a, 0, ov)
        x += 56 if k < len(items) - 1 else 0


def cursor_to(fr, T, pts, size=56, alpha=1.0):
    """animated cursor along [(t, x, y), ...]"""
    if T < pts[0][0] - 0.3:
        return None
    x, y = pts[0][1], pts[0][2]
    for (ta, xa, ya), (tb, xb, yb) in zip(pts, pts[1:]):
        if T >= tb:
            x, y = xb, yb
        elif T >= ta:
            p = e_io(prog(T, ta, tb - ta))
            x, y = lerp(xa, xb, p), lerp(ya, yb, p)
            break
    a = e_out(prog(T, pts[0][0] - 0.3, 0.3)) * alpha
    blit(fr, I.cursor(size), x + size * 0.18, y + size * 0.3, 1, a)
    return x, y


def draw_pip(fr, T, img, t0, t1, label, x=None, y=None, w=336):
    """small picture-in-picture window of a recording (e.g. 'zipping in background')."""
    if img is None:
        return
    a = e_out(prog(T, t0 + 0.3, 0.5)) * (1 - e_in(prog(T, t1 - 0.4, 0.4)))
    if a <= 0.01:
        return
    h = int(w * img.shape[0] / img.shape[1])
    x = x if x is not None else (W - 220 if FORMAT == 'landscape' else W / 2)
    y = y if y is not None else (175 if FORMAT == 'landscape' else SAFE_TOP + 120)
    card = shape_spr(w + 16, h + 16, 22, WHITE, None, 0, True, 26, 12, 0.2)
    blit(fr, card, x, y, 1, a)
    small = cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)
    mk = np.zeros((h, w), np.uint8)
    cv2.rectangle(mk, (14, 0), (w - 15, h - 1), 255, -1)
    cv2.rectangle(mk, (0, 14), (w - 1, h - 15), 255, -1)
    for (cx, cy) in ((14, 14), (w - 15, 14), (14, h - 15), (w - 15, h - 15)):
        cv2.circle(mk, (cx, cy), 14, 255, -1, cv2.LINE_AA)
    mk = cv2.GaussianBlur(mk, (0, 0), 0.8)
    rgba = np.dstack([small.astype(np.float32) * (mk[..., None] / 255.0), mk]).astype(np.uint8)
    blit(fr, Spr(rgba), x, y, 1, a)
    if label:
        blit(fr, chip(label, 24, NAVY, WHITE, 'B', 20, 8, shadow=True), x, y + h / 2 + 46, 1, a)


# ------------------------------------------------------------------ brand outro
def outro_card(fr, T, t0, brand=None, logo='monogram', cy=None):
    """Standard end card: logo/monogram, brand name, CTA line, phone number, WhatsApp + Call buttons, services line.
    brand keys: name, cta ("Message ya call karo"), phone, services[], monogram{letter,color}.
    Everything is optional; only what exists in brand.json is drawn."""
    b = brand or BRAND or {}
    v = FORMAT == 'vertical'
    cy = cy if cy is not None else (H * 0.30 if v else 215)
    gap = lambda a_, b_: b_ if not v else a_
    if logo == 'monogram':
        m = b.get('monogram', {})
        col = tuple(m.get('color', RED))
        pop(fr, I.monogram(m.get('letter', (b.get('name', 'B')[:1]).upper()), col, 200 if v else 190), W / 2, cy, T, t0, dur=0.6)
    else:
        pop(fr, I.logo_circle(240 if v else 200), W / 2, cy, T, t0, dur=0.6)
    y = cy + (170 if v else 135)
    if b.get('name'):
        Line([(b['name'], [VIOLET, MAGENTA])], fs(64)).draw(fr, W / 2, y, T, t0 + 0.25, mode='pop')
        y += 95 if v else 90
    if b.get('cta'):
        Line([(b['cta'], None)], fs(58)).draw(fr, W / 2, y, T, t0 + 0.5, mode='pop')
        y += 100 if v else 95
    if b.get('phone'):
        pop(fr, text_spr(b['phone'], 96 if v else 84, 'B', grad=(VIOLET, MAGENTA), angle=10), W / 2, y, T, t0 + 0.8, mode='back')
        y += 115
        wa = chip('WhatsApp', 34, (37, 211, 102), WHITE, 'B', 34, 16, icon=I.whatsapp(46), shadow=True)
        ca = chip('Call', 34, BLUE, WHITE, 'B', 50, 16, icon=I.phone_call(46, BLUE), shadow=True)
        dx = 190 if v else 175
        pop(fr, wa, W / 2 - dx, y, T, t0 + 1.2, dy=30)
        pop(fr, ca, W / 2 + dx, y, T, t0 + 1.35, dy=30)
        y += 95
    sv = b.get('services')
    if sv:
        txt = '  ·  '.join(sv)
        size = 24
        while text_w(txt, size, 'R') > W - 120 and size > 14:
            size -= 1
        if text_w(txt, size, 'R') > W - 120:
            half = len(sv) // 2
            for k, part in enumerate(('  ·  '.join(sv[:half]), '  ·  '.join(sv[half:]))):
                pop(fr, text_spr(part, 24, 'R', GREY), W / 2, y + k * 36, T, t0 + 1.7)
        else:
            pop(fr, text_spr(txt, size, 'R', GREY), W / 2, y, T, t0 + 1.7)
