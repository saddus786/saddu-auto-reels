import math
from common import *

SKILLS = ['ig-audit', 'ig-profile', 'ig-caption', 'ig-comment', 'ig-dm', 'ig-carousel', 'ig-human',
          'ig-plan', 'ig-reel', 'ig-reply', 'ig-repurpose', 'ig-story', 'ig-viral']


def head(fr, line, x, y, T, t0, **kw):
    line.draw(fr, x, y, T, t0, **kw)


def italic_small(txt, size=34, col=GREY):
    return text_spr(txt, size, 'SI', col)


# ------------------------------------------------------------------ A1 hook
def a1(fr, T, d, t0):
    e1 = S0[1]
    # ---- part 1: content khud nahi sochta
    out1 = e1 - 0.15
    if T < out1 + 0.4:
        a = 1 - e_in(prog(T, out1, 0.35))
        pop(fr, italic_small('main apni Instagram ka', 40), 560, 360, T, 0.15, out=out1)
        L1 = Line([('zyadatar content', None)], 84)
        L1.draw(fr, 560, 450, T, 0.35, alpha=a)
        L2 = Line([('khud nahi sochta', [VIOLET, MAGENTA])], 84)
        L2.draw(fr, 560, 560, T, 1.1, alpha=a)
        # phone mock with auto-filling grid
        ph = shape_spr(330, 640, 52, WHITE, (225, 218, 245), 3, True, 36, 20, 0.2)
        pop(fr, ph, 1330, 480, T, 0.2, out=out1, dy=60)
        pa = prog(T, 0.2, 0.5) * (1 - e_in(prog(T, out1, 0.35)))
        if pa > 0.05:
            cols = [(255, 205, 82), (240, 100, 120), (150, 110, 240), (80, 170, 255), (255, 150, 90), (60, 200, 160),
                    (214, 36, 120), (120, 120, 230), (255, 186, 120)]
            for k in range(9):
                p = prog(T, 0.7 + k * 0.19, 0.4)
                if p <= 0:
                    continue
                gx, gy = k % 3, k // 3
                tile = shape_spr(88, 88, 14, tuple(cols[k]), None, 0, False)
                blit(fr, tile, 1330 + (gx - 1) * 98, 360 + gy * 98, 0.6 + 0.4 * e_back(p, 1.7), e_out(p) * pa)
            ig_ = I.ig(60)
            blit(fr, ig_, 1330, 230, 1, pa)
            if T > 2.0:
                sp = I.sparkle(46)
                blit(fr, sp, 1470, 330 + bob(T, 6, 3), 0.7 + 0.3 * math.sin(T * 6), pa * e_out(prog(T, 2.0, 0.3)))
    # ---- part 2: 13 AI skills
    if T >= e1 - 0.1:
        t1 = e1 + 0.0
        circ = shape_spr(250, 250, 125, WHITE, (216, 190, 250), 5, True, 40, 20, 0.2)
        pop(fr, circ, 960, 320, T, t1, dur=0.6)
        if T > t1 + 0.2:
            n13 = text_spr('13', 110, 'B', grad=(VIOLET, MAGENTA), angle=60)
            pop(fr, n13, 960, 308, T, t1 + 0.15, dur=0.5, mode='back')
            pop(fr, text_spr('AI skills', 28, 'M', GREY), 960, 382, T, t1 + 0.3, dur=0.4)
        rows = [SKILLS[0:5], SKILLS[5:9], SKILLS[9:13]]
        k = 0
        for ri, row in enumerate(rows):
            ws = [chip(n, 30, WHITE, NAVY, 'M', 24, 10).w for n in row]
            tot = sum(ws) + 14 * (len(row) - 1)
            x = 960 - tot / 2
            for ci, n in enumerate(row):
                c = chip(n, 30, WHITE, NAVY, 'M', 24, 10)
                pop(fr, c, x + ws[ci] / 2, 590 + ri * 80, T, t1 + 0.35 + k * 0.1, dur=0.4, dy=24, s=1.0)
                x += ws[ci] + 14
                k += 1
        # Claude + minutes
        tc = S0[1] + 3.0
        cc = chip('Claude mein', 32, WHITE, NAVY, 'B', 26, 12, icon=I.claude(46, False))
        pop(fr, cc, 560, 320, T, tc, dur=0.5, dy=0)
        tm = S0[1] + 4.4
        cm = chip('sirf kuch minute', 32, NAVY, WHITE, 'B', 26, 12, icon=I.clock(40, WHITE, 0.8, NAVY))
        pop(fr, cm, 1370, 320, T, tm, dur=0.5, dy=0)


