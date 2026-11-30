import numpy as np, cv2, math, functools, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

import os, json

# ---------- format / config (set env BEFORE importing the engine) ----------
FORMAT = os.environ.get('VIDEO_FORMAT', 'landscape')          # 'landscape' (1920x1080) | 'vertical' (1080x1920 reel)
if FORMAT == 'vertical':
    W, H = 1080, 1920
    SAFE_TOP, SAFE_BOTTOM = 150, 250                          # keep text out of these bands
else:
    W, H = 1920, 1080
    SAFE_TOP, SAFE_BOTTOM = 40, 60
FPS = int(os.environ.get('VIDEO_FPS', '30'))
_HERE = os.path.dirname(os.path.abspath(__file__))
FD = (os.environ.get('VIDEO_FONTS') or os.path.join(_HERE, '..', '..', 'assets', 'fonts')) + '/'
if not os.path.exists(FD + 'Poppins-Bold.ttf'):
    FD = '/usr/share/fonts/truetype/google-fonts/'
FONTS = {'B': 'Poppins-Bold.ttf', 'M': 'Poppins-Medium.ttf', 'R': 'Poppins-Regular.ttf',
         'L': 'Poppins-Light.ttf', 'I': 'Poppins-Italic.ttf', 'SI': 'Lora-Italic-Variable.ttf',
         'SM': 'Poppins-Medium.ttf', 'SB': 'Poppins-Bold.ttf'}      # SM/SB = subtitle fonts (override for Devanagari etc.)
for _k, _e in (('SM', 'VIDEO_SUBFONT_M'), ('SB', 'VIDEO_SUBFONT_B')):
    if os.environ.get(_e):
        FONTS[_k] = os.environ[_e]

# ---------- palette ----------
NAVY = (28, 27, 74)
INK = (38, 36, 84)
GREY = (118, 116, 150)
VIOLET = (122, 47, 208)
MAGENTA = (194, 30, 143)
BLUE = (59, 91, 255)
GREEN = (30, 184, 120)
RED = (234, 56, 78)
ORANGE = (217, 119, 87)
AMBER = (255, 176, 46)
WHITE = (255, 255, 255)
LILAC = (238, 232, 252)
GRAD_BRAND = [VIOLET, MAGENTA]
GRAD_COOL = [(110, 60, 220), BLUE, (24, 180, 140)]
BG_BASE = (246, 244, 252)
BG_BLOBS_A = [(0.12, 0.15, 0.30, 0.34, (214, 190, 250), 0.85), (0.80, 0.85, 0.34, 0.32, (250, 196, 226), 0.70),
              (0.55, 0.40, 0.22, 0.22, (206, 214, 255), 0.55)]
BG_BLOBS_B = [(0.88, 0.12, 0.30, 0.30, (196, 214, 255), 0.80), (0.20, 0.88, 0.32, 0.30, (226, 200, 252), 0.75),
              (0.60, 0.62, 0.20, 0.24, (255, 214, 236), 0.45)]
_pal = os.environ.get('VIDEO_PALETTE')           # palette.json: override any colour constant above
if _pal and os.path.exists(_pal):
    _p = json.load(open(_pal))
    for _k, _v in _p.items():
        if _k in ('BG_BLOBS_A', 'BG_BLOBS_B'):
            globals()[_k] = [(a, b, c, d, tuple(col), e) for a, b, c, d, col, e in _v]
        elif _k in ('GRAD_BRAND', 'GRAD_COOL'):
            globals()[_k] = [tuple(c) for c in _v]
        elif _k in globals() and not _k.startswith('_') and isinstance(_v, list):
            globals()[_k] = tuple(_v)
    if 'GRAD_BRAND' not in _p:
        GRAD_BRAND = [VIOLET, MAGENTA]


@functools.lru_cache(None)
def font(w, size):
    p = FONTS[w]
    return ImageFont.truetype(p if os.path.isabs(p) else FD + p, int(size))


# ---------- easing ----------
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def prog(t, t0, d):
    if d <= 0:
        return 1.0 if t >= t0 else 0.0
    return clamp((t - t0) / d)


