import math
from common import *
from g1 import italic_small, SKILLS

CX = 860  # content centre during promo (PiP lives top-right)


def cursor_to(fr, T, pts, size=56, alpha=1.0):
    """pts: [(t, x, y)] cursor path, eased."""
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


def click_scale(T, tc, d=0.22):
    p = prog(T, tc, d)
    return 1 - 0.08 * math.sin(p * math.pi) if 0 < p < 1 else 1.0


# ----------------------------------------------------------------- PiP
def draw_pip(fr, T, img, t0, t1, p0, p1):
    if img is None:
        return
    a = e_out(prog(T, t0 + 0.3, 0.5)) * (1 - e_in(prog(T, t1 - 0.4, 0.4)))
    if a <= 0.01:
        return
    w, h = 336, 189
    x, y = 1700, 175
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
    # label + counter
    n = int(clamp((T - p0) / (p1 - p0)) * 13)
    n = min(n + (1 if T > p0 else 0), 13)
    lab = chip(f'ZIP ho rahi hain  {n}/13' if n < 13 else 'Saari 13 ZIP ho gayi', 24,
               NAVY if n < 13 else GREEN, WHITE, 'B', 20, 8, shadow=True)
    blit(fr, lab, x, y + h / 2 + 46, 1, a)
    # spinner
    if n < 13:
        ang = (T * 360) % 360
        cx0, cy0 = x - w / 2 + 28, y - h / 2 + 28
        ov = fr[int(cy0 - 18):int(cy0 + 18), int(cx0 - 18):int(cx0 + 18)]
        if ov.size:
            cv2.ellipse(ov, (18, 18), (13, 13), 0, ang, ang + 250, MAGENTA, 4, cv2.LINE_AA)


# ----------------------------------------------------------------- P1
def p1(fr, T, d, t0):
    t = B0[26]
    out = B0[27] - 0.05
    pop(fr, italic_small('jab tak files ZIP ho rahi hain...', 40), CX, 330, T, t + 0.1, out=out)
    a = 1 - e_in(prog(T, out, 0.3))
    Line([('ek quick', None)], 100).draw(fr, CX, 450, T, t + 0.3, alpha=a)
    Line([('message', [VIOLET, MAGENTA])], 100).draw(fr, CX, 580, T, t + 0.6, alpha=a)
    # loader
    ang = (T * 300) % 360
    x0, y0 = CX, 720
    pa = e_out(prog(T, t + 0.9, 0.4)) * a
    if pa > 0:
        ov = fr[y0 - 40:y0 + 40, x0 - 40:x0 + 40]
        o2 = ov.copy()
        cv2.ellipse(o2, (40, 40), (28, 28), 0, ang, ang + 260, MAGENTA, 7, cv2.LINE_AA)
        cv2.addWeighted(o2, pa, ov, 1 - pa, 0, ov)


# ----------------------------------------------------------------- P2 follow
def profile_card(fr, T, x, y, name, tin, tfollow, out, cur_pts=None):
    card = shape_spr(500, 330, 40, WHITE, None, 0, True, 36, 18, 0.16)
    ta = pop(fr, card, x, y, T, tin, dy=40, out=out)
    if ta <= 0:
        return
    pop(fr, I.logo_circle(130), x, y - 85, T, tin + 0.1, out=out)
    pop(fr, I.ig(44), x + 62, y - 36, T, tin + 0.25, out=out)
    pop(fr, text_spr(name, 34, 'B', NAVY), x, y + 30, T, tin + 0.2, out=out)
    f = prog(T, tfollow, 0.25)
    if f < 0.5:
        b = chip('Follow', 30, BLUE, WHITE, 'B', 70, 12, shadow=False)
    else:
        b = chip('Following', 30, (236, 233, 248), NAVY, 'B', 56, 12, shadow=False, icon=I.check(30))
    pop(fr, b, x, y + 105, T, tin + 0.35, out=out, s=click_scale(T, tfollow))


def p2(fr, T, d, t0):
    t = B0[27]
    out = B0[28] - 0.05
    pop(fr, italic_small('Claude aur AI ke kaam ke videos', 36), CX, 140, T, t + 0.1, out=out)
    Line([('Follow', None), ('karo', [VIOLET, MAGENTA])], 80).draw(fr, CX, 230, T, t + 0.25, mode='pop', alpha=1 - e_in(prog(T, out, 0.3)))
    c1, c2 = CX - 285, CX + 285
    f1 = cl(27, 2) + 1.0
    f2 = cl(27, 3) + 1.6
    profile_card(fr, T, c1, 520, 'mitrajit_22', cl(27, 1), f1, out)
    profile_card(fr, T, c2, 520, 'techsaakha.in', cl(27, 2) + 1.2, f2, out)
    cursor_to(fr, T, [(cl(27, 1) + 0.6, c1 + 200, 380), (f1 - 0.15, c1 + 10, 625), (f1 + 0.4, c1 + 10, 625),
                      (f2 - 0.35, c2 + 10, 625), (f2 + 0.3, c2 + 10, 625)], alpha=1 - e_in(prog(T, out, 0.3)))
    # floating hearts
    for k in range(5):
        tt = f1 + k * 0.45
        if T > tt:
            p = ((T - tt) * 0.5) % 1.0
            blit(fr, I.heart(40), c1 + 150 + 40 * math.sin(k * 2 + T), 600 - p * 260, 0.7 + 0.3 * (1 - p),
                 (1 - p) * e_out(prog(T, tt, 0.2)) * (1 - e_in(prog(T, out, 0.3))))
    pop(fr, chip('@mitrajit_22', 28, LILAC, NAVY, 'B', 26, 10, shadow=False), c1, 740, T, cl(27, 2), out=out)
    pop(fr, chip('@techsaakha.in', 28, LILAC, NAVY, 'B', 26, 10, shadow=False), c2, 740, T, cl(27, 3), out=out)


