import math
from common import *
from g2 import cursor_to, click_scale
from g1 import italic_small

BB = list(B0) + [TOTAL]   # BB[i] = boundary before sentence i ; BB[72] = end


def zinfo(T, keys):
    z = kf(T, [(t, zz) for t, zz, _, _ in keys])
    fx = kf(T, [(t, x) for t, _, x, _ in keys])
    fy = kf(T, [(t, y) for t, _, _, y in keys])
    return z, fx, fy


class Rec:
    def __init__(self, name, i0, i1, shots, overlay, fade_in=False, fade_out=False, zoom=None):
        self.name = name
        self.t0, self.t1 = BB[i0], BB[i1]
        self.shots = shots          # (g0, g1, raw_a, raw_b)
        self.overlay = overlay
        self.fade_in, self.fade_out = fade_in, fade_out
        self.zoom = zoom            # fn(T)->(z,fx,fy) or None


def raw_T(shot, raw):
    g0, g1, a, b = shot
    return g0 + (raw - a) * (g1 - g0) / (b - a)


def typed_bar(fr, T, t0, t1, text, y=170, label=None):
    a = e_out(prog(T, t0 - 0.3, 0.35)) * (1 - e_in(prog(T, t1 + 1.0, 0.3)))
    if a <= 0.01:
        return
    w = 1150
    bar = shape_spr(w, 92, 46, WHITE, (216, 190, 250), 3, True, 30, 14, 0.22)
    blit(fr, bar, 960, y, 1, a)
    blit(fr, I.search(46, MAGENTA), 960 - w / 2 + 62, y, 1, a)
    n = int(len(text) * e_io(prog(T, t0, t1 - t0)) + 0.5)
    if n > 0:
        t = text_spr(text[:n], 40, 'M', NAVY)
        blit(fr, t, 960 - w / 2 + 120 + t.w / 2, y, 1, a)
        if int(T * 3) % 2 == 0 and T < t1 + 0.6:
            x = 960 - w / 2 + 120 + t.w + 6
            cv2.line(fr, (int(x), int(y - 24)), (int(x), int(y + 24)), MAGENTA, 3, cv2.LINE_AA)
    if label:
        c = chip(label, 24, MAGENTA, WHITE, 'B', 22, 6, shadow=False)
        blit(fr, c, 960, y + 72, 1, a)


def crumbs(fr, T, items, times, y=160, t_end=None):
    """breadcrumb chips with active highlighting"""
    chips_n = len(items)
    ws = []
    for k, it in enumerate(items):
        ws.append(chip(it, 28, WHITE, NAVY, 'B', 24, 10).w)
    tot = sum(ws) + 56 * (chips_n - 1)
    x = 960 - tot / 2
    for k, it in enumerate(items):
        ta = times[k]
        act = T >= ta
        c = chip(it, 28, MAGENTA if act else WHITE, WHITE if act else NAVY, 'B', 24, 10)
        a = e_out(prog(T, ta - 0.4, 0.35)) * (1 - e_in(prog(T, (t_end or 1e9) - 0.3, 0.3)))
        blit(fr, c, x + ws[k] / 2, y + (1 - a) * 12, 1.0 + (0.04 if act and T < ta + 0.3 else 0), a)
        x += ws[k]
        if k < chips_n - 1:
            cx_ = int(x + 28)
            ov = fr[int(y) - 14:int(y) + 14, cx_ - 12:cx_ + 12]
            o2 = ov.copy()
            cv2.polylines(o2, [np.array([[6, 4], [16, 14], [6, 24]], np.int32)], False, MAGENTA, 4, cv2.LINE_AA)
            cv2.addWeighted(o2, a, ov, 1 - a, 0, ov)
            x += 56


# =================================================================== overlays
def ov_r1(fr, T, rc):
    step_ui(fr, T, rc.t0 + 0.2, 1, 'Chrome kholo', 'Google Chrome')


R1_T0 = BB[10]
R1_END = BB[12]