def e_out(x): return 1 - (1 - x) ** 3
def e_out5(x): return 1 - (1 - x) ** 5
def e_io(x): return x * x * (3 - 2 * x)
def e_in(x): return x * x * x


def e_back(x, s=1.5):
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


def lerp(a, b, x): return a + (b - a) * x


# ---------- sprites ----------
class Spr:
    __slots__ = ('a', 'w', 'h')

    def __init__(self, a):
        self.a = np.ascontiguousarray(a)
        self.h, self.w = a.shape[:2]


def from_pil(im):
    arr = np.asarray(im.convert('RGBA')).astype(np.float32)
    al = arr[..., 3:4] / 255.0
    arr[..., :3] *= al
    return Spr(arr.astype(np.uint8))


def blit(dst, spr, x, y, s=1.0, alpha=1.0, rot=0.0, sx=None, sy=None):
    """Draw sprite centered at (x,y)."""
    if alpha <= 0.004 or spr is None:
        return
    w, h = spr.w, spr.h
    sxx = s if sx is None else sx
    syy = s if sy is None else sy
    if sxx <= 0.001 or syy <= 0.001:
        return
    if rot == 0 and sxx == 1.0 and syy == 1.0:
        tx = x - w / 2.0
        ty = y - h / 2.0
        ix, iy = int(math.floor(tx)), int(math.floor(ty))
        fx, fy = tx - ix, ty - iy
        if (fx < 0.03 or fx > 0.97) and (fy < 0.03 or fy > 0.97):
            ix += 1 if fx > 0.97 else 0
            iy += 1 if fy > 0.97 else 0
            x0, y0, x1, y1 = max(ix, 0), max(iy, 0), min(ix + w, W), min(iy + h, H)
            if x1 <= x0 or y1 <= y0:
                return
            sp = spr.a[y0 - iy:y1 - iy, x0 - ix:x1 - ix]
            _mix(dst, sp, x0, y0, x1, y1, alpha)
            return
        bw, bh = w + 2, h + 2
        cx0, cy0 = max(ix - 1, 0), max(iy - 1, 0)
        cx1, cy1 = min(ix + w + 1, W), min(iy + h + 1, H)
        if cx1 <= cx0 or cy1 <= cy0:
            return
        M = np.array([[1, 0, tx - cx0], [0, 1, ty - cy0]], dtype=np.float64)
    else:
        if rot == 0:
            bw, bh = w * sxx, h * syy
        else:
            c, sn = abs(math.cos(rot)), abs(math.sin(rot))
            bw, bh = w * sxx * c + h * syy * sn, w * sxx * sn + h * syy * c
        cx0 = max(int(math.floor(x - bw / 2)) - 1, 0)
        cy0 = max(int(math.floor(y - bh / 2)) - 1, 0)
        cx1 = min(int(math.ceil(x + bw / 2)) + 1, W)
        cy1 = min(int(math.ceil(y + bh / 2)) + 1, H)
        if cx1 <= cx0 or cy1 <= cy0:
            return
        cr, sr = math.cos(rot), math.sin(rot)
        M = np.array([[cr * sxx, -sr * syy, 0], [sr * sxx, cr * syy, 0]], dtype=np.float64)
        M[0, 2] = (x - cx0) - (M[0, 0] * (w / 2.0) + M[0, 1] * (h / 2.0))
        M[1, 2] = (y - cy0) - (M[1, 0] * (w / 2.0) + M[1, 1] * (h / 2.0))
    wr = cv2.warpAffine(spr.a, M, (cx1 - cx0, cy1 - cy0), flags=cv2.INTER_LINEAR,
                        borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    _mix(dst, wr, cx0, cy0, cx1, cy1, alpha)


def _mix(dst, sp, x0, y0, x1, y1, alpha):
    reg = dst[y0:y1, x0:x1]
    a = sp[..., 3:4].astype(np.float32) * (alpha / 255.0)
    out = reg.astype(np.float32) * (1.0 - a) + sp[..., :3].astype(np.float32) * alpha
    reg[:] = np.clip(out + 0.5, 0, 255).astype(np.uint8)


# ---------- drawing helpers (PIL, supersampled) ----------
SS = 3


def _grad(w, h, cols, angle=0.0):
    """linear gradient image float (h,w,3) over list of colors; angle deg (0 = left->right)."""
    xs = np.linspace(-1, 1, w, dtype=np.float32)[None, :]
    ys = np.linspace(-1, 1, h, dtype=np.float32)[:, None]
    a = math.radians(angle)
    t = (xs * math.cos(a) * (w / max(w, h)) + ys * math.sin(a) * (h / max(w, h)))
    t = (t - t.min()) / max(t.max() - t.min(), 1e-6)
    cols = np.array(cols, dtype=np.float32)
    n = len(cols) - 1
    idx = np.minimum((t * n).astype(int), n - 1) if n >= 1 else np.zeros_like(t, dtype=int)
    if n == 0:
        return np.broadcast_to(cols[0], (h, w, 3)).copy()
    f = (t * n - idx)[..., None]
    return cols[idx] * (1 - f) + cols[idx + 1] * f


def _fill_to_img(w, h, fill, angle=0.0):
    if isinstance(fill, list):
        g = _grad(w, h, fill, angle)
        return Image.fromarray(g.astype(np.uint8), 'RGB')
    return Image.new('RGB', (w, h), tuple(fill[:3]))


@functools.lru_cache(None)
def shape_spr(w, h, r, fill=WHITE, border=None, bw=0, shadow=True, blur=26, dy=14, sa=0.16,
              angle=35.0, opacity=1.0, shcol=(60, 40, 140)):
    """rounded rectangle sprite, centered. fill: color tuple or tuple-of-tuples gradient."""
    if isinstance(fill, tuple) and len(fill) and isinstance(fill[0], tuple):
        fill = list(fill)
    pad = int(blur * 2.2 + dy + 4) if shadow else 3
    cw, ch = w + 2 * pad, h + 2 * pad
    big = SS
    m = Image.new('L', (cw * big, ch * big), 0)
    ImageDraw.Draw(m).rounded_rectangle([pad * big, pad * big, (pad + w) * big - 1, (pad + h) * big - 1],
                                        radius=r * big, fill=255)
    canvas = Image.new('RGBA', (cw * big, ch * big), (0, 0, 0, 0))
    if shadow:
        sh = m.filter(ImageFilter.GaussianBlur(blur * big / 2))
        sh = sh.resize((cw, ch), Image.LANCZOS)
        sha = Image.new('RGBA', (cw, ch), shcol + (0,))
        sa_arr = (np.asarray(sh).astype(np.float32) * sa)
        sa_arr = np.roll(sa_arr, dy, axis=0)
        sha.putalpha(Image.fromarray(sa_arr.astype(np.uint8)))
        base = sha
    else:
        base = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    fimg = _fill_to_img(w * big, h * big, fill, angle)
    layer = Image.new('RGB', (cw * big, ch * big), (255, 255, 255))
    layer.paste(fimg, (pad * big, pad * big))
    if border is not None and bw > 0:
        inner = Image.new('L', (cw * big, ch * big), 0)
        ImageDraw.Draw(inner).rounded_rectangle(
            [(pad + bw) * big, (pad + bw) * big, (pad + w - bw) * big - 1, (pad + h - bw) * big - 1],
            radius=max(r - bw, 1) * big, fill=255)
        bimg = Image.new('RGB', layer.size, tuple(border[:3]))
        layer = Image.composite(layer, bimg, inner)
    shp = layer.resize((cw, ch), Image.LANCZOS).convert('RGBA')
    mk = m.resize((cw, ch), Image.LANCZOS)
    if opacity < 1:
        mk = mk.point(lambda v: int(v * opacity))
    shp.putalpha(mk)
    base.alpha_composite(shp)
    return from_pil(base)


def _text_size(txt, f):
    l, t, r, b = f.getbbox(txt)
    return f.getlength(txt), t, b


@functools.lru_cache(None)
def text_spr(txt, size, wt='B', color=NAVY, grad=None, angle=0.0, shadow=None, pad=6):
    """single-line text sprite. grad: tuple of colors or None."""
    f = font(wt, size * SS)
    tw, t, b = _text_size(txt, f)
    asc, desc = f.getmetrics()
    w = int(tw) + pad * 2 * SS
    h = asc + desc + pad * 2 * SS
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).text((pad * SS, pad * SS), txt, font=f, fill=255)
    if grad:
        g = _fill_to_img(w, h, list(grad), angle)
    else:
        g = Image.new('RGB', (w, h), tuple(color[:3]))
    im = g.convert('RGBA')
    im.putalpha(m)
    im = im.resize((max(w // SS, 1), max(h // SS, 1)), Image.LANCZOS)
    if shadow:
        sh = Image.new('RGBA', im.size, shadow[:3] + (0,))
        al = im.split()[3].filter(ImageFilter.GaussianBlur(3)).point(lambda v: int(v * shadow[3] / 255))
        sh.putalpha(al)
        out = Image.new('RGBA', im.size, (0, 0, 0, 0))
        out.alpha_composite(sh, (0, 4))
        out.alpha_composite(im)
        im = out
    return from_pil(im)


def text_w(txt, size, wt='B'):
    return font(wt, size).getlength(txt)


class Line:
    """a line made of styled words; every word is its own sprite so it can be animated."""

    def __init__(self, parts, size, wt='B', gap=0.28, color=NAVY):
        # parts: list of (text, style) ; style: None | color tuple | ('g', (c1,c2..)) | dict(wt=..,color=..)
        self.items = []
        words = []
        for p in parts:
            txt, st = (p, None) if isinstance(p, str) else p
            for wd in txt.split(' '):
                if wd:
                    words.append((wd, st))
        x = 0.0
        sp = size * gap
        for wd, st in words:
            wtt, col, grad = wt, color, None
            if isinstance(st, dict):
                wtt = st.get('wt', wt)
                col = st.get('color', color)
                grad = st.get('grad')
            elif isinstance(st, tuple) and len(st) == 3 and isinstance(st[0], int):
                col = st
            elif isinstance(st, list):
                grad = tuple(st)
            spr = text_spr(wd, size, wtt, col, grad)
            adv = text_w(wd, size, wtt)
            self.items.append((spr, x + adv / 2.0))
            x += adv + sp
        self.w = x - sp
        self.h = size * 1.5
        self.size = size

    def draw(self, dst, cx, cy, t=99.0, t0=0.0, stag=0.07, dur=0.45, rise=26, mode='up', alpha=1.0, scale=1.0):
        for i, (spr, off) in enumerate(self.items):
            p = prog(t, t0 + i * stag, dur)
            if p <= 0:
                continue
            e = e_out(p)
            px = cx + (off - self.w / 2.0) * scale
            py = cy
            sc = scale
            if mode == 'up':
                py += (1 - e) * rise
            elif mode == 'pop':
                sc = scale * (0.6 + 0.4 * e_back(p, 1.8))
            elif mode == 'down':
                py -= (1 - e) * rise
            blit(dst, spr, px, py, sc, alpha * e)


def para(lines, size, wt='B', color=NAVY, grad=None, lh=1.22, align='center'):
    sprs = [text_spr(l, size, wt, color, grad) for l in lines]
    w = max(s.w for s in sprs)
    h = int(size * lh * (len(sprs) - 1)) + sprs[-1].h
    im = np.zeros((h, w, 4), np.uint8)
    sp = Spr(im)
    for i, s in enumerate(sprs):
        ox = (w - s.w) // 2 if align == 'center' else 0
        oy = int(i * size * lh)
        h2 = min(s.h, h - oy)
        reg = im[oy:oy + h2, ox:ox + s.w]
        a = s.a[:h2].astype(np.float32)
        ra = reg.astype(np.float32)
        out = ra * (1 - a[..., 3:4] / 255.0) + a
        reg[:] = np.clip(out, 0, 255).astype(np.uint8)
    return sp


@functools.lru_cache(None)
def chip(txt, size=30, bg=WHITE, fg=NAVY, wt='M', padx=26, pady=12, border=None, shadow=True, icon=None,
         grad=None, blur=18, dy=8, sa=0.14):
    t = text_spr(txt, size, wt, fg)
    iw = (icon.w + 10) if icon is not None else 0
    w = t.w + iw + padx * 2 - 12
    h = int(size * 1.5) + pady * 2 - 6
    bgc = bg if grad is None else tuple(grad)
    b = shape_spr(int(w), int(h), int(h / 2), bgc, border, 2 if border else 0, shadow, blur, dy, sa)
    out = b.a.copy()
    cy = b.h // 2
    x = (b.w - int(w)) // 2 + padx - 6
    if icon is not None:
        _paste(out, icon.a, x, cy - icon.h // 2)
        x += icon.w + 10
    _paste(out, t.a, x - 6, cy - t.h // 2)
    return Spr(out)


def _paste(dst, src, x, y):
    h, w = src.shape[:2]
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + w, dst.shape[1]), min(y + h, dst.shape[0])
    if x1 <= x0 or y1 <= y0:
        return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    d = dst[y0:y1, x0:x1].astype(np.float32)
    out = d * (1 - s[..., 3:4] / 255.0) + s
    dst[y0:y1, x0:x1] = np.clip(out, 0, 255).astype(np.uint8)


# ---------- background ----------
def _make_plate(specs, size, base):
    pw, ph = size
    img = np.zeros((ph, pw, 3), np.float32)
    img[:] = base
    ys, xs = np.mgrid[0:ph, 0:pw].astype(np.float32)
    for (cx, cy, rx, ry, col, a) in specs:
        d = ((xs - cx * pw) / (rx * pw)) ** 2 + ((ys - cy * ph) / (ry * ph)) ** 2
        m = np.exp(-d * 1.6)[..., None] * a
        img = img * (1 - m) + np.array(col, np.float32) * m
    return img.astype(np.uint8)


_PLATES = {}


def background(t, tint=0):
    """soft drifting pastel gradient plate (light premium background)."""
    mx, my = int(W * 0.25), int(H * 0.2)
    if not _PLATES:
        size = (W + 2 * mx, H + 2 * my)
        _PLATES['a'] = _make_plate(BG_BLOBS_A, size, BG_BASE)
        _PLATES['b'] = _make_plate(BG_BLOBS_B, size, BG_BASE)
    pa, pb = _PLATES['a'], _PLATES['b']
    ax = int(mx + 0.6 * mx * math.sin(t * 0.21)); ay = int(my + 0.6 * my * math.cos(t * 0.17))
    bx = int(mx + 0.6 * mx * math.cos(t * 0.19 + 1.3)); by = int(my + 0.6 * my * math.sin(t * 0.23 + 0.7))
    A = pa[ay:ay + H, ax:ax + W]
    B = pb[by:by + H, bx:bx + W]
    return cv2.addWeighted(A, 0.55, B, 0.45, 0)


# ---------- misc overlays ----------
def ring(dst, x, y, r, alpha=1.0, color=MAGENTA, th=5):
    x0, y0 = int(max(x - r - th - 3, 0)), int(max(y - r - th - 3, 0))
    x1, y1 = int(min(x + r + th + 3, W)), int(min(y + r + th + 3, H))
    if x1 <= x0 or y1 <= y0 or alpha <= 0.01:
        return
    reg = dst[y0:y1, x0:x1]
    ov = reg.copy()
    cv2.circle(ov, (int(round((x - x0) * 16)), int(round((y - y0) * 16))), int(r * 16), color[::-1][::-1],
               th, cv2.LINE_AA, 4)
    cv2.addWeighted(ov, alpha, reg, 1 - alpha, 0, reg)


def rect_outline(dst, cx, cy, w, h, alpha=1.0, color=MAGENTA, th=5, r=16):
    x0, y0 = int(max(cx - w / 2 - th - 4, 0)), int(max(cy - h / 2 - th - 4, 0))
    x1, y1 = int(min(cx + w / 2 + th + 4, W)), int(min(cy + h / 2 + th + 4, H))
    if x1 <= x0 or y1 <= y0 or alpha <= 0.01:
        return
    sc = 3
    mk = np.zeros(((y1 - y0) * sc, (x1 - x0) * sc), np.uint8)
    rx0, ry0 = (cx - w / 2 - x0) * sc, (cy - h / 2 - y0) * sc
    rx1, ry1 = (cx + w / 2 - x0) * sc, (cy + h / 2 - y0) * sc
    _rr(mk, rx0, ry0, rx1, ry1, r * sc, 255, th * sc)
    mk = cv2.resize(mk, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    reg = dst[y0:y1, x0:x1]
    a = (mk.astype(np.float32) / 255.0 * alpha)[..., None]
    reg[:] = np.clip(reg * (1 - a) + np.array(color, np.float32) * a, 0, 255).astype(np.uint8)


def _rr(img, x0, y0, x1, y1, r, val, th):
    x0, y0, x1, y1, r = int(x0), int(y0), int(x1), int(y1), int(r)
    r = max(min(r, (x1 - x0) // 2, (y1 - y0) // 2), 1)
    cv2.line(img, (x0 + r, y0), (x1 - r, y0), val, th)
    cv2.line(img, (x0 + r, y1), (x1 - r, y1), val, th)
    cv2.line(img, (x0, y0 + r), (x0, y1 - r), val, th)
    cv2.line(img, (x1, y0 + r), (x1, y1 - r), val, th)
    for (cx, cy, a) in ((x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90)):
        cv2.ellipse(img, (cx, cy), (r, r), 0, a, a + 90, val, th)


_SPOT_CACHE = {}


def spotlight(dst, cx, cy, w, h, strength=0.55, r=22, feather=14):
    """darken everything except a rounded rect."""
    sc = 4
    sw, sh = W // sc, H // sc
    m = np.full((sh, sw), 255, np.uint8)
    x0, y0 = int((cx - w / 2) / sc), int((cy - h / 2) / sc)
    x1, y1 = int((cx + w / 2) / sc), int((cy + h / 2) / sc)
    cv2.rectangle(m, (x0 + r // sc, y0), (x1 - r // sc, y1), 0, -1)
    cv2.rectangle(m, (x0, y0 + r // sc), (x1, y1 - r // sc), 0, -1)
    for (px, py) in ((x0 + r // sc, y0 + r // sc), (x1 - r // sc, y0 + r // sc), (x0 + r // sc, y1 - r // sc),
                     (x1 - r // sc, y1 - r // sc)):
        cv2.circle(m, (px, py), r // sc, 0, -1)
    m = cv2.GaussianBlur(m, (0, 0), feather / sc)
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255.0
    k = (1 - m * strength)[..., None]
    dst[:] = np.clip(dst.astype(np.float32) * k + 0.5, 0, 255).astype(np.uint8)


def zoom_frame(fr, z, fx, fy):
    """zoom into source frame about focus (fx,fy) in pixel coords."""
    if z <= 1.0005:
        return fr
    cw, ch = W / z, H / z
    x0 = clamp(fx - cw / 2, 0, W - cw)
    y0 = clamp(fy - ch / 2, 0, H - ch)
    M = np.array([[z, 0, -x0 * z], [0, z, -y0 * z]], dtype=np.float64)
    return cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


# ---------- recording source ----------
class Clip:
    """Streams retimed frames of a source video: raw [a,b] seconds mapped onto n output frames.
    size=(w,h): decoded frame size (default full canvas). Use the source's native 16:9 size for recordings."""

    def __init__(self, src, a, b, n, size=None):
        self.n = n
        self.i = 0
        self.size = size or (W, H)
        dur_raw = max(b - a, 0.05)
        k = (n / FPS) / dur_raw
        w, h = self.size
        cmd = ['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-t', f'{dur_raw:.3f}', '-i', src, '-an',
               '-vf', f'setpts=(PTS-STARTPTS)*{k:.6f},fps={FPS},scale={w}:{h}',
               '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=w * h * 3 * 2)
        self.last = None

    def next(self):
        w, h = self.size
        buf = self.p.stdout.read(w * h * 3)
        if len(buf) == w * h * 3:
            self.last = np.frombuffer(buf, np.uint8).reshape(h, w, 3).copy()
        elif self.last is None:
            self.last = np.zeros((h, w, 3), np.uint8)
        self.i += 1
        return self.last

    def close(self):
        try:
            self.p.stdout.close()
            self.p.kill()
        except Exception:
            pass


def still_frame(src, t, size=None):
    w, h = size or (W, H)
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', src, '-frames:v', '1', '-vf', f'scale={w}:{h}',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(h, w, 3).copy()