# ------------------------------------------------------------------ A2 welcome
def a2(fr, T, d, t0):
    ts = B0[2] + 0.05
    for k in range(3):
        ph = ((T - ts) * 0.6 + k / 3.0) % 1.0
        al = e_out(prog(T, ts, 0.6)) * (1 - ph) * 0.55
        if al > 0:
            ring(fr, 520, 450, 215 + ph * 80, al, (150, 90, 235), 4)
    pop(fr, I.logo_circle(400), 520, 450, T, ts, dur=0.7, drift=bob(T, 6, 1.8))
    L = Line([('Namaste', None), ('mitroo!', [VIOLET, MAGENTA])], 96)
    L.draw(fr, 1340, 400, T, ts + 0.25, mode='pop')
    pop(fr, italic_small('swagat hai aapke sakha ke channel par', 36), 1340, 500, T, S0[3] - 0.1)
    c = chip('@mitrajit_22', 30, WHITE, NAVY, 'B', 26, 12, icon=I.ig(44))
    pop(fr, c, 1340, 600, T, S0[3] + 0.5)
    # wipe out


# ------------------------------------------------------------------ A3 problem
def a3(fr, T, d, t0):
    out_cards = S0[5] - 0.2
    # heading left
    if T < S0[5] + 0.1:
        a = 1 - e_in(prog(T, out_cards, 0.35))
        pop(fr, italic_small('roz ka kaam', 40), 480, 330, T, B0[4] + 0.1, out=out_cards)
        L = Line([('Instagram', [VIOLET, MAGENTA])], 84)
        L.draw(fr, 480, 420, T, B0[4] + 0.2, alpha=a)
        L2 = Line([('ka content', None)], 84)
        L2.draw(fr, 480, 520, T, B0[4] + 0.4, alpha=a)
        # cards
        items = [('Reel ideas', 'kya banaun aaj?', I.reel(52, MAGENTA), cl(4, 1)),
                 ('Captions', 'kya likhun?', I.comment(52, VIOLET), cl(4, 2) + 0.1),
                 ('Comment replies', '27 pending', I.heart(52), cl(4, 2) + 0.9),
                 ('DMs', '14 unread', I.send(52, BLUE), cl(4, 2) + 1.5)]
        for k, (ti, su, ic, tt) in enumerate(items):
            card = shape_spr(560, 118, 28, WHITE, None, 0, True, 30, 14, 0.14)
            y = 260 + k * 150
            ta = pop(fr, card, 1340, y, T, tt - 0.1, dur=0.5, dy=0, out=out_cards, alpha=1)
            if ta > 0:
                x0 = 1340 - 280 + 38
                aa = ta
                ibg = shape_spr(76, 76, 22, LILAC, None, 0, False)
                blit(fr, ibg, x0 + 38, y, 1, aa)
                blit(fr, ic, x0 + 38, y, 1, aa)
                t1 = text_spr(ti, 32, 'B', NAVY)
                t2 = text_spr(su, 24, 'R', GREY)
                blit(fr, t1, x0 + 90 + t1.w / 2, y - 16, 1, aa)
                blit(fr, t2, x0 + 90 + t2.w / 2, y + 22, 1, aa)
                bd = chip('!', 24, RED, WHITE, 'B', 16, 6, shadow=False)
                blit(fr, bd, 1340 + 250, y, 1.0 + 0.08 * math.sin(T * 7 + k), aa)
        # clock
        tcl = cl(4, 3)
        if T > tcl - 0.1 and T < out_cards + 0.4:
            hand = (T - tcl) * 5.0
            ck = I.clock(120, NAVY, hand % 6.28)
            pop(fr, ck, 480, 650, T, tcl - 0.1, dur=0.4, out=out_cards)
            pop(fr, chip('kitna time khata hai', 28, RED, WHITE, 'B', 24, 10), 480, 745, T, tcl + 0.15, out=out_cards)
    # solution
    if T >= S0[5] - 0.1:
        t5 = S0[5]
        pop(fr, italic_small('ek aisi cheez jo ye sab', 38), 960, 250, T, t5 + 0.1)
        # claude + ig = sparkle
        cp = shape_spr(150, 150, 38, WHITE, None, 0, True, 30, 14, 0.15)
        pop(fr, cp, 760, 420, T, t5 + 0.3, dur=0.5)
        pop(fr, I.claude(100, False), 760, 420, T, t5 + 0.3, dur=0.5)
        pop(fr, text_spr('+', 70, 'B', GREY), 860, 418, T, t5 + 0.6)
        pop(fr, cp, 960, 420, T, t5 + 0.5, dur=0.5)
        pop(fr, I.ig(100), 960, 420, T, t5 + 0.5, dur=0.5)
        pop(fr, text_spr('=', 70, 'B', GREY), 1060, 418, T, t5 + 0.9)
        pop(fr, chip('Instagram Agent Skill', 34, MAGENTA, WHITE, 'B', 30, 16, icon=I.sparkle(40, WHITE)), 1330, 420, T,
            t5 + 1.0, dur=0.5)
        L = Line([('Sab kaam', None), ('aasan!', [VIOLET, MAGENTA])], 80)
        L.draw(fr, 960, 590, T, cl(5, 1), mode='pop')
        names = ['Reel ideas', 'Captions', 'Replies', 'DMs']
        ws = [chip(n, 30, WHITE, NAVY, 'M', 24, 10, icon=I.check(36)).w for n in names]
        tot = sum(ws) + 20 * 3
        x = 960 - tot / 2
        for k, n in enumerate(names):
            c = chip(n, 30, WHITE, NAVY, 'M', 24, 10, icon=I.check(36))
            pop(fr, c, x + ws[k] / 2, 660, T, cl(5, 1) + 0.5 + k * 0.28, dur=0.4, dy=18)
            x += ws[k] + 20