def ov_r2(fr, T, rc):
    step_ui(fr, T, R1_T0 + 0.2, 1, 'Chrome kholo', 'GitHub search', t1=R1_END + 1.0)
    typed_bar(fr, T, S0[11] + 1.4, cl(11, 2) + 1.2, 'github jakeschincariol instagram agent skill', 190)


def ov_r3(fr, T, rc):
    step_ui(fr, T, R1_T0 + 0.2, 1, 'Chrome kholo', 'GitHub search', t1=BB[13] - 0.2)
    shot = rc.shots[0]
    t_a, t_b = raw_T(shot, 36.2), raw_T(shot, 40.0)
    ring_pulse(fr, T, t_a, t_b, 520, 305, 46)
    callout(fr, T, t_a + 0.1, t_b, 'Pehli link kholo', 1240, 305)


def ov_r4(fr, T, rc):
    step_ui(fr, T, BB[13], 2, 'Download ZIP', 'Repo page')
    callout(fr, T, BB[13] + 0.25, BB[14] - 0.1, 'Ye hai Instagram Agent Skill repo', 960, 220, icon=I.github(34))


def ov_r5(fr, T, rc):
    sA, sB = rc.shots
    step_ui(fr, T, BB[13], 2, 'Download ZIP', 'Repo page')
    # Code ring (unzoomed)
    ring_pulse(fr, T, raw_T(sA, 47.5), raw_T(sA, 49.4), 1229, 382, 46)
    callout(fr, T, raw_T(sA, 47.6), raw_T(sA, 49.4), 'Code button', 1229, 300)
    # zoomed code
    ring_pulse(fr, T, raw_T(sA, 51.0), raw_T(sA, 52.5), 976, 543, 50)
    # download zip
    ring_pulse(fr, T, raw_T(sA, 53.8), raw_T(sA, 58.0), 931, 752, 40)
    callout(fr, T, raw_T(sA, 54.0), raw_T(sA, 58.0), 'Download ZIP', 1230, 752)
    # download card in shot B
    t_in = sB[0] - 0.1
    ta = e_out(prog(T, t_in, 0.4)) * (1 - e_in(prog(T, sB[1] - 0.1, 0.3)))
    if ta > 0.01:
        card = shape_spr(520, 130, 30, WHITE, None, 0, True, 30, 14, 0.22)
        blit(fr, card, 1560, 250, 1, ta)
        blit(fr, I.zipfolder(70), 1360, 250, 1, ta)
        tn = text_spr('instagram-agent-skill-main.zip', 24, 'M', NAVY)
        blit(fr, tn, 1420 + tn.w / 2, 226, 1, ta)
        p = e_io(prog(T, S0[15] - 0.8, 1.9))
        bg_ = shape_spr(380, 14, 7, (232, 228, 246), None, 0, False)
        blit(fr, bg_, 1612, 268, 1, ta)
        if p > 0.02:
            fg = shape_spr(max(int(380 * p), 14), 14, 7, (VIOLET, MAGENTA), None, 0, False)
            blit(fr, fg, 1422 + fg.w / 2, 268, 1, ta)
        if p >= 0.99:
            blit(fr, I.check(44), 1780, 226, 1, ta)


def ov_r6(fr, T, rc):
    step_ui(fr, T, BB[16], 3, 'Extract karo', 'File Explorer')
    s16, s17, s18, s19 = rc.shots
    # extract all ring (zoom aware)
    z, fx, fy = zinfo(T, [(BB[18], 1.0, 960, 540), (BB[18] + 1.0, 1.0, 960, 540), (BB[18] + 1.8, 1.7, 760, 250),
                          (BB[19] - 0.3, 1.7, 760, 250), (BB[19] + 0.2, 1.0, 960, 540)])
    ex, ey = zmap(807, 174, z, fx, fy)
    ring_pulse(fr, T, BB[18] + 0.5, BB[19] - 0.1, ex, ey, 52 * z ** 0.5)
    callout(fr, T, BB[18] + 0.6, BB[19] - 0.1, 'Extract all', ex + 20, ey + 120)
    callout(fr, T, BB[17] + 0.1, BB[18] - 0.1, 'Folder pe click', 700, 330)
    callout(fr, T, BB[19] + 1.7, BB[20] - 0.1, 'Extract par click karo', 960, 800)