# ----------------------------------------------------------------- P3 youtube
def p3(fr, T, d, t0):
    t = B0[28]
    out = B0[29] - 0.05
    A = 1 - e_in(prog(T, out, 0.3))
    pop(fr, italic_small('YouTube par to aap ye video dekh hi rahe hain', 36), CX, 170, T, t + 0.1, out=out)
    pop(fr, I.yt(90), CX - 400, 285, T, t + 0.2, out=out)
    Line([('Channel', None), ('subscribe', [RED, (255, 110, 90)]), ('karo', None)], 76).draw(fr, CX + 130, 285, T, t + 0.3,
                                                                                         mode='pop', alpha=A)
    card = shape_spr(820, 250, 40, WHITE, None, 0, True, 36, 18, 0.16)
    pop(fr, card, CX, 520, T, t + 0.5, dy=40, out=out)
    pop(fr, I.logo_circle(150), CX - 290, 520, T, t + 0.6, out=out)
    pop(fr, text_spr('Tech Sakha', 40, 'B', NAVY), CX - 80, 490, T, t + 0.65, out=out)
    pop(fr, text_spr('Claude + AI tutorials', 26, 'R', GREY), CX - 60, 540, T, t + 0.7, out=out)
    ts = cl(28, 1) + 0.5
    sub = prog(T, ts, 0.25) > 0.5
    b = chip('Subscribed', 30, (230, 228, 244), NAVY, 'B', 36, 14, shadow=False) if sub else \
        chip('Subscribe', 30, RED, WHITE, 'B', 40, 14, shadow=False)
    pop(fr, b, CX + 190, 520, T, t + 0.8, out=out, s=click_scale(T, ts))
    # bell
    tb = cl(28, 2) + 0.5
    on = T > tb
    bell_bg = (255, 236, 200) if on else (236, 233, 248)
    ba = pop(fr, shape_spr(84, 84, 42, bell_bg, None, 0, False), CX + 340, 520, T, t + 0.9, out=out)
    if ba > 0:
        rot = 0.35 * math.sin((T - tb) * 16) * math.exp(-(T - tb) * 2.2) if on else 0
        blit(fr, I.bell(64, AMBER if on else GREY), CX + 340, 520, 1, ba, rot)
        if on:
            pop(fr, chip('Notifications ON', 24, GREEN, WHITE, 'B', 20, 8, shadow=False), CX + 340, 620, T, tb + 0.1, out=out)
    cursor_to(fr, T, [(t + 1.0, CX + 450, 700), (ts - 0.1, CX + 200, 540), (ts + 0.4, CX + 200, 540), (tb - 0.1, CX + 345, 540)],
              alpha=A)


# ----------------------------------------------------------------- P4 one on one
def arrow_flow(fr, T, x0, x1, y, t0, col=VIOLET, out=1e9):
    p = e_out(prog(T, t0, 0.45)) * (1 - e_in(prog(T, out, 0.3)))
    if p <= 0:
        return
    cv2.line(fr, (int(x0), y), (int(lerp(x0, x1, e_out(prog(T, t0, 0.45)))), y), col, 5, cv2.LINE_AA)
    if prog(T, t0, 0.45) >= 1:
        cv2.line(fr, (int(x1), y), (int(x1 - 16), y - 12), col, 5, cv2.LINE_AA)
        cv2.line(fr, (int(x1), y), (int(x1 - 16), y + 12), col, 5, cv2.LINE_AA)
        for k in range(2):
            ph = ((T - t0) * 0.9 + k * 0.5) % 1.0
            cv2.circle(fr, (int(lerp(x0, x1, ph)), y), 7, MAGENTA, -1, cv2.LINE_AA)


def p4(fr, T, d, t0):
    t = B0[29]
    out = B0[30] - 0.05
    A = 1 - e_in(prog(T, out, 0.3))
    pop(fr, italic_small('personally sikhaun', 40), CX, 150, T, cl(29, 0) + 0.3, out=out)
    pop(fr, I.logo_circle(110), CX - 480, 190, T, cl(29, 0) + 0.1, out=out)
    Line([('One-on-One', [VIOLET, MAGENTA]), ('Session', None)], 78).draw(fr, CX + 20, 245, T, cl(29, 3) - 7.0, mode='pop', alpha=A) \
        if False else None
    nodes = [('Raw video', I.reel(76, NAVY), CX - 470), ('Claude AI', I.claude(80, False), CX), ('Edited video', I.sparkle(70), CX + 470)]
    tcl = cl(29, 1)
    for k, (nm, ic, x) in enumerate(nodes):
        card = shape_spr(300, 250, 38, WHITE, None, 0, True, 32, 16, 0.15)
        tt = tcl + 0.15 + k * 0.7
        pop(fr, card, x, 470, T, tt, dy=36, out=out)
        pop(fr, ic, x, 430, T, tt + 0.05, out=out)
        pop(fr, text_spr(nm, 30, 'B', NAVY), x, 520, T, tt + 0.1, out=out)
        if k == 2:
            pop(fr, I.check(40), x + 110, 360, T, tt + 0.5, out=out)
    arrow_flow(fr, T, CX - 470 + 165, CX - 165, 470, tcl + 0.7, out=out)
    arrow_flow(fr, T, CX + 165, CX + 470 - 165, 470, tcl + 1.4, out=out)
    pop(fr, chip('Poora workflow, step by step', 30, LILAC, NAVY, 'B', 28, 12, shadow=False), CX, 620, T, cl(29, 2), out=out)
    # one-on-one badge
    t3 = cl(29, 3)
    pop(fr, chip('One-on-One Session', 40, MAGENTA, WHITE, 'B', 44, 18, icon=I.person(48, WHITE)), CX, 730, T, t3 + 0.1, out=out)


