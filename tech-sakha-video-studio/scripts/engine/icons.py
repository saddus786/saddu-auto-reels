import math, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from core import *
from core import _grad, _paste
import os

K = 4  # supersample


def _new(s):
    return Image.new('RGBA', (s * K, s * K), (0, 0, 0, 0))


def _fin(im, s):
    return from_pil(im.resize((s, s), Image.LANCZOS))


def _gradient_square(s, cols, angle=45):
    g = _grad(s * K, s * K, list(cols), angle)
    return Image.fromarray(g.astype(np.uint8), 'RGB')


def _rr_mask(s, r, inset=0):
    m = Image.new('L', (s * K, s * K), 0)
    ImageDraw.Draw(m).rounded_rectangle([inset * K, inset * K, (s - inset) * K - 1, (s - inset) * K - 1],
                                        radius=r * K, fill=255)
    return m


@functools.lru_cache(None)
def ig(s=96):
    im = _new(s)
    g = _gradient_square(s, [(254, 205, 82), (240, 90, 60), (214, 36, 120), (120, 56, 210)], 60)
    g = g.convert('RGBA')
    g.putalpha(_rr_mask(s, int(s * 0.28)))
    im.alpha_composite(g)
    d = ImageDraw.Draw(im)
    w = int(s * 0.075 * K)
    d.rounded_rectangle([s * .22 * K, s * .22 * K, s * .78 * K, s * .78 * K], radius=int(s * .18 * K),
                        outline=WHITE, width=w)
    d.ellipse([s * .36 * K, s * .36 * K, s * .64 * K, s * .64 * K], outline=WHITE, width=w)
    d.ellipse([s * .63 * K, s * .27 * K, s * .72 * K, s * .36 * K], fill=WHITE)
    return _fin(im, s)


@functools.lru_cache(None)
def yt(s=96):
    im = _new(s)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([s * .06 * K, s * .20 * K, s * .94 * K, s * .80 * K], radius=int(s * .2 * K), fill=(255, 30, 40))
    d.polygon([(s * .42 * K, s * .36 * K), (s * .42 * K, s * .64 * K), (s * .68 * K, s * .5 * K)], fill=WHITE)
    return _fin(im, s)


@functools.lru_cache(None)
def bell(s=96, color=(255, 255, 255), bg=None):
    im = _new(s)
    d = ImageDraw.Draw(im)
    if bg:
        d.ellipse([0, 0, s * K - 1, s * K - 1], fill=bg)
    c = s * K / 2
    # body
    pts = []
    for a in np.linspace(math.pi, 0, 30):
        pts.append((c + math.cos(a) * s * .20 * K, s * .46 * K - math.sin(a) * s * .20 * K))
    pts += [(c + s * .27 * K, s * .66 * K), (c - s * .27 * K, s * .66 * K)]
    d.polygon(pts, fill=color)
    d.rounded_rectangle([c - s * .30 * K, s * .62 * K, c + s * .30 * K, s * .68 * K], radius=int(s * .03 * K), fill=color)
    d.ellipse([c - s * .06 * K, s * .70 * K, c + s * .06 * K, s * .80 * K], fill=color)
    d.ellipse([c - s * .04 * K, s * .20 * K, c + s * .04 * K, s * .28 * K], fill=color)
    return _fin(im, s)


@functools.lru_cache(None)
def check(s=72, bg=GREEN, fg=WHITE):
    im = _new(s)
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s * K - 1, s * K - 1], fill=bg)
    w = int(s * .10 * K)
    pts = [(s * .27 * K, s * .52 * K), (s * .44 * K, s * .68 * K), (s * .75 * K, s * .34 * K)]
    d.line(pts, fill=fg, width=w, joint='curve')
    for p in (pts[0], pts[-1]):
        d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=fg)
    return _fin(im, s)