def zoom_r6(T):
    return zinfo(T, [(BB[18], 1.0, 960, 540), (BB[18] + 1.0, 1.0, 960, 540), (BB[18] + 1.8, 1.7, 760, 250),
                     (BB[19] - 0.3, 1.7, 760, 250), (BB[19] + 0.2, 1.0, 960, 540)])


def ov_r7(fr, T, rc):
    step_ui(fr, T, BB[20], 4, 'Skills folder kholo', 'Extract ke baad')
    s20, s21, s22 = rc.shots
    callout(fr, T, S0[20] + 0.3, BB[21] - 0.1, 'instagram-agent-skill-main', 960, 190, icon=I.folder(34))
    callout(fr, T, S0[21] + 1.0, BB[22] - 0.1, 'Skills folder', 960, 190, icon=I.folder(34))
    t_a, t_b = raw_T(s22, 85.2), raw_T(s22, 87.4)
    a = e_out(prog(T, t_a, 0.3)) * (1 - e_in(prog(T, t_b - 0.2, 0.3)))
    if a > 0.01:
        rect_outline(fr, 632, 480, 760, 450, a, MAGENTA, 5, 20)
        chip13 = chip('13 skills', 34, MAGENTA, WHITE, 'B', 30, 12, shadow=True)
        blit(fr, chip13, 1180, 360, 1, a)
        pop(fr, chip('13 skills', 1, WHITE, WHITE, 'B', 1, 1), 0, 0, T, 0) if False else None


def ov_r8(fr, T, rc):
    step_ui(fr, T, BB[23], 5, 'Har skill ko ZIP karo', 'Compress')
    labels = [('1  Skill select karo', cl(23, 0)), ('2  Three dots', cl(23, 1)), ('3  Compress to ZIP file', cl(23, 2)),
              ('4  Enter dabao', cl(23, 3))]
    for k, (txt, tt) in enumerate(labels):
        te = labels[k + 1][1] if k < 3 else E0[23] + 0.3
        callout(fr, T, tt, te, txt, 960, 170, icon=None)
    callout(fr, T, S0[24] + 0.1, BB[25] - 0.1, 'ZIP ban gayi', 960, 170, color=GREEN, icon=I.check(34, WHITE, GREEN))
    # fast forward badge
    a = e_out(prog(T, BB[25] + 0.2, 0.3)) * (1 - e_in(prog(T, BB[26] - 0.35, 0.3)))
    if a > 0.01:
        c = chip('baaki sab isi tarah  (fast forward)', 30, NAVY, WHITE, 'B', 30, 12, shadow=True)
        blit(fr, c, 960, 170, 1, a)
        sh = 1.0 + 0.1 * math.sin(T * 8)
        blit(fr, I.play(44, MAGENTA), 960 - c.w / 2 - 40, 170, sh, a)
        blit(fr, I.play(44, MAGENTA), 960 - c.w / 2 - 12, 170, sh, a)


def ov_r9(fr, T, rc):
    step_ui(fr, T, BB[32], 5, 'Har skill ko ZIP karo', 'Compress', t1=BB[34])
    a = e_out(prog(T, S0[33] + 0.5, 0.3)) * (1 - e_in(prog(T, BB[34] - 0.3, 0.3)))
    if a > 0.01:
        c = chip('thoda skip kar rahe hain', 30, NAVY, WHITE, 'B', 30, 12, shadow=True)
        blit(fr, c, 960, 170, 1, a)
        sh = 1.0 + 0.1 * math.sin(T * 8)
        for k in range(2):
            blit(fr, I.play(44, MAGENTA), 960 - c.w / 2 - 40 + k * 28, 170, sh, a)


