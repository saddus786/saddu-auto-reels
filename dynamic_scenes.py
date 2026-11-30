"""Data-driven 3D Luxury Scene Template for automated daily Saddu.com Reels.
Reads plan.json from the same run folder so every card, heading & metric matches the voiceover."""
import os, json, math
import numpy as np
import cv2
from common import *
from core import _paste
from scene import G

GOLD = (236, 186, 86)
GOLD_BRIGHT = (255, 224, 138)
GOLD_DARK = (168, 120, 38)
EMERALD = (24, 212, 168)
OBS_CARD = (16, 22, 34)
OBS_CARD2 = (22, 30, 46)
CRIMSON = (242, 76, 78)
G_OBS = ((14, 20, 32), (24, 34, 52))
L_GOLD = [GOLD, GOLD_BRIGHT]
L_EMERALD = [EMERALD, (110, 245, 212)]

# FIX: Read plan.json from the SAME directory as this scenes.py file
_PLAN_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plan.json")
PLAN = json.load(open(_PLAN_PATH, encoding="utf-8")) if os.path.exists(_PLAN_PATH) else {
    "topic": "Digital Growth",
    "hook_badge": "BUSINESS ALERT",
    "hook_title": "Grow Your Business Online",
    "hook_pill": "24x7 AUTO SYSTEM",
    "problem_line": "Manual follow-up se roz leads miss ho rahi hain?",
    "solution_title": "Smart Solutions",
    "card_bullets": [
        ["Professional Design", "Modern mobile-friendly UI"],
        ["Smart SEO & Speed", "Rank higher on Google"],
        ["24x7 Auto Leads", "Direct WhatsApp inquiries"],
    ],
    "growth_title": "3x Faster Growth!",
    "growth_metrics": ["Online Reach", "Quality Leads", "Daily Sales"],
}