# ------------------------------------------------------------------ A4 topic
def a4(fr, T, d, t0):
    t6, t7, t8 = B0[6], B0[7], B0[8]
    # s6 big title
    if T < t7 + 0.4:
        out = t7 - 0.1
        a = 1 - e_in(prog(T, out, 0.35))
        pop(fr, I.claude(90, True), 880, 190, T, t6 + 0.1, out=out)
        pop(fr, text_spr('+', 50, 'B', GREY), 960, 190, T, t6 + 0.2, out=out)
        pop(fr, I.ig(90), 1040, 190, T, t6 + 0.15, out=out)
        Line([('Claude mein', None)], 78).draw(fr, 960, 330, T, t6 + 0.25, alpha=a)
        Line([('Instagram Agent Skill', [VIOLET, MAGENTA])], 96).draw(fr, 960, 450, T, t6 + 0.55, alpha=a)
        Line([('kaise add karein?', None)], 78).draw(fr, 960, 575, T, t6 + 1.2, alpha=a)
    # s7 13 skills + easy process
    if t7 - 0.1 <= T < t8 + 0.4:
        out = t8 - 0.1
        circ = shape_spr(230, 230, 115, WHITE, (216, 190, 250), 5, True, 36, 18, 0.18)
        pop(fr, circ, 480, 400, T, t7, out=out)
        pop(fr, text_spr('13', 100, 'B', grad=(VIOLET, MAGENTA), angle=60), 480, 390, T, t7 + 0.1, out=out)
        pop(fr, text_spr('skills', 28, 'M', GREY), 480, 460, T, t7 + 0.2, out=out)
        nodes = [('GitHub se', 'download', I.github(70)), ('ZIP', 'banao', I.zipfolder(76)),
                 ('Claude mein', 'upload', I.claude(70, False))]
        xs = [900, 1190, 1480]
        for k, (a1_, a2_, ic) in enumerate(nodes):
            card = shape_spr(240, 220, 34, WHITE, None, 0, True, 30, 14, 0.14)
            tt = t7 + 0.6 + k * 0.45
            pop(fr, card, xs[k], 400, T, tt, out=out)
            pop(fr, ic, xs[k], 350, T, tt + 0.05, out=out)
            pop(fr, text_spr(a1_, 28, 'B', NAVY), xs[k], 425, T, tt + 0.1, out=out)
            pop(fr, text_spr(a2_, 26, 'R', GREY), xs[k], 460, T, tt + 0.1, out=out)
            if k < 2:
                pr = e_out(prog(T, tt + 0.3, 0.4)) * (1 - e_in(prog(T, out, 0.3)))
                if pr > 0:
                    x_a, x_b = xs[k] + 135, xs[k + 1] - 135
                    cv2.line(fr, (int(x_a), 400), (int(x_a + (x_b - x_a) * pr), 400), VIOLET, 5, cv2.LINE_AA)
        pop(fr, chip('Poora process bahut aasan', 32, GREEN, WHITE, 'B', 30, 14, icon=I.check(38, WHITE, GREEN)),
            1190, 600, T, cl(7, 1) + 0.1, out=out)
    # s8 teaser
    if T >= t8 - 0.1:
        pop(fr, italic_small('bas video aakhir tak dekhna', 38), 960, 170, T, t8 + 0.05)
        for k, (ttl, col, ic, tm) in enumerate([('Kya karti hai', GREEN, I.check(56), cl(8, 2)),
                                                 ('Kya nahi karti', RED, I.cross(56), cl(8, 2) + 1.6)]):
            x = 640 + k * 640
            hl = e_out(prog(T, tm, 0.4))
            card = shape_spr(520, 380, 40, WHITE, col if hl > 0.5 else (230, 224, 248), 4, True, 36, 18, 0.18)
            pop(fr, card, x, 450, T, t8 + 0.3 + k * 0.2, dy=40, s=1.0 + 0.03 * hl)
            pop(fr, ic, x, 330, T, t8 + 0.5 + k * 0.2)
            pop(fr, text_spr(ttl, 40, 'B', col), x, 410, T, t8 + 0.55 + k * 0.2)
            for j in range(4):
                bar = shape_spr(int(380 - j * 50), 22, 11, (225, 220, 242), None, 0, False)
                pop(fr, bar, x - (j * 25), 480 + j * 42, T, t8 + 0.7 + j * 0.1 + k * 0.2, dy=10)
            # question mark shimmer
            pop(fr, text_spr('?', 60, 'B', (200, 195, 225)), x + 190, 340, T, t8 + 0.9)
        # end progress
        pr = e_out(prog(T, t8 + 0.4, d + t0 - t8 - 1.0))
        bar_bg = shape_spr(900, 14, 7, (225, 220, 242), None, 0, False)
        bar_fg = shape_spr(max(int(900 * pr), 14), 14, 7, (VIOLET, MAGENTA), None, 0, False)
        blit(fr, bar_bg, 960, 740, 1, e_out(prog(T, t8 + 0.4, 0.4)))
        if pr > 0.02:
            blit(fr, bar_fg, 510 + bar_fg.w / 2, 740, 1, 1)
        pop(fr, text_spr('video ka end', 24, 'M', GREY), 1410, 775, T, t8 + 0.6)