def ov_r10(fr, T, rc):
    a = e_out(prog(T, BB[34] + 0.3, 0.4)) * (1 - e_in(prog(T, BB[35] - 0.2, 0.3)))
    if a > 0.01:
        c = chip('13 / 13  ZIP ready', 40, GREEN, WHITE, 'B', 40, 16, icon=I.check(48, WHITE, GREEN), shadow=True)
        blit(fr, c, 960, 170, 1, a * 1.0)
    for k in range(13):
        pass


def ov_r11(fr, T, rc):
    step_ui(fr, T, BB[35], 6, 'Claude kholo', 'claude.ai')
    pop(fr, chip('Ab Claude mein add karna hai', 32, WHITE, NAVY, 'B', 30, 12, icon=I.claude(44, False)), 960, 170, T,
        BB[35] + 0.3)


def ov_r12(fr, T, rc):
    step_ui(fr, T, BB[35], 6, 'Claude kholo', 'claude.ai')
    typed_bar(fr, T, S0[36] + 1.0, cl(36, 1) + 0.2, 'Claude AI', 190)


def ov_r13(fr, T, rc):
    step_ui(fr, T, BB[35], 6, 'Claude kholo', 'claude.ai')
    callout(fr, T, S0[37] + 0.3, S0[37] + 2.9, 'Pehli link: Claude sign-in', 960, 170, icon=I.claude(34, False))
    callout(fr, T, cl(37, 1) + 0.5, BB[38] - 0.1, 'Google se sign in', 960, 170, icon=I.chrome(34))


def ov_r14(fr, T, rc):
    step_ui(fr, T, BB[35], 6, 'Claude kholo', 'claude.ai', t1=BB[40] - 0.2)
    callout(fr, T, S0[38] + 0.1, BB[39] - 0.1, 'Koi bhi account chalega', 960, 170, icon=I.person(34, WHITE))
    callout(fr, T, S0[39] + 0.1, BB[40] - 0.1, 'Continue  =  sign in ho gaya', 960, 170, color=GREEN,
            icon=I.check(34, WHITE, GREEN))


def ov_r15(fr, T, rc):
    step_ui(fr, T, BB[40], 7, 'Settings kholo', 'Claude')
    crumbs(fr, T, ['Profile', 'Settings', 'Capabilities'], [S0[40] + 0.8, S0[41] + 1.0, S0[42] + 0.2], 160, BB[43])
    callout(fr, T, S0[40] + 0.8, S0[41], 'Neeche left corner mein profile', 520, 850)


def ov_r16(fr, T, rc):
    step_ui(fr, T, BB[43], 8, 'Code Execution ON', 'Capabilities', t1=BB[46])
    t_card = S0[43] + 2.3
    card = shape_spr(560, 190, 34, WHITE, None, 0, True, 34, 16, 0.24)
    a = e_out(prog(T, t_card, 0.4)) * (1 - e_in(prog(T, BB[46] - 0.3, 0.3)))
    if a > 0.01:
        yy = 400
        blit(fr, card, 1520, yy, 1, a)
        t1 = text_spr('Code execution and', 28, 'B', NAVY)
        t2 = text_spr('file creation', 28, 'B', NAVY)
        blit(fr, t1, 1520 - 260 + 30 + t1.w / 2, yy - 38, 1, a)
        blit(fr, t2, 1520 - 260 + 30 + t2.w / 2, yy - 4, 1, a)
        # toggle state: ON -> (s45) OFF -> ON
        t_off, t_on = S0[45] + 0.2, cl(45, 1) + 0.1
        on = not (t_off <= T < t_on)
        k = e_out(prog(T, t_off if not on else t_on, 0.25)) if T >= t_off else 1.0
        pos = 1.0 if on else 0.0
        if T >= t_off:
            pos = (1 - k) if T < t_on else k
        col = tuple(int(lerp(c0, c1, pos)) for c0, c1 in zip((200, 198, 220), GREEN))
        trk = shape_spr(110, 54, 27, col, None, 0, False)
        blit(fr, trk, 1520 + 120, yy + 40, 1, a)
        knob = shape_spr(44, 44, 22, WHITE, None, 0, True, 6, 2, 0.3)
        blit(fr, knob, 1520 + 120 - 28 + 56 * pos, yy + 40, 1, a)
        lab = chip('ON  rehna chahiye', 26, GREEN, WHITE, 'B', 22, 8, shadow=False) if on else \
            chip('OFF hai?  ON karo', 26, RED, WHITE, 'B', 22, 8, shadow=False)
        blit(fr, lab, 1520 - 100, yy + 40, 1, a)