@functools.lru_cache(None)
def cross(s=72, bg=RED, fg=WHITE):
    im = _new(s)
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s * K - 1, s * K - 1], fill=bg)
    w = int(s * .10 * K)
    d.line([(s * .32 * K, s * .32 * K), (s * .68 * K, s * .68 * K)], fill=fg, width=w)
    d.line([(s * .68 * K, s * .32 * K), (s * .32 * K, s * .68 * K)], fill=fg, width=w)
    for p in ((s * .32, s * .32), (s * .68, s * .68), (s * .68, s * .32), (s * .32, s * .68)):
        d.ellipse([p[0] * K - w / 2, p[1] * K - w / 2, p[0] * K + w / 2, p[1] * K + w / 2], fill=fg)
    return _fin(im, s)


@functools.lru_cache(None)
def chrome(s=96):
    im = _new(s)
    d = ImageDraw.Draw(im)
    bb = [0, 0, s * K - 1, s * K - 1]
    d.pieslice(bb, 210, 330, fill=(234, 67, 53))
    d.pieslice(bb, 330, 90, fill=(251, 188, 5))
    d.pieslice(bb, 90, 210, fill=(52, 168, 83))
    c = s * K / 2
    # shape fixes: inner circle
    r1 = s * .27 * K
    d.ellipse([c - s * .5 * K, c - s * .5 * K, c + s * .5 * K, c + s * .5 * K], outline=None)
    d.ellipse([c - r1 - s * .05 * K, c - r1 - s * .05 * K, c + r1 + s * .05 * K, c + r1 + s * .05 * K], fill=WHITE)
    d.ellipse([c - r1, c - r1, c + r1, c + r1], fill=(66, 133, 244))
    return _fin(im, s)


@functools.lru_cache(None)
def claude(s=96, bg=True):
    im = _new(s)
    d = ImageDraw.Draw(im)
    if bg:
        d.rounded_rectangle([0, 0, s * K - 1, s * K - 1], radius=int(s * .26 * K), fill=(250, 238, 230))
    c = s * K / 2
    n = 12
    for i in range(n):
        a = i * 2 * math.pi / n + 0.1
        L = s * (0.36 if i % 2 == 0 else 0.30) * K
        w = s * 0.06 * K
        p0 = (c + math.cos(a) * s * .07 * K, c + math.sin(a) * s * .07 * K)
        p1 = (c + math.cos(a) * L, c + math.sin(a) * L)
        d.line([p0, p1], fill=ORANGE, width=int(w))
        d.ellipse([p1[0] - w / 2, p1[1] - w / 2, p1[0] + w / 2, p1[1] + w / 2], fill=ORANGE)
    return _fin(im, s)


@functools.lru_cache(None)
def whatsapp(s=96):
    im = _new(s)
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s * K - 1, s * K - 1], fill=(37, 211, 102))
    c = s * K / 2
    r = s * .30 * K
    d.ellipse([c - r, c - r, c + r, c + r], outline=WHITE, width=int(s * .07 * K))
    d.polygon([(c - r * .85, c + r * .6), (c - r * 1.25, c + r * 1.3), (c - r * .2, c + r * .95)], fill=WHITE)
    _handset(d, c, c, s * .26 * K, WHITE, int(s * .06 * K))
    return _fin(im, s)


def _handset(d, cx, cy, r, col, w):
    # phone handset approximated by a thick arc with two end blobs
    a0, a1 = math.radians(125), math.radians(235)
    pts = [(cx + math.cos(a) * r * 0.9, cy + math.sin(a) * r * 0.9) for a in np.linspace(a0, a1, 12)]
    pts = [(cx + (cx - x) * 0 + (x - cx) * 1, y) for x, y in pts]
    # rotate arc to point upper-right: use diag orientation
    out = []
    for (x, y) in pts:
        dx, dy = x - cx, y - cy
        ang = math.radians(-45)
        out.append((cx + dx * math.cos(ang) - dy * math.sin(ang), cy + dx * math.sin(ang) + dy * math.cos(ang)))
    d.line(out, fill=col, width=int(w * 1.7), joint='curve')
    for p in (out[0], out[-1]):
        d.ellipse([p[0] - w * 1.3, p[1] - w * 1.3, p[0] + w * 1.3, p[1] + w * 1.3], fill=col)