def _persp_warp(rgba, rx_deg=0.0, ry_deg=0.0, scale=1.0):
    h, w = rgba.shape[:2]
    pad = int(max(w, h) * 0.25) + 16
    ow, oh = w + pad * 2, h + pad * 2
    cx0, cy0, cx1, cy1 = w / 2.0, h / 2.0, ow / 2.0, oh / 2.0
    rx, ry = math.radians(rx_deg), math.radians(ry_deg)
    Rx = np.array([[1, 0, 0], [0, math.cos(rx), -math.sin(rx)], [0, math.sin(rx), math.cos(rx)]], np.float64)
    Ry = np.array([[math.cos(ry), 0, math.sin(ry)], [0, 1, 0], [-math.sin(ry), 0, math.cos(ry)]], np.float64)
    R = Ry @ Rx
    src = np.array([[0, 0], [w, 0], [w, h], [0, h]], np.float32)
    dst = np.zeros((4, 2), np.float32)
    for i, (px, py) in enumerate(src):
        v = R @ np.array([(px - cx0) * scale, (py - cy0) * scale, 0.0])
        k = 1350.0 / max(1350.0 + v[2], 200.0)
        dst[i] = [cx1 + v[0] * k, cy1 + v[1] * k]
    M = cv2.getPerspectiveTransform(src, dst)
    return cv2.warpPerspective(rgba, M, (ow, oh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


def blit_3d(fr, spr, x, y, rx=6.0, ry=0.0, s=1.0, alpha=1.0, edge_col=GOLD_DARK):
    if alpha <= 0.01:
        return
    w3d = _persp_warp(spr.a, rx, ry, s)
    dx, dy = -math.sin(math.radians(ry)) * 14, math.sin(math.radians(rx)) * 14 + 5
    a_ch = w3d[..., 3:4].astype(np.float32) / 255.0
    rim = np.zeros_like(w3d)
    for ch in range(3):
        rim[..., ch] = np.clip(edge_col[ch] * a_ch[..., 0], 0, 255)
    rim[..., 3] = w3d[..., 3]
    blit(fr, Spr(rim), x + dx, y + dy, 1.0, alpha * 0.85)
    blit(fr, Spr(w3d), x, y, 1.0, alpha)


def top_hud(fr, tag):
    bname = BRAND.get("name", "Saddu.com").upper()
    lp = chip(bname, 22, OBS_CARD2, GOLD_BRIGHT, "B", 24, 10, shadow=True)
    rp = chip(tag, 20, OBS_CARD2, GREY, "B", 22, 10, shadow=True)
    blit(fr, lp, 56 + lp.w / 2, 192)
    blit(fr, rp, W - 56 - rp.w / 2, 192)


def _fit_size(text, base_sz, max_chars=24, min_sz=30):
    if len(text) <= max_chars:
        return base_sz
    return max(min_sz, int(base_sz * (max_chars / len(text))))


def _split_two_words(title):
    words = title.strip().split()
    if len(words) <= 1:
        return [(title, L_EMERALD)]
    mid = max(1, len(words) // 2)
    return [(" ".join(words[:mid]), L_EMERALD), (" ".join(words[mid:]), None)]


def s_hook(fr, T, d, t0):
    t_out = BB[2] - 0.25 if len(BB) > 2 else t0 + 9.0
    t_prob = BB[1] if len(BB) > 1 else t0 + 4.0
    top_hud(fr, "01 // HOOK")
    a = 1.0 - e_in(prog(T, t_out, 0.25))

    badge = str(PLAN.get("hook_badge", "BUSINESS ALERT")).upper()[:26]
    htitle = str(PLAN.get("hook_title", "Grow Your Business Online"))[:38]
    topic = str(PLAN.get("topic", "Digital Growth"))[:34]
    pill = str(PLAN.get("hook_pill", "24x7 AUTO ENGINE")).upper()[:28]
    prob = str(PLAN.get("problem_line", ""))[:52]

    pop(fr, chip(badge, 22, CRIMSON, WHITE, "B", 24, 8), CX, 285, T, 0.05, out=t_out)
    Line([(htitle, L_GOLD)], _fit_size(htitle, 62, 24, 38), "B").draw(fr, CX, 395, T, 0.15, alpha=a)

    # Main 3D Topic Card (appears on Sentence 1)
    card = shape_spr(840, 420, 34, G_OBS, GOLD, 3, True, 28, 14, 0.45)
    c = card.a.copy()
    oy, ox = (card.h - 420) // 2, (card.w - 840) // 2
    t1 = text_spr(topic, _fit_size(topic, 42, 22, 26), "B", WHITE)
    _paste(c, t1.a, int(ox + 420 - t1.w / 2), int(oy + 150))
    c2 = chip(pill, 23, EMERALD, OBS_CARD, "B", 26, 10, shadow=False)
    _paste(c, c2.a, int(ox + 420 - c2.w / 2), int(oy + 255))
    blit_3d(fr, Spr(c), CX, 770 + bob(T, 7, 1.1), rx=8, ry=math.sin(T * 1.4) * 9, alpha=a)

    # Dynamic Problem Callout Card (pops in right when Sentence 2 starts!)
    if prob:
        p_card = shape_spr(840, 150, 26, OBS_CARD2, CRIMSON, 3, True, 22, 10, 0.4)
        pc = p_card.a.copy()
        poy, pox = (p_card.h - 150) // 2, (p_card.w - 840) // 2
        ptag = chip("THE PROBLEM", 18, CRIMSON, WHITE, "B", 16, 6, shadow=False)
        ptxt = text_spr(prob, _fit_size(prob, 28, 34, 20), "B", WHITE)
        _paste(pc, ptag.a, int(pox + 420 - ptag.w / 2), int(poy + 22))
        _paste(pc, ptxt.a, int(pox + 420 - ptxt.w / 2), int(poy + 84))
        p_in = e_back(prog(T, t_prob, 0.45), 1.2)
        if p_in > 0.01:
            blit_3d(fr, Spr(pc), CX, 1145, rx=6, ry=math.sin(T * 1.5) * 6, alpha=min(1, p_in) * a, edge_col=CRIMSON)


def s_solution(fr, T, d, t0):
    t_out = BB[4] - 0.25 if len(BB) > 4 else t0 + 10.0
    t_cards = BB[3] if len(BB) > 3 else t0 + 3.0
    top_hud(fr, "02 // SOLUTION")
    a = 1.0 - e_in(prog(T, t_out, 0.25))

    stitle = str(PLAN.get("solution_title", "Smart Solutions"))[:28]
    Line(_split_two_words(stitle), _fit_size(stitle, 72, 18, 44), "B").draw(fr, CX, 340, T, t0 + 0.1, alpha=a)

    bullets = PLAN.get("card_bullets", [["Fast Setup", "Ready in days"], ["24x7 Active", "Zero manual effort"], ["More Sales", "Higher conversions"]])
    # Spread the 3 cards smoothly across Sentences 3 & 4
    span = max(1.2, (t_out - t0 - 1.2) / 3.0)
    for k, item in enumerate(bullets[:3]):
        bt = str(item[0])[:28] if len(item) > 0 else f"Benefit {k+1}"
        bs = str(item[1])[:46] if len(item) > 1 else ""
        y = 635 + k * 255
        tk = t0 + 0.35 + k * min(span, 2.2)
        p = e_back(prog(T, tk, 0.45), 1.2)
        if p > 0.01:
            card = shape_spr(840, 200, 30, OBS_CARD2, GOLD if k == 2 else EMERALD, 3, True, 24, 12, 0.4)
            c = card.a.copy()
            oy, ox = (card.h - 200) // 2, (card.w - 840) // 2
            t1 = text_spr(bt, _fit_size(bt, 38, 22, 26), "B", WHITE)
            t2 = text_spr(bs, _fit_size(bs, 23, 38, 18), "M", GREY)
            _paste(c, t1.a, int(ox + 70), int(oy + 54))
            _paste(c, t2.a, int(ox + 70), int(oy + 114))
            blit_3d(fr, Spr(c), CX, y, rx=7, ry=math.sin(T * 1.5 + k) * 7, alpha=min(1, p) * a, edge_col=GOLD_DARK)


def s_growth(fr, T, d, t0):
    t_out = BB[5] - 0.25 if len(BB) > 5 else t0 + 6.0
    top_hud(fr, "03 // RESULTS")
    a = 1.0 - e_in(prog(T, t_out, 0.25))

    gtitle = str(PLAN.get("growth_title", "Real Growth!"))[:26]
    words = gtitle.split()
    if len(words) > 1:
        parts = [(" ".join(words[:-1]), None), (words[-1], L_GOLD)]
    else:
        parts = [(gtitle, L_GOLD)]
    Line(parts, _fit_size(gtitle, 78, 16, 46), "B").draw(fr, CX, 340, T, t0 + 0.1, alpha=a)

    cy = 880 + bob(T, 6, 1.0)
    a_c = pop(fr, shape_spr(860, 480, 34, G_OBS, GOLD, 3, True, 30, 14, 0.45), CX, cy, T, t0 + 0.2, out=t_out)
    metrics = PLAN.get("growth_metrics", ["Online Reach", "Quality Leads", "Daily Sales"])
    cols = [EMERALD, GOLD_BRIGHT, GOLD]
    if a_c > 0.01:
        top = cy - 240
        for k in range(3):
            lbl = str(metrics[k])[:28] if k < len(metrics) else f"Metric {k+1}"
            col = cols[k]
            ry = top + 130 + k * 115
            p_b = e_out5(prog(T, t0 + 0.35 + k * 0.55, 1.1))
            t_sp = text_spr(lbl, 28, "B", WHITE)
            blit(fr, t_sp, CX - 360 + t_sp.w / 2, ry - 22, 1, a_c)
            blit(fr, shape_spr(720, 24, 12, (28, 38, 58), None, 0, False), CX, ry + 20, 1, a_c)
            fw = max(24, int(720 * 0.94 * p_b))
            blit(fr, shape_spr(fw, 24, 12, col, None, 0, False), CX - 360 + fw / 2, ry + 20, 1, a_c)


def s_outro(fr, T, d, t0):
    top_hud(fr, "04 // CONTACT")
    bname = BRAND.get("name", "Saddu.com")
    phone = BRAND.get("phone", "9953646502")
    card = shape_spr(840, 760, 40, G_OBS, GOLD_BRIGHT, 4, True, 36, 18, 0.5)
    c = card.a.copy()
    oy, ox = (card.h - 760) // 2, (card.w - 840) // 2
    for sp, dy in [
        (I.monogram(bname[:1].upper(), GOLD, 168), 140),
        (text_spr(bname, 84, "B", WHITE), 290),
        (text_spr("VISIT OR CALL TODAY", 22, "B", GOLD_BRIGHT), 372),
        (text_spr(phone, 92, "B", grad=(GOLD, GOLD_BRIGHT), angle=12), 464),
    ]:
        _paste(c, sp.a, int(ox + 420 - sp.w / 2), int(oy + dy - sp.h / 2))
    wa = chip("WhatsApp", 34, EMERALD, OBS_CARD, "B", 40, 15, icon=I.whatsapp(42), shadow=True)
    ca = chip("Call Now", 34, GOLD, OBS_CARD, "B", 40, 15, icon=I.phone_call(42, OBS_CARD), shadow=True)
    _paste(c, wa.a, int(ox + 230 - wa.w / 2), int(oy + 605 - wa.h / 2))
    _paste(c, ca.a, int(ox + 610 - ca.w / 2), int(oy + 605 - ca.h / 2))
    p = e_back(prog(T, t0 + 0.1, 0.55), 1.2)
    blit_3d(fr, Spr(c), CX, 820 + bob(T, 8, 1.0), rx=5, ry=math.sin(T * 1.4) * 10, alpha=min(1, p))


def build():
    n = len(S0)
    return [
        G("01_hook", 0, min(2, n), s_hook),
        G("02_solution", min(2, n), min(4, n), s_solution),
        G("03_growth", min(4, n), min(5, n), s_growth),
        G("04_outro", min(5, n), n, s_outro),
    ]