def ov_r17(fr, T, rc):
    step_ui(fr, T, BB[46], 9, 'Skills mein upload', 'Settings > Skills')
    crumbs(fr, T, ['Skills', '+ Add', 'Upload skill'], [S0[46] + 0.2, cl(46, 1) + 0.5, cl(46, 2) + 0.2], 160, BB[48])
    a = e_out(prog(T, S0[47] + 0.1, 0.4)) * (1 - e_in(prog(T, BB[48] - 0.3, 0.3)))
    if a > 0.01:
        box = shape_spr(420, 150, 30, WHITE, (216, 190, 250), 3, True, 30, 14, 0.2)
        blit(fr, box, 1560, 300, 1, a)
        blit(fr, I.zipfolder(64), 1440, 300 + 6 * math.sin(T * 5), 1, a)
        blit(fr, I.uparrow(48, MAGENTA), 1520, 300, 1, a)
        t = text_spr('drag & drop bhi', 26, 'B', NAVY)
        blit(fr, t, 1620, 300, 1, a)


def ov_r18(fr, T, rc):
    step_ui(fr, T, BB[48], 10, 'ZIP files select karo', 'Downloads')
    a = e_out(prog(T, S0[49] + 0.3, 0.4)) * (1 - e_in(prog(T, BB[50] - 0.2, 0.3)))
    if a > 0.01:
        crumbs(fr, T, ['Downloads', 'instagram-agent-skill-main', 'skills'], [S0[48] + 0.4, cl(49, 1), cl(49, 3)], 160, BB[50])
    callout(fr, T, S0[51] + 0.3, E0[51] + 0.2, 'Sirf wahi ZIP files select karo', 960, 170, icon=I.zipfolder(34))
    callout(fr, T, E0[51] - 0.7, BB[52] + 0.8, 'Open', 1560, 880, color=BLUE)


def ov_r19(fr, T, rc):
    step_ui(fr, T, BB[52], 11, 'Upload ho rahi hain', 'Claude Skills', t1=BB[55])
    p0, p1 = BB[52] + 0.5, BB[52] + 3.0
    p = e_io(prog(T, p0, p1 - p0))
    n = int(p * 12 + 0.001) if T < BB[54] else 13
    if T >= BB[54]:
        p = 1.0
    a = e_out(prog(T, p0 - 0.3, 0.4)) * (1 - e_in(prog(T, BB[55] - 0.3, 0.3)))
    if a > 0.01:
        done = n >= 13
        card = shape_spr(560, 150, 34, WHITE, GREEN if done else None, 4 if done else 0, True, 34, 16, 0.24)
        blit(fr, card, 1540, 280, 1, a)
        txt = '13 / 13 skills add ho gayi' if done else f'Upload ho rahi hain  {n} / 13'
        t = text_spr(txt, 28, 'B', GREEN if done else NAVY)
        blit(fr, t, 1540 + (24 if done else 0), 262, 1, a)
        if done:
            blit(fr, I.check(40), 1540 - t.w / 2 - 16 + 0, 262, 1, a)
        bg_ = shape_spr(470, 14, 7, (232, 228, 246), None, 0, False)
        blit(fr, bg_, 1540, 312, 1, a)
        fg = shape_spr(max(int(470 * (1.0 if done else p)), 14), 14, 7, (GREEN, (90, 220, 160)) if done else (VIOLET, MAGENTA), None, 0, False)
        blit(fr, fg, 1305 + fg.w / 2, 312, 1, a)