@functools.lru_cache(None)
def phone_call(s=96, bg=(30, 184, 120)):
    im = _new(s)
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s * K - 1, s * K - 1], fill=bg)
    c = s * K / 2
    _handset(d, c, c, s * .27 * K, WHITE, int(s * .06 * K))
    return _fin(im, s)


@functools.lru_cache(None)
def heart(s=72, col=(237, 51, 89)):
    im = _new(s)
    d = ImageDraw.Draw(im)
    pts = []
    for tt in np.linspace(0, 2 * math.pi, 120):
        x = 16 * math.sin(tt) ** 3
        y = 13 * math.cos(tt) - 5 * math.cos(2 * tt) - 2 * math.cos(3 * tt) - math.cos(4 * tt)
        pts.append((s * K / 2 + x * s * K / 36, s * K * .46 - y * s * K / 36))
    d.polygon(pts, fill=col)
    return _fin(im, s)


@functools.lru_cache(None)
def comment(s=72, col=NAVY, fill=None):
    im = _new(s)
    d = ImageDraw.Draw(im)
    w = int(s * .07 * K)
    d.ellipse([s * .12 * K, s * .12 * K, s * .88 * K, s * .80 * K], outline=col, width=w, fill=fill)
    d.polygon([(s * .22 * K, s * .66 * K), (s * .16 * K, s * .90 * K), (s * .42 * K, s * .76 * K)], fill=col)
    return _fin(im, s)


@functools.lru_cache(None)
def send(s=72, col=NAVY):
    im = _new(s)
    d = ImageDraw.Draw(im)
    pts = [(s * .12 * K, s * .46 * K), (s * .90 * K, s * .14 * K), (s * .62 * K, s * .88 * K), (s * .48 * K, s * .58 * K)]
    d.polygon(pts, outline=col, width=int(s * .06 * K))
    d.line([(s * .48 * K, s * .58 * K), (s * .90 * K, s * .14 * K)], fill=col, width=int(s * .06 * K))
    return _fin(im, s)


@functools.lru_cache(None)
def play(s=72, col=WHITE):
    im = _new(s)
    d = ImageDraw.Draw(im)
    d.polygon([(s * .30 * K, s * .18 * K), (s * .30 * K, s * .82 * K), (s * .82 * K, s * .50 * K)], fill=col)
    return _fin(im, s)


@functools.lru_cache(None)
def reel(s=72, col=NAVY):
    im = _new(s)
    d = ImageDraw.Draw(im)
    w = int(s * .07 * K)
    d.rounded_rectangle([s * .14 * K, s * .14 * K, s * .86 * K, s * .86 * K], radius=int(s * .2 * K), outline=col, width=w)
    d.line([(s * .14 * K, s * .36 * K), (s * .86 * K, s * .36 * K)], fill=col, width=w)
    d.polygon([(s * .42 * K, s * .50 * K), (s * .42 * K, s * .76 * K), (s * .66 * K, s * .63 * K)], fill=col)
    return _fin(im, s)


@functools.lru_cache(None)
def clock(s=96, col=NAVY, hand=0.0, bg=WHITE):
    im = _new(s)
    d = ImageDraw.Draw(im)
    c = s * K / 2
    d.ellipse([s * .08 * K, s * .08 * K, s * .92 * K, s * .92 * K], fill=bg, outline=col, width=int(s * .06 * K))
    a = hand
    d.line([(c, c), (c + math.sin(a) * s * .30 * K, c - math.cos(a) * s * .30 * K)], fill=col, width=int(s * .05 * K))
    a2 = hand * 12
    d.line([(c, c), (c + math.sin(a2) * s * .20 * K, c - math.cos(a2) * s * .20 * K)], fill=MAGENTA, width=int(s * .05 * K))
    d.ellipse([c - s * .04 * K, c - s * .04 * K, c + s * .04 * K, c + s * .04 * K], fill=col)
    return _fin(im, s)