# ----------------------------------------------------------------- P5 price
def p5(fr, T, d, t0):
    t = B0[30]
    out = B0[31] - 0.05
    A = 1 - e_in(prog(T, out, 0.3))
    card = shape_spr(540, 400, 46, WHITE, (216, 190, 250), 4, True, 40, 20, 0.2)
    pop(fr, card, CX - 330, 470, T, t + 0.1, dy=50, out=out)
    pop(fr, text_spr('1-on-1 session', 30, 'M', GREY), CX - 330, 350, T, t + 0.25, out=out)
    p = e_out(prog(T, t + 0.4, 0.9))
    val = int(999 * p)
    pop(fr, text_spr(f'₹{val}', 150, 'B', grad=(VIOLET, MAGENTA), angle=40), CX - 330, 470, T, t + 0.35, out=out, mode='ease')
    pop(fr, chip('sirf, chhoti-si fee', 28, AMBER, NAVY, 'B', 26, 10, shadow=False), CX - 330, 600, T, cl(30, 0) + 1.2, out=out)
    rows = [('Seedhe mujhse', cl(30, 1)), ('Aapki zaroorat ke hisaab se', cl(30, 2)), ('Step by step seekhna', cl(30, 3))]
    for k, (txt, tt) in enumerate(rows):
        c = chip(txt, 32, WHITE, NAVY, 'B', 30, 16, icon=I.check(44))
        pop(fr, c, CX + 330 + (c.w - 520) / 2 * 0 + 60, 360 + k * 110, T, tt, dy=0, out=out)
    # tag
    pop(fr, chip('Paid session', 26, NAVY, WHITE, 'B', 24, 8, shadow=False), CX - 330, 270, T, t + 0.5, out=out)


# ----------------------------------------------------------------- P6 DM
def p6(fr, T, d, t0):
    t = B0[31]
    out = B0[32] - 0.05
    A = 1 - e_in(prog(T, out, 0.3))
    Line([('Instagram par', None), ('DM karo', [VIOLET, MAGENTA])], 72).draw(fr, CX, 190, T, t + 0.1, mode='pop', alpha=A)
    card = shape_spr(760, 400, 40, WHITE, None, 0, True, 36, 18, 0.16)
    pop(fr, card, CX, 470, T, t + 0.3, dy=40, out=out)
    pop(fr, I.logo_circle(64), CX - 320, 330, T, t + 0.45, out=out)
    pop(fr, text_spr('techsakha.in', 30, 'B', NAVY), CX - 180, 330, T, t + 0.5, out=out)
    pop(fr, I.ig(40), CX + 320, 330, T, t + 0.5, out=out)
    cv2.line(fr, (CX - 360, 372), (CX + 360, 372), (234, 230, 246), 2, cv2.LINE_AA)
    msg = 'Hi! 1-on-1 session chahiye'
    n = int(len(msg) * clamp((T - (t + 0.9)) / 1.5))
    tsend = t + 3.0
    if T < tsend:
        inp = shape_spr(560, 64, 32, (240, 237, 250), None, 0, False)
        pop(fr, inp, CX - 60, 570, T, t + 0.6, out=out)
        if n > 0:
            ts_ = text_spr(msg[:n], 28, 'M', NAVY)
            blit(fr, ts_, CX - 60 - 270 + ts_.w / 2 + 6, 570, 1, A)
        sb = shape_spr(64, 64, 32, BLUE, None, 0, False)
        pop(fr, sb, CX + 290, 570, T, t + 0.6, out=out, s=click_scale(T, tsend - 0.1))
        pop(fr, I.send(34, WHITE), CX + 290, 570, T, t + 0.6, out=out)
    else:
        bub = shape_spr(int(text_w(msg, 28, 'M') + 56), 64, 30, (VIOLET, MAGENTA), None, 0, False)
        pop(fr, bub, CX + 360 - bub.w / 2 - 10, 450, T, tsend, dy=30, out=out)
        pop(fr, text_spr(msg, 28, 'M', WHITE), CX + 360 - bub.w / 2 - 10, 450, T, tsend, dy=30, out=out)
        pop(fr, text_spr('Seen', 22, 'R', GREY), CX + 340, 500, T, tsend + 0.6, out=out)
    cursor_to(fr, T, [(t + 1.8, CX + 100, 700), (tsend - 0.25, CX + 295, 585), (tsend + 0.3, CX + 295, 585)], alpha=A)
    pop(fr, chip('@techsakha.in', 36, MAGENTA, WHITE, 'B', 40, 16, icon=I.ig(46)), CX, 740, T, t + 1.0, out=out)


# =================================================================== C (capabilities)
def c1(fr, T, d, t0):
    t = B0[55]
    out = B0[56] - 0.05
    A = 1 - e_in(prog(T, out, 0.3))
    # warning triangle
    tri = Image.new('RGBA', (240, 240), (0, 0, 0, 0))
    dd = ImageDraw.Draw(tri)
    s = 4
    big = Image.new('RGBA', (240 * s, 240 * s), (0, 0, 0, 0))
    bd = ImageDraw.Draw(big)
    bd.rounded_rectangle([20 * s, 30 * s, 220 * s, 210 * s], radius=0, fill=None)
    bd.polygon([(120 * s, 24 * s), (222 * s, 200 * s), (18 * s, 200 * s)], fill=AMBER)
    bd.line([(120 * s, 24 * s), (222 * s, 200 * s), (18 * s, 200 * s), (120 * s, 24 * s)], fill=AMBER, width=26 * s, joint='curve')
    bd.rounded_rectangle([108 * s, 80 * s, 132 * s, 144 * s], radius=10 * s, fill=NAVY)
    bd.ellipse([107 * s, 156 * s, 133 * s, 182 * s], fill=NAVY)
    spr = from_pil(big.resize((240, 240), Image.LANCZOS))
    pop(fr, spr, 960, 330, T, t + 0.1, out=out, drift=bob(T, 5, 3))
    Line([('Ek', None), ('zaroori baat', [VIOLET, MAGENTA])], 92).draw(fr, 960, 540, T, t + 0.3, mode='pop', alpha=A)
    pop(fr, italic_small('ye jaanna zaroori hai', 38), 960, 650, T, t + 0.8, out=out)


def mini_phone(fr, T, x, y, tin, out, ic_extra=None, s=1.0):
    ph = shape_spr(250, 440, 40, WHITE, (225, 218, 245), 3, True, 34, 16, 0.18)
    ta = pop(fr, ph, x, y, T, tin, dy=40, out=out, s=s)
    if ta > 0:
        blit(fr, shape_spr(80, 8, 4, (225, 220, 242), None, 0, False), x, y - 195, 1, ta)
    return ta


