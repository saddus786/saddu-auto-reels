"""scenes.py  -  YOUR scene list for this video.  Copy to <project>/scenes.py and edit.

Rules of thumb (see references/style-guide.md):
 * every scene is a function f(fr, T, d, t0):  fr = frame (RGB uint8), T = global time (s), d = scene length, t0 = scene start
 * time cues come from the voiceover:  S0[i] = when sentence i starts being spoken, cl(i,k) = start of subtitle clause k,
   BB[i] = boundary before sentence i  -> anchor every element to these, never to guessed seconds
 * keep layout relative to W,H / CX (works for landscape 1920x1080 AND vertical 1080x1920);  vertical: stay inside
   SAFE_TOP..H-SAFE_BOTTOM and above sub_top()
 * scenes must cover the whole audio with no gaps:  G/R(name, first_sentence, last_sentence_exclusive, ...)
"""
from common import *
from scene import G, R, Rec


# ---------------------------------------------------------------- graphic scene example: hook
def hook(fr, T, d, t0):
    t = BB[0]
    Line([('Claude mein', None)], fs(84)).draw(fr, CX, CY - 160, T, t + 0.2, mode='pop')
    Line([('Instagram Skills', [VIOLET, MAGENTA])], fs(96)).draw(fr, CX, CY - 40, T, t + 0.5, mode='pop')
    pop(fr, chip('13 skills', 40, NAVY, WHITE, 'B', 36, 16, icon=I.sparkle(44, WHITE)), CX, CY + 110, T, S0[1] if len(S0) > 1 else 1.0)


# ---------------------------------------------------------------- recording scene example
def rec_overlay(fr, T, rc):
    step_ui(fr, T, rc.t0 + 0.2, 1, 'Chrome kholo', 'Google')
    # ring exactly when the click happens in the raw recording (raw second 12.5):
    t_click = rc.raw_T(12.5)
    x, y = rc.m(T, 960, 540)                       # recording pixel -> canvas pixel (handles zoom/vertical card)
    ring_pulse(fr, T, t_click - 0.6, t_click + 0.5, x, y, 50)
    callout(fr, T, t_click - 0.5, t_click + 0.4, 'Yahan click karo', x, y - 90)


# ---------------------------------------------------------------- outro
def outro(fr, T, d, t0):
    outro_card(fr, T, t0 + 0.1, BRAND, logo='monogram')


def build():
    n = len(S0)
    sc = [
        G('hook', 0, 2, hook),
        R('rec1', 2, 4, [(BB[2], BB[4], 10.0, 20.0)], rec_overlay, fade_in=True, fade_out=True),
        G('outro', 4, n, outro),
    ]
    return sc