def ov_c7(fr, T, rc):
    step_ui(fr, T, BB[62], 12, 'Skill ke contents', 'Har skill ke andar', t1=BB[63])
    callout(fr, T, S0[62] + 0.8, BB[63] - 0.1, 'Har skill ke Contents mein jaakar dekho', 960, 170, icon=I.search(34, WHITE))


# =================================================================== definitions
def build():
    R = []
    R.append(Rec('r1', 10, 11, [(BB[10], BB[11], 8.0, 10.9)], ov_r1, fade_in=True))
    R.append(Rec('r2', 11, 12, [(BB[11], BB[12], 10.9, 35.0)], ov_r2))
    R.append(Rec('r3', 12, 13, [(BB[12], BB[13], 35.0, 44.0)], ov_r3))
    R.append(Rec('r4', 13, 14, [(BB[13], BB[14], 44.0, 47.0)], ov_r4))
    R.append(Rec('r5', 14, 16, [(BB[14], BB[15], 47.0, 58.6), (BB[15], BB[16], 58.6, 60.9)], ov_r5))
    R.append(Rec('r6', 16, 20, [(BB[16], BB[17], 60.9, 63.8), (BB[17], BB[18], 63.8, 65.3), (BB[18], BB[19], 65.3, 68.2),
                                  (BB[19], BB[20], 68.2, 72.6)], ov_r6, zoom=zoom_r6))
    R.append(Rec('r7', 20, 23, [(BB[20], BB[21], 73.0, 79.5), (BB[21], BB[22], 79.5, 84.9), (BB[22], BB[23], 84.9, 87.8)], ov_r7))
    R.append(Rec('r8', 23, 26, [(BB[23], cl(23, 1) + 0.1, 88.0, 90.3), (cl(23, 1) + 0.1, BB[24], 90.3, 97.5), (BB[24], BB[25], 97.5, 100.3), (BB[25], BB[26], 100.3, 135.0)],
                 ov_r8, fade_out=True))
    R.append(Rec('r9', 32, 34, [(BB[32], BB[34], 214.0, 231.0)], ov_r9, fade_in=True))
    R.append(Rec('r10', 34, 35, [(BB[34], BB[35], 231.0, 243.8)], ov_r10))
    R.append(Rec('r11', 35, 36, [(BB[35], BB[36], 243.8, 246.3)], ov_r11))
    R.append(Rec('r12', 36, 37, [(BB[36], BB[37], 246.3, 252.5)], ov_r12))
    R.append(Rec('r13', 37, 38, [(BB[37], BB[38], 252.5, 264.0)], ov_r13))
    R.append(Rec('r14', 38, 40, [(BB[38], BB[40], 264.0, 277.5)], ov_r14))
    R.append(Rec('r15', 40, 43, [(BB[40], BB[41], 277.5, 286.0), (BB[41], BB[42], 286.0, 292.0), (BB[42], BB[43], 292.0, 296.5)],
                 ov_r15))
    R.append(Rec('r16', 43, 46, [(BB[43], BB[46], 296.5, 313.0)], ov_r16))
    R.append(Rec('r17', 46, 48, [(BB[46], BB[48], 313.0, 322.5)], ov_r17))
    R.append(Rec('r18', 48, 52, [(BB[48], BB[52], 322.5, 351.0)], ov_r18))
    R.append(Rec('r19', 52, 55, [(BB[52], BB[54], 351.0, 400.0), (BB[54], BB[55], 400.0, 414.0)], ov_r19, fade_out=True))
    R.append(Rec('r20', 62, 63, [(BB[62], BB[63], 468.0, 478.0)], ov_c7, fade_in=True, fade_out=True))
    return R