def c2(fr, T, d, t0):
    t = B0[56]
    out = B0[58] - 0.05
    # left: upload crossed
    t2 = S0[57]
    ta = mini_phone(fr, T, 560, 450, t, out)
    if ta > 0:
        for k in range(3):
            tile = shape_spr(100, 100, 14, [(255, 205, 82), (240, 100, 120), (150, 110, 240)][k], None, 0, False)
            pop(fr, tile, 560, 340 + k * 112 - 0, T, t + 0.3 + k * 0.12, out=out, s=0.9, dy=0)
        pop(fr, I.uparrow(60, GREY), 560, 592, T, t + 0.6, out=out)
    cs = I.cross(110)
    pop(fr, cs, 640, 600, T, S0[56] + 1.2, out=out, dy=0)
    pop(fr, chip('Upload nahi karti', 34, RED, WHITE, 'B', 32, 14, icon=I.cross(40, WHITE, RED)), 560, 740, T, S0[56] + 0.3, out=out)
    # right: content ready
    card = shape_spr(520, 440, 40, WHITE, (205, 240, 224), 4, True, 36, 18, 0.18)
    pop(fr, card, 1330, 450, T, t2 - 0.1, dy=40, out=out)
    pop(fr, I.claude(70, False), 1180, 320, T, t2 + 0.1, out=out)
    pop(fr, text_spr('Content ready', 36, 'B', NAVY), 1380, 320, T, t2 + 0.15, out=out)
    for j, w in enumerate([400, 340, 380, 280]):
        bar = shape_spr(w, 22, 11, (226, 221, 244), None, 0, False)
        pop(fr, bar, 1130 + w / 2, 410 + j * 46, T, t2 + 0.3 + j * 0.15, dy=10, out=out)
    pop(fr, I.check(60), 1330 + 190, 330 - 6, T, t2 + 1.0, out=out)
    pop(fr, chip('Sirf content banakar deti hai', 34, GREEN, WHITE, 'B', 32, 14, icon=I.check(40, WHITE, GREEN)), 1330, 740, T, t2 + 0.5, out=out)


def feature_card(fr, T, x, y, w, h, tin, out, title, skill, icon, col, vis=None):
    card = shape_spr(w, h, 34, WHITE, None, 0, True, 32, 16, 0.15)
    a = pop(fr, card, x, y, T, tin, dy=36, out=out)
    if a <= 0:
        return 0
    ib = shape_spr(72, 72, 22, col, None, 0, False)
    blit(fr, ib, x - w / 2 + 62, y - h / 2 + 60, 1, a)
    blit(fr, icon, x - w / 2 + 62, y - h / 2 + 60, 1, a)
    t = text_spr(title, 32, 'B', NAVY)
    blit(fr, t, x - w / 2 + 112 + t.w / 2, y - h / 2 + 46, 1, a)
    sk = chip(skill, 22, LILAC, VIOLET, 'M', 16, 4, shadow=False)
    blit(fr, sk, x - w / 2 + 112 + sk.w / 2, y - h / 2 + 86, 1, a)
    if vis:
        vis(fr, T, x, y + 40, w, h, tin, a)
    return a


def vis_bars(fr, T, x, y, w, h, tin, a):
    for k, v in enumerate([0.45, 0.7, 0.55, 0.9]):
        p = e_out(prog(T, tin + 0.4 + k * 0.12, 0.5))
        bh = int(70 * v * p) + 2
        b = shape_spr(40, bh, 8, (VIOLET, MAGENTA), None, 0, False, angle=90)
        blit(fr, b, x - 90 + k * 60, y + 60 - bh / 2, 1, a)


def vis_score(fr, T, x, y, w, h, tin, a):
    p = e_out(prog(T, tin + 0.4, 1.0))
    t = text_spr(f'{int(86 * p)}/100', 44, 'B', grad=(VIOLET, MAGENTA))
    blit(fr, t, x, y + 38, 1, a)


def vis_lines(fr, T, x, y, w, h, tin, a):
    for j, ww in enumerate([280, 230, 160]):
        p = e_out(prog(T, tin + 0.4 + j * 0.15, 0.5))
        b = shape_spr(max(int(ww * p), 8), 16, 8, (222, 216, 242), None, 0, False)
        blit(fr, b, x - 150 + b.w / 2, y + 20 + j * 28, 1, a)


def vis_bubbles(fr, T, x, y, w, h, tin, a):
    b1 = shape_spr(210, 36, 18, (236, 233, 248), None, 0, False)
    b2 = shape_spr(170, 36, 18, (VIOLET, MAGENTA), None, 0, False)
    blit(fr, b1, x - 80, y + 14, 1, a * e_out(prog(T, tin + 0.4, 0.4)))
    blit(fr, b2, x + 80, y + 62, 1, a * e_out(prog(T, tin + 0.8, 0.4)))


def vis_stack(fr, T, x, y, w, h, tin, a):
    for k in range(3):
        p = e_out(prog(T, tin + 0.4 + k * 0.2, 0.5))
        s = shape_spr(84, 84, 14, [(255, 205, 82), (240, 100, 120), (150, 110, 240)][k], None, 0, False)
        blit(fr, s, x - 100 + k * 100, y + 34 + (1 - p) * 20, 1, a * p)


def vis_human(fr, T, x, y, w, h, tin, a):
    p = e_out(prog(T, tin + 0.5, 0.5))
    c1 = chip('AI jaisa', 24, (236, 233, 248), GREY, 'M', 20, 8, shadow=False)
    c2 = chip('human', 24, GREEN, WHITE, 'B', 20, 8, shadow=False, icon=I.check(26))
    blit(fr, c1, x - 90, y + 40, 1, a * p)
    cv2.line(fr, (int(x - 30), int(y + 40)), (int(x - 6), int(y + 40)), VIOLET, 4, cv2.LINE_AA)
    blit(fr, c2, x + 85, y + 40, 1, a * e_out(prog(T, tin + 0.9, 0.4)))