@functools.lru_cache(None)
def search(s=64, col=GREY):
    im = _new(s)
    d = ImageDraw.Draw(im)
    w = int(s * .09 * K)
    d.ellipse([s * .12 * K, s * .12 * K, s * .62 * K, s * .62 * K], outline=col, width=w)
    d.line([(s * .56 * K, s * .56 * K), (s * .88 * K, s * .88 * K)], fill=col, width=w)
    return _fin(im, s)


@functools.lru_cache(None)
def zipfolder(s=120):
    im = _new(s)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([s * .08 * K, s * .22 * K, s * .46 * K, s * .40 * K], radius=int(s * .05 * K), fill=(240, 182, 50))
    d.rounded_rectangle([s * .08 * K, s * .30 * K, s * .92 * K, s * .82 * K], radius=int(s * .07 * K), fill=(255, 205, 80))
    # zipper
    x = s * .5 * K
    y = s * .30 * K
    n = 7
    for i in range(n):
        yy = y + i * (s * .52 * K / n)
        d.rectangle([x - s * .035 * K, yy, x + s * .0 * K if i % 2 == 0 else x + s * .035 * K, yy + s * .03 * K],
                    fill=(140, 110, 40))
    d.rounded_rectangle([x - s * .05 * K, s * .62 * K, x + s * .05 * K, s * .76 * K], radius=int(s * .02 * K), fill=(120, 90, 30))
    return _fin(im, s)


@functools.lru_cache(None)
def folder(s=120):
    im = _new(s)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([s * .08 * K, s * .22 * K, s * .46 * K, s * .40 * K], radius=int(s * .05 * K), fill=(240, 182, 50))
    d.rounded_rectangle([s * .08 * K, s * .30 * K, s * .92 * K, s * .82 * K], radius=int(s * .07 * K), fill=(255, 205, 80))
    return _fin(im, s)


@functools.lru_cache(None)
def github(s=96):
    im = _new(s)
    d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s * K - 1, s * K - 1], fill=(30, 30, 40))
    c = s * K / 2
    w = int(s * .07 * K)
    d.line([(c - s*.10*K, c - s*.20*K), (c - s*.26*K, c), (c - s*.10*K, c + s*.20*K)], fill=WHITE, width=w, joint='curve')
    d.line([(c + s*.10*K, c - s*.20*K), (c + s*.26*K, c), (c + s*.10*K, c + s*.20*K)], fill=WHITE, width=w, joint='curve')
    d.line([(c + s*.04*K, c - s*.24*K), (c - s*.04*K, c + s*.24*K)], fill=WHITE, width=int(w*.8))
    return _fin(im, s)


@functools.lru_cache(None)
def sparkle(s=64, col=(255, 190, 60)):
    im = _new(s)
    d = ImageDraw.Draw(im)
    c = s * K / 2
    pts = []
    for i in range(8):
        a = i * math.pi / 4
        r = s * .5 * K if i % 2 == 0 else s * .13 * K
        pts.append((c + math.sin(a) * r, c - math.cos(a) * r))
    d.polygon(pts, fill=col)
    return _fin(im, s)


@functools.lru_cache(None)
def lock(s=72, col=GREY):
    im = _new(s)
    d = ImageDraw.Draw(im)
    w = int(s * .09 * K)
    d.arc([s * .28 * K, s * .08 * K, s * .72 * K, s * .56 * K], 180, 360, fill=col, width=w)
    d.rounded_rectangle([s * .2 * K, s * .42 * K, s * .8 * K, s * .90 * K], radius=int(s * .1 * K), fill=col)
    return _fin(im, s)