# ------------------------------------------------------------------ A5 roadmap
def a5(fr, T, d, t0):
    t = B0[9]
    out = d + t0 - 0.05
    Line([('Chalo,', None), ('tutorial shuru!', [VIOLET, MAGENTA])], 92).draw(fr, 960, 300, T, t + 0.05, mode='pop')
    steps = [('GitHub', I.github(64)), ('Download', I.uparrow(60)), ('ZIP', I.zipfolder(64)),
             ('Claude', I.claude(64, False)), ('Upload', I.sparkle(60))]
    xs = [360 + k * 300 for k in range(5)]
    cv2.line(fr, (xs[0], 560), (int(xs[0] + (xs[-1] - xs[0]) * e_io(prog(T, t + 0.5, 2.2))), 560), (214, 200, 245), 6,
             cv2.LINE_AA)
    for k, (n, ic) in enumerate(steps):
        tt = t + 0.4 + k * 0.4
        c = shape_spr(150, 150, 40, WHITE, None, 0, True, 28, 12, 0.14)
        pop(fr, c, xs[k], 560, T, tt, dy=30)
        if k == 1:
            ic = Spr(I.uparrow(60, MAGENTA).a[::-1])
        pop(fr, ic, xs[k], 555, T, tt + 0.05)
        pop(fr, text_spr(n, 26, 'B', NAVY), xs[k], 660, T, tt + 0.1)
        nb = chip(str(k + 1), 24, MAGENTA, WHITE, 'B', 14, 4, shadow=False)
        pop(fr, nb, xs[k] - 62, 500, T, tt + 0.1)
    cur = I.cursor(60)
    cx = lerp(xs[0], xs[-1], e_io(prog(T, t + 0.5, 2.2)))
    pop(fr, cur, cx + 30, 600, T, t + 0.5)