def c3(fr, T, d, t0):
    t = B0[58]
    out = B0[59] - 0.05
    pop(fr, italic_small('ye skill kya-kya karti hai', 34), 960, 120, T, t + 0.1, out=out)
    W_, H_ = 440, 250
    xs = [470, 960, 1450]
    ys = [290, 570]
    cards = [
        ('Profile audit', 'ig-audit', I.search(46, WHITE), BLUE, vis_bars, cl(58, 0)),
        ('Profile check', 'ig-profile', I.person(46, WHITE), VIOLET, vis_score, cl(58, 1)),
        ('Caption', 'ig-caption', I.comment(46, WHITE), MAGENTA, vis_lines, cl(58, 2)),
        ('Comments + DMs', 'ig-reply / ig-dm', I.send(46, WHITE), (30, 150, 200), vis_bubbles, cl(58, 3)),
        ('Carousels', 'ig-carousel', I.reel(46, WHITE), ORANGE, vis_stack, cl(58, 4)),
        ('Human feel', 'ig-human', I.sparkle(40, WHITE), GREEN, vis_human, cl(58, 5)),
    ]
    for k, (ti, sk, ic, col, vis, tt) in enumerate(cards):
        feature_card(fr, T, xs[k % 3], ys[k // 3], W_, H_, tt - 0.1, out, ti, sk, ic, col, vis)
    pop(fr, chip('AI jaisa nahi lagega', 32, NAVY, WHITE, 'B', 32, 14, icon=I.check(38, WHITE, GREEN)), 960, 745, T, cl(58, 6), out=out)


def vis_calendar(fr, T, x, y, w, h, tin, a):
    for r in range(2):
        for c in range(7):
            p = e_out(prog(T, tin + 0.3 + (r * 7 + c) * 0.04, 0.3))
            col = (VIOLET if (r * 7 + c) % 3 == 0 else (230, 225, 246)) if p > 0.5 else (240, 237, 250)
            s = shape_spr(38, 38, 10, col, None, 0, False)
            blit(fr, s, x - 150 + c * 50, y + 20 + r * 50, 0.6 + 0.4 * p, a * p)


def vis_reelphone(fr, T, x, y, w, h, tin, a):
    p = e_out(prog(T, tin + 0.4, 0.5))
    s = shape_spr(110, 150, 20, (VIOLET, MAGENTA), None, 0, False, angle=70)
    blit(fr, s, x, y + 30, 1, a * p)
    blit(fr, I.play(54), x + 4, y + 30, 1, a * p)


def vis_repurpose(fr, T, x, y, w, h, tin, a):
    p = e_out(prog(T, tin + 0.1, 0.5))
    src = shape_spr(110, 70, 14, (VIOLET, MAGENTA), None, 0, False)
    blit(fr, src, x - 160, y + 30, 1, a)
    blit(fr, I.yt(46), x - 160, y + 30, 1, a)
    labels = [('Post', I.ig(36)), ('Reel', I.reel(36, NAVY)), ('Story', I.sparkle(34)), ('Carousel', I.comment(34, NAVY))]
    tr = cl(59, 3)
    for k, (nm, ic) in enumerate(labels):
        pp = e_out(prog(T, tr + k * 0.25, 0.45))
        if pp <= 0:
            continue
        yy = y - 22 + k * 46
        sx = lerp(x - 160, x + 30, pp)
        sy = lerp(y + 30, yy, pp)
        c = chip(nm, 22, (240, 237, 250), NAVY, 'M', 16, 4, shadow=False, icon=ic)
        blit(fr, c, sx + 90 * pp, sy, 1, a * pp)
    if prog(T, tr, 0.1) > 0:
        cv2.line(fr, (int(x - 100), int(y + 30)), (int(x - 74), int(y + 30)), VIOLET, 4, cv2.LINE_AA)


def c4(fr, T, d, t0):
    t = B0[59]
    out = B0[60] - 0.05
    pop(fr, italic_small('aur bhi bahut kuch', 34), 960, 150, T, t + 0.1, out=out)
    feature_card(fr, T, 400, 510, 480, 300, cl(59, 0) - 0.1, out, 'Content plan', 'ig-plan', I.search(1, WHITE) if False else I.clock(46, WHITE, 1.0, VIOLET), VIOLET, vis_calendar)
    feature_card(fr, T, 960, 510, 440, 300, cl(59, 1) - 0.1, out, 'Reels', 'ig-reel', I.reel(46, WHITE), MAGENTA, vis_reelphone)
    feature_card(fr, T, 1500, 510, 520, 300, cl(59, 2) - 0.1, out, 'Repurpose', 'ig-repurpose', I.sparkle(40, WHITE), ORANGE, vis_repurpose)
    pop(fr, chip('1 content  =  kai posts', 34, NAVY, WHITE, 'B', 34, 14), 1500, 760, T, cl(59, 3) + 0.2, out=out)


def vis_story(fr, T, x, y, w, h, tin, a):
    for k in range(3):
        p = e_out(prog(T, tin + 0.4 + k * 0.25, 0.4))
        sp = shape_spr(84, 84, 42, (MAGENTA, AMBER), None, 0, False, angle=45)
        inner = shape_spr(72, 72, 36, (255, 255, 255), None, 0, False)
        blit(fr, sp, x - 130 + k * 130, y + 30, 0.7 + 0.3 * p, a * p)
        blit(fr, inner, x - 130 + k * 130, y + 30, 0.7 + 0.3 * p, a * p)
        blit(fr, I.sparkle(30, [(255, 205, 82), (240, 100, 120), (150, 110, 240)][k]), x - 130 + k * 130, y + 30, 0.7 + 0.3 * p, a * p)


def vis_viral(fr, T, x, y, w, h, tin, a):
    pts = [(-170, 70), (-110, 50), (-60, 62), (0, 20), (60, 28), (120, -20), (170, -48)]
    p = prog(T, tin + 0.4, 1.4)
    n = p * (len(pts) - 1)
    for k in range(len(pts) - 1):
        seg = clamp(n - k)
        if seg <= 0:
            break
        x0, y0 = pts[k]
        x1, y1 = pts[k + 1]
        cv2.line(fr, (int(x + x0), int(y + 40 + y0)), (int(x + lerp(x0, x1, seg)), int(y + 40 + lerp(y0, y1, seg))),
                 MAGENTA, 6, cv2.LINE_AA)
    if p > 0.95:
        blit(fr, chip('VIRAL', 24, MAGENTA, WHITE, 'B', 20, 6, shadow=False), x + 150, y - 30, 1, a)


def c5(fr, T, d, t0):
    t = B0[60]
    out = B0[61] - 0.05
    feature_card(fr, T, 560, 500, 560, 330, cl(60, 0) - 0.1, out, 'Stories', 'ig-story', I.sparkle(40, WHITE), AMBER, vis_story)
    feature_card(fr, T, 1330, 500, 560, 330, cl(60, 1) - 0.1, out, 'Viral kaise ho', 'ig-viral', I.heart(40, WHITE), RED, vis_viral)
    pop(fr, chip('Stories bhi taiyar', 32, WHITE, NAVY, 'B', 30, 12), 560, 750, T, cl(60, 0) + 0.5, out=out)
    pop(fr, chip('Viral ka idea bhi', 32, WHITE, NAVY, 'B', 30, 12), 1330, 750, T, cl(60, 2), out=out)


def c6(fr, T, d, t0):
    t = B0[61]
    out = B0[62] - 0.05
    A = 1 - e_in(prog(T, out, 0.3))
    pop(fr, italic_small('lekin dhyan rakhiye', 38), 960, 150, T, t + 0.1, out=out)
    c1 = shape_spr(420, 300, 38, WHITE, None, 0, True, 34, 16, 0.15)
    pop(fr, c1, 480, 420, T, t + 0.3, dy=40, out=out)
    pop(fr, I.claude(90, False), 480, 350, T, t + 0.4, out=out)
    pop(fr, text_spr('Skill', 36, 'B', NAVY), 480, 440, T, t + 0.45, out=out)
    pop(fr, chip('content ready', 24, GREEN, WHITE, 'B', 20, 8, shadow=False, icon=I.check(28)), 480, 510, T, t + 0.6, out=out)
    # arrow with blocked marker
    p = e_out(prog(T, t + 0.9, 0.5)) * A
    if p > 0:
        cv2.line(fr, (730, 420), (int(730 + 130 * p), 420), VIOLET, 6, cv2.LINE_AA)
    c2 = shape_spr(420, 300, 38, WHITE, (216, 190, 250), 4, True, 34, 16, 0.18)
    pop(fr, c2, 1440, 420, T, cl(61, 1) - 0.2, dy=40, out=out)
    pop(fr, I.person(90, VIOLET), 1440, 345, T, cl(61, 1), out=out)
    pop(fr, text_spr('Aap', 36, 'B', NAVY), 1440, 440, T, cl(61, 1) + 0.1, out=out)
    pb = chip('Post karo', 34, BLUE, WHITE, 'B', 50, 14, shadow=False)
    pop(fr, pb, 1440, 520, T, cl(61, 1) + 0.4, out=out, s=click_scale(T, cl(61, 1) + 1.6))
    cursor_to(fr, T, [(cl(61, 1) + 0.6, 1600, 650), (cl(61, 1) + 1.5, 1470, 540)], alpha=A)
    # middle: auto upload blocked
    cb = shape_spr(210, 210, 105, (255, 240, 242), (255, 190, 200), 4, True, 26, 12, 0.14)
    pop(fr, cb, 960, 420, T, t + 1.0, out=out)
    pop(fr, I.uparrow(80, RED), 960, 410, T, t + 1.05, out=out)
    pop(fr, I.cross(70), 1010, 470, T, t + 1.4, out=out)
    pop(fr, chip('Auto upload nahi', 28, RED, WHITE, 'B', 26, 10, shadow=False), 960, 570, T, t + 1.3, out=out)
    pop(fr, chip('Post aapko khud karna hoga', 36, NAVY, WHITE, 'B', 40, 16), 960, 720, T, cl(61, 1) + 0.3, out=out)


# =================================================================== O (outro)
def o1(fr, T, d, t0):
    t = B0[63]
    out = B0[65] - 0.05
    A = 1 - e_in(prog(T, out, 0.3))
    pop(fr, I.check(110), 960, 190, T, t + 0.1, out=out, mode='back')
    Line([('Ho gaya!', [VIOLET, MAGENTA])], 96).draw(fr, 960, 310, T, t + 0.25, mode='pop', alpha=A)
    items = ['GitHub se ZIP download', 'Extract + har skill ki ZIP', 'Claude mein sign in', 'Code Execution ON', '13 skills upload']
    for k, it in enumerate(items):
        c = chip(it, 32, WHITE, NAVY, 'M', 32, 14, icon=I.check(40))
        pop(fr, c, 960, 440 + k * 82, T, S0[64] + 0.25 + k * 0.7, dy=20, out=out)


def o2(fr, T, d, t0):
    t = B0[65]
    out = B0[66] - 0.05
    A = 1 - e_in(prog(T, out, 0.3))
    pop(fr, I.logo_circle(110), 960, 170, T, t + 0.1, out=out)
    pop(fr, text_spr('Tech Sakha', 36, 'B', NAVY), 960, 255, T, t + 0.2, out=out)
    tl, ts_, tb = cl(65, 0) + 0.6, cl(65, 1) + 0.5, cl(65, 2) + 0.5
    # like
    lk = shape_spr(280, 130, 65, (VIOLET, MAGENTA) if T > tl else WHITE, None, 0, True, 30, 14, 0.16, angle=20)
    pop(fr, lk, 560, 470, T, t + 0.4, out=out, s=click_scale(T, tl))
    ic = I.heart(60, (255, 255, 255) if T > tl else (237, 51, 89))
    pop(fr, ic, 500, 470, T, t + 0.4, out=out, s=click_scale(T, tl))
    pop(fr, text_spr('Like', 40, 'B', WHITE if T > tl else NAVY), 600, 470, T, t + 0.4, out=out)
    # subscribe
    sb = chip('Subscribed' if T > ts_ else 'Subscribe', 40, (230, 228, 244) if T > ts_ else RED, NAVY if T > ts_ else WHITE,
              'B', 56, 26, shadow=True)
    pop(fr, sb, 960, 470, T, t + 0.6, out=out, s=click_scale(T, ts_))
    # bell
    on = T > tb
    bb = shape_spr(130, 130, 65, (255, 236, 200) if on else WHITE, None, 0, True, 30, 14, 0.16)
    a = pop(fr, bb, 1360, 470, T, t + 0.8, out=out, s=click_scale(T, tb))
    if a > 0:
        rot = 0.35 * math.sin((T - tb) * 16) * math.exp(-(T - tb) * 2.2) if on else 0
        blit(fr, I.bell(80, AMBER if on else GREY), 1360, 470, 1, a, rot)
    cursor_to(fr, T, [(t + 1.0, 800, 700), (tl - 0.12, 590, 500), (tl + 0.3, 590, 500), (ts_ - 0.12, 985, 495),
                      (ts_ + 0.3, 985, 495), (tb - 0.12, 1375, 500)], alpha=A)
    # notification toast
    tt = cl(65, 3)
    toast = shape_spr(620, 110, 30, WHITE, None, 0, True, 30, 14, 0.18)
    pop(fr, toast, 960, 690, T, tt, dy=-40, out=out)
    pop(fr, I.logo_circle(70), 700, 690, T, tt + 0.1, out=out)
    pop(fr, text_spr('Naya video: Part 3', 30, 'B', NAVY), 1010, 676, T, tt + 0.15, out=out)
    pop(fr, text_spr('Tech Sakha abhi upload kiya', 22, 'R', GREY), 1010, 712, T, tt + 0.2, out=out)


def o3(fr, T, d, t0):
    t = B0[66]
    out = B0[67] - 0.05
    A = 1 - e_in(prog(T, out, 0.3))
    pop(fr, italic_small('ab mujhe comment mein batao', 38), 960, 200, T, t + 0.1, out=out)
    Line([('Agli video', None), ('kis topic', [VIOLET, MAGENTA]), ('par?', None)], 88).draw(fr, 960, 330, T, t + 0.25, mode='pop', alpha=A)
    card = shape_spr(900, 150, 36, WHITE, None, 0, True, 32, 16, 0.16)
    pop(fr, card, 960, 560, T, t + 0.8, dy=40, out=out)
    pop(fr, I.logo_circle(76), 560, 560, T, t + 0.9, out=out)
    inp = shape_spr(640, 60, 30, (240, 237, 250), None, 0, False)
    pop(fr, inp, 1010, 560, T, t + 0.95, out=out)
    pop(fr, I.comment(44, VIOLET), 1290, 560, T, t + 1.0, out=out)
    if int(T * 2) % 2 == 0 and T > t + 1.2:
        cv2.line(fr, (708, 540), (708, 580), NAVY, 3)
    pop(fr, text_spr('Comment karo...', 26, 'R', GREY), 830, 560, T, t + 1.0, out=out)


def phone_big(fr, T, x, y, tin, out):
    ph = shape_spr(280, 520, 46, WHITE, (216, 190, 250), 4, True, 40, 20, 0.2)
    ta = pop(fr, ph, x, y, T, tin, dy=50, out=out)
    return ta


def o4(fr, T, d, t0):
    t = B0[67]
    out = B0[68] - 0.05
    A = 1 - e_in(prog(T, out, 0.3))
    phone_big(fr, T, 600, 470, t + 0.1, out)
    pop(fr, I.claude(70, False), 600, 330, T, t + 0.4, out=out)
    pop(fr, text_spr('Skills', 34, 'B', NAVY), 600, 400, T, t + 0.5, out=out)
    for k in range(3):
        b = shape_spr(220, 34, 17, (236, 233, 248), None, 0, False)
        pop(fr, b, 600, 460 + k * 46, T, t + 0.6 + k * 0.1, out=out, dy=10)
    ab = chip('+ Add', 26, BLUE, WHITE, 'B', 40, 8, shadow=False)
    pop(fr, ab, 600, 620, T, t + 1.0, out=out)
    Line([('Phone mein', None), ('skill add', [VIOLET, MAGENTA])], 66).draw(fr, 1290, 290, T, cl(67, 0) + 0.3, mode='pop', alpha=A)
    Line([('kaise karein?', None)], 66).draw(fr, 1290, 370, T, cl(67, 0) + 0.6, mode='pop', alpha=A)
    pop(fr, chip('sab kuch mobile se', 30, LILAC, NAVY, 'B', 28, 12, shadow=False), 1290, 470, T, cl(67, 1) + 0.2, out=out)
    # comment PHONE
    t2 = cl(67, 2)
    cb = shape_spr(520, 110, 30, WHITE, None, 0, True, 30, 14, 0.18)
    pop(fr, cb, 1240, 600, T, t2 - 0.1, out=out, dy=30)
    pop(fr, I.logo_circle(60), 1020, 600, T, t2, out=out)
    n = int(5 * clamp((T - (t2 + 0.9)) / 0.6))
    pop(fr, text_spr('Comment:', 24, 'R', GREY), 1130, 598, T, t2, out=out)
    if n > 0:
        w = text_spr('PHONE'[:n], 48, 'B', grad=(VIOLET, MAGENTA))
        blit(fr, w, 1260 + w.w / 2 - 24, 602, 1, A)


def o5(fr, T, d, t0):
    t = B0[68]
    out = B0[69] - 0.05
    A = 1 - e_in(prog(T, out, 0.3))
    chat = shape_spr(780, 600, 40, WHITE, (216, 190, 250), 4, True, 40, 20, 0.2)
    pop(fr, chat, 560, 460, T, t + 0.1, dy=50, out=out)
    pop(fr, I.claude(52, False), 230, 210, T, t + 0.3, out=out)
    pop(fr, text_spr('Claude', 28, 'B', NAVY), 310, 210, T, t + 0.3, out=out)
    msg = 'Mere niche ke liye reel banao'
    n = int(len(msg) * clamp((T - (cl(68, 0) + 0.2)) / 1.6))
    ub = shape_spr(int(text_w(msg, 26, 'M')) + 50, 56, 28, (VIOLET, MAGENTA), None, 0, False)
    pop(fr, ub, 560 + 330 - ub.w / 2, 290, T, cl(68, 0), out=out, dy=20)
    if n > 0:
        w = text_spr(msg[:n], 26, 'M', WHITE)
        blit(fr, w, 560 + 330 - ub.w + 25 + w.w / 2, 290, 1, A)
    res = [('Reel', 'ig-reel', I.reel(40, WHITE), MAGENTA, cl(68, 1)),
           ('Caption', 'ig-caption', I.comment(40, WHITE), VIOLET, cl(68, 1) + 0.9),
           ('Weekly plan', 'ig-plan', I.clock(36, WHITE, 1.0, BLUE), BLUE, cl(68, 1) + 1.8)]
    for k, (nm, sk, ic, col, tt) in enumerate(res):
        row = shape_spr(680, 92, 26, (246, 244, 252), None, 0, False)
        pop(fr, row, 560, 390 + k * 112, T, tt, dy=20, out=out)
        ib = shape_spr(56, 56, 16, col, None, 0, False)
        pop(fr, ib, 270, 390 + k * 112, T, tt + 0.05, out=out)
        pop(fr, ic, 270, 390 + k * 112, T, tt + 0.05, out=out)
        t1 = text_spr(nm, 30, 'B', NAVY)
        pop(fr, t1, 320 + t1.w / 2, 378 + k * 112, T, tt + 0.1, out=out)
        sk_ = chip(sk, 20, LILAC, VIOLET, 'M', 14, 3, shadow=False)
        pop(fr, sk_, 320 + sk_.w / 2, 410 + k * 112, T, tt + 0.1, out=out)
        pop(fr, I.check(34), 840, 390 + k * 112, T, tt + 0.4, out=out)
    Line([('Skills ka', None), ('use', [VIOLET, MAGENTA])], 64).draw(fr, 1450, 300, T, cl(68, 2) + 0.1, mode='pop', alpha=A)
    Line([('kaise karein?', None)], 64).draw(fr, 1450, 380, T, cl(68, 2) + 0.4, mode='pop', alpha=A)
    t3 = cl(68, 3)
    cb = shape_spr(500, 110, 30, WHITE, None, 0, True, 30, 14, 0.18)
    pop(fr, cb, 1430, 560, T, t3 - 0.1, out=out, dy=30)
    pop(fr, I.logo_circle(60), 1230, 560, T, t3, out=out)
    pop(fr, text_spr('Comment:', 24, 'R', GREY), 1330, 558, T, t3, out=out)
    n = int(3 * clamp((T - (t3 + 0.9)) / 0.5))
    if n > 0:
        w = text_spr('USE'[:n], 48, 'B', grad=(VIOLET, MAGENTA))
        blit(fr, w, 1480, 562, 1, A)


def o6(fr, T, d, t0):
    t = B0[69]
    tend = S0[70] - 0.35
    A = 1 - e_in(prog(T, tend, 0.3))
    if T < tend + 0.35:
        Line([('Kiske zyada', None), ('comments?', [VIOLET, MAGENTA])], 72).draw(fr, 960, 190, T, t + 0.1, mode='pop', alpha=A)
        votes = [('PHONE', VIOLET, 0.55), ('USE', MAGENTA, 0.72)]
        for k, (nm, col, fin) in enumerate(votes):
            y = 400 + k * 150
            pop(fr, text_spr(nm, 44, 'B', col), 430, y, T, t + 0.4 + k * 0.2, out=tend)
            pbg = shape_spr(920, 54, 27, (232, 228, 246), None, 0, False)
            pop(fr, pbg, 1020, y, T, t + 0.4 + k * 0.2, out=tend)
            pr = e_out(prog(T, t + 0.8, 2.6)) * (fin + 0.06 * math.sin(T * 3 + k))
            wd = max(int(920 * pr), 30)
            bar = shape_spr(wd, 54, 27, (col, tuple(min(c + 70, 255) for c in col)), None, 0, False)
            blit(fr, bar, 560 + bar.w / 2, y, 1, e_out(prog(T, t + 0.8, 0.3)) * A)
        pop(fr, chip('Jeet gaya = agli video usi par', 30, NAVY, WHITE, 'B', 34, 14), 960, 660, T, cl(69, 1) - 0.4, out=tend)
    # end card
    te = tend + 0.1
    if T >= te:
        pop(fr, I.monogram_T(190), 960, 215, T, te, dur=0.6)
        Line([('Tech Sakha', [VIOLET, MAGENTA])], 64).draw(fr, 960, 350, T, te + 0.25, mode='pop')
        Line([('Message ya call karo', None)], 58).draw(fr, 960, 440, T, te + 0.5, mode='pop')
        pop(fr, text_spr('8457999887', 84, 'B', grad=(VIOLET, MAGENTA), angle=10), 960, 535, T, te + 0.8, mode='back')
        wa = chip('WhatsApp', 34, (37, 211, 102), WHITE, 'B', 34, 16, icon=I.whatsapp(46), shadow=True)
        cl_ = chip('Call', 34, BLUE, WHITE, 'B', 50, 16, icon=I.phone_call(46, BLUE), shadow=True)
        pop(fr, wa, 780, 665, T, te + 1.2, dy=30)
        pop(fr, cl_, 1130, 665, T, te + 1.35, dy=30)
        pop(fr, text_spr('Websites  ·  Digital Marketing  ·  Ad Management  ·  Video Editing  ·  Graphic Design', 24, 'R', GREY), 960, 760, T, te + 1.7)