@functools.lru_cache(None)
def uparrow(s=72, col=NAVY):
    im = _new(s)
    d = ImageDraw.Draw(im)
    w = int(s * .09 * K)
    d.line([(s * .5 * K, s * .82 * K), (s * .5 * K, s * .22 * K)], fill=col, width=w)
    d.line([(s * .26 * K, s * .44 * K), (s * .5 * K, s * .20 * K), (s * .74 * K, s * .44 * K)], fill=col, width=w, joint='curve')
    return _fin(im, s)


@functools.lru_cache(None)
def cursor(s=56):
    im = _new(s)
    d = ImageDraw.Draw(im)
    pts = [(s * .18 * K, s * .08 * K), (s * .18 * K, s * .78 * K), (s * .36 * K, s * .62 * K),
           (s * .50 * K, s * .92 * K), (s * .62 * K, s * .86 * K), (s * .48 * K, s * .58 * K), (s * .74 * K, s * .58 * K)]
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon([(x + 4 * K, y + 6 * K) for x, y in pts], fill=(40, 30, 90, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(4 * K))
    im.alpha_composite(sh)
    d.polygon(pts, fill=(255, 255, 255), outline=(30, 28, 70), width=int(s * .05 * K))
    return _fin(im, s)


@functools.lru_cache(None)
def person(s=96, col=NAVY):
    im = _new(s)
    d = ImageDraw.Draw(im)
    d.ellipse([s * .34 * K, s * .14 * K, s * .66 * K, s * .46 * K], fill=col)
    d.pieslice([s * .16 * K, s * .52 * K, s * .84 * K, s * 1.2 * K], 180, 360, fill=col)
    return _fin(im, s)


def _logo_path(path=None):
    return path or os.environ.get('VIDEO_LOGO') or ''


@functools.lru_cache(None)
def logo_circle(d=220, path=None):
    """FULL brand logo (never a face crop), fitted inside a circle. path or env VIDEO_LOGO. Falls back to a monogram."""
    p = _logo_path(path)
    if not p or not os.path.exists(p):
        return monogram('?', VIOLET, d)
    src = Image.open(p).convert('RGBA')
    bg = Image.new('RGBA', src.size, (255, 255, 255, 255))
    bg.alpha_composite(src)
    src = bg.convert('RGB')
    w, h = src.size
    side = max(w, h)
    sq = Image.new('RGB', (side, side), src.getpixel((0, 0)))
    sq.paste(src, ((side - w) // 2, (side - h) // 2))
    S = d * 3
    sq = sq.resize((S, S), Image.LANCZOS)
    m = Image.new('L', (S, S), 0)
    ImageDraw.Draw(m).ellipse([0, 0, S - 1, S - 1], fill=255)
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    im.paste(sq, (0, 0), m)
    return from_pil(im.resize((d, d), Image.LANCZOS))


@functools.lru_cache(None)
def logo_card(w=520, path=None, r=36):
    """full logo as a rounded card (keeps the logo's own aspect ratio)."""
    p = _logo_path(path)
    if not p or not os.path.exists(p):
        return monogram('?', VIOLET, w)
    src = Image.open(p).convert('RGBA')
    h = int(w * src.size[1] / src.size[0])
    src = src.resize((w * 2, h * 2), Image.LANCZOS)
    m = Image.new('L', src.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], radius=r * 2, fill=255)
    im = Image.new('RGBA', src.size, (0, 0, 0, 0))
    im.paste(src, (0, 0), m)
    return from_pil(im.resize((w, h), Image.LANCZOS))


@functools.lru_cache(None)
def monogram(letter='T', color=RED, s=200):
    """simple rounded-square monogram (used for outro when brand asks for a simple letter logo)."""
    base = shape_spr(s, s, int(s * .26), color, None, 0, True, 30, 14, 0.22, shcol=tuple(max(c - 40, 0) for c in color))
    t = text_spr(letter, int(s * .70), 'B', WHITE)
    out = base.a.copy()
    _paste(out, t.a, (base.w - t.w) // 2, (base.h - t.h) // 2 - 2)
    return Spr(out)
