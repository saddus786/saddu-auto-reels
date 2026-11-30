# Engine API + recipes

In `scenes.py`: `from common import *` and `from scene import G, R, Rec` (render.py has already called `init()`).
Globals you get: `W, H, CX, CY, FORMAT, SAFE_TOP, SAFE_BOTTOM, FPS`, colours, timeline `S0, E0, B0, BB, CL, TOTAL, BRAND`, helpers below.

## Timeline
* `S0[i]` / `E0[i]` - when sentence i starts / ends being spoken. `BB[i]` - boundary before sentence i (use for scene starts); `BB[len(S0)]` = end.
* `cl(i, k)` - start time of clause k of sentence i (the `|` parts of your subtitle line). Use for cues *inside* a sentence.
* Scene constructors: `G(name, i0, i1, fn)` graphic scene over sentences i0..i1-1; `R(name, i0, i1, shots, overlay, fade_in=, fade_out=, zoom=)` recording scene;
  `Gt(name, t0, t1, fn)` graphic scene by seconds. `build()` returns the list; scenes must tile 0..end.

## Drawing primitives (core.py)
* `blit(fr, spr, x, y, s=1, alpha=1, rot=0)` - draw sprite centred at x,y (sub-pixel, alpha, scale, rotation in radians)
* `shape_spr(w, h, r, fill, border=None, bw=0, shadow=True, blur=26, dy=14, sa=.16, angle=35)` - rounded rect. `fill` = colour or tuple of colours (gradient)
* `text_spr(txt, size, wt='B'|'M'|'R'|'L'|'I'|'SI', color=NAVY, grad=(c1,c2), shadow=None)`; `text_w(txt,size,wt)`; `para(lines,size,...)`
* `Line(parts, size, wt='B')` kinetic headline: `parts=[('plain words', None), ('gradient words', [VIOLET, MAGENTA]), ('red', RED)]`;
  `.draw(fr, cx, cy, T, t0, stag=.07, dur=.45, mode='up'|'pop'|'down', alpha=1)`; `.w` = width (use it for layout)
* `chip(txt, size=30, bg=WHITE, fg=NAVY, wt='M', padx=26, pady=12, icon=None, shadow=True)` pill; `icon` = a sprite
* `ring(fr,x,y,r,alpha,color,th)`, `rect_outline(fr,cx,cy,w,h,alpha,color,th,r)`, `spotlight(fr,cx,cy,w,h,strength)` (dims everything else), `zoom_frame`
* easing: `e_out, e_out5, e_io, e_in, e_back, lerp, clamp, prog(T, t0, dur)` (0..1 progress)
* colours: `NAVY INK GREY VIOLET MAGENTA BLUE GREEN RED ORANGE AMBER WHITE LILAC` (override via palette.json)

## Helpers (common.py)
* `pop(fr, spr, x, y, T, t0, dur=.5, dy=34, out=None, s=1, drift=0)` - enter at t0, leave at `out`; returns alpha
* `bob(T, amp, speed, phase)` float offset; `click_scale(T, tc)` squash on click; `kf(T, [(t,v),...])` smooth keyframes; `fs(size)` shrink for vertical
* `italic_small(txt, size)` Lora italic lead-in line
* `cursor_to(fr, T, [(t,x,y),...])` animated cursor; `typed_bar(fr, T, t0, t1, "text")` big typing bar; `crumbs(fr, T, ['A','B','C'], [tA,tB,tC])`
* `step_ui(fr, T, t0, n, label, tag=None, t1=None)` STEP chips; `callout(fr,T,t0,t1,txt,x,y,color,icon)`; `ring_pulse(fr,T,t0,t1,x,y,r)`
* `draw_pip` (via config), `outro_card(fr, T, t0, BRAND, logo='monogram'|'logo')`
* `I.` icons: `ig yt bell check cross chrome claude whatsapp phone_call heart comment send play reel clock search zipfolder folder github sparkle lock uparrow cursor person`
  (all `I.name(size)`; some take a colour), `I.logo_circle(d)`, `I.logo_card(w)`, `I.monogram(letter, color, size)`.
  Need another icon? draw it with PIL at 4x like `icons.py` does, or use `shape_spr + text_spr`.

## Recipes

### Hero headline (works in both formats)
```python
def title(fr, T, d, t0):
    t = BB[3]
    pop(fr, italic_small('socho agar Claude', fs(40)), CX, CY-190, T, t+0.1)
    Line([('tumhari video ka', None)], fs(80)).draw(fr, CX, CY-90, T, t+0.3, mode='pop')
    Line([('poora kaam', [VIOLET, MAGENTA])], fs(100)).draw(fr, CX, CY+30, T, cl(3,1))   # cue on a clause
```
### Cards that land with the words
```python
items = [('Reel ideas', I.reel(52, MAGENTA), cl(4,1)), ('Captions', I.comment(52, VIOLET), cl(4,2)), ('DMs', I.send(52, BLUE), cl(4,3))]
for k, (name, ic, tt) in enumerate(items):
    y = CY - 150 + k*150 if FORMAT == 'vertical' else 260 + k*150
    x = CX if FORMAT == 'vertical' else CX + 380
    a = pop(fr, shape_spr(560, 118, 28, WHITE), x, y, T, tt-0.1, out=BB[5]-0.2)
    if a > 0:
        blit(fr, ic, x-200, y, 1, a); blit(fr, text_spr(name, 32, 'B', NAVY), x+10, y, 1, a)
```
### Feature card with a tiny live visual
`feature_card`-style: white card, coloured icon tile, title, small tool chip, and a mini visual (bars growing, score counting, bubbles, stack, calendar dots).
See `examples/part2_landscape/g2.py` (`feature_card`, `vis_*`).
### Follow / Subscribe / bell with a cursor
`examples/part2_landscape/g2.py`: `profile_card`, `p3` (subscribe + ringing bell: `blit(..., rot=0.35*sin((T-tb)*16)*exp(-(T-tb)*2.2))`), `o2`.
### Recording scene with highlights
```python
def ov(fr, T, rc):
    step_ui(fr, T, rc.t0+0.2, 2, 'Download ZIP', 'GitHub repo')
    tc = rc.raw_T(49.0)                                    # when raw second 49 is on screen
    x, y = rc.m(T, 1229, 382)                              # recording pixel -> canvas (zoom/vertical aware)
    ring_pulse(fr, T, tc-0.4, tc+0.6, x, y, 46)
    callout(fr, T, tc-0.3, tc+0.6, 'Code button', x, y-80)
R('step2', 14, 16, [(BB[14], BB[15], 47.0, 58.6), (BB[15], BB[16], 58.6, 60.9)], ov, fade_in=True,
  zoom=lambda T: zinfo(T, [(BB[14], 1.0, 960, 540), (BB[14]+2, 1.7, 1229, 382), (BB[15], 1.0, 960, 540)]))
```
### Typed search for tiny typing
`typed_bar(fr, T, S0[11]+1.4, cl(11,2)+1.2, 'github jake instagram agent skill')` inside the overlay; the recording keeps running underneath.
### Fast-forward badge
```python
a = e_out(prog(T, t0, .3)) * (1 - e_in(prog(T, t1-.35, .3)))
blit(fr, chip('baaki sab isi tarah (fast forward)', 30, NAVY, WHITE, 'B'), CX, 170, 1, a)
```
### Waiting time with a PiP
`config.json`: `"pip": [{"t":[102,148.6], "raw":[135,214], "src":"main", "label":"ZIP ho rahi hain"}]` - the recording plays small in the corner
(top-right landscape / top-centre vertical) for the whole stretch while your graphic scenes play. Keep graphics ~300 px away from the corner.
### Counter / progress
```python
n = int(13 * e_io(prog(T, t0, 3.0)))
blit(fr, chip(f'Upload ho rahi hain  {n} / 13', 28, WHITE, NAVY, 'B'), x, y)
bar = shape_spr(max(int(470*p), 14), 14, 7, (VIOLET, MAGENTA), None, 0, False)
```
### End card
```python
def outro(fr, T, d, t0): outro_card(fr, T, t0 + 0.1, BRAND, logo='monogram')      # or logo='logo' for the full logo circle
```

## Performance notes
* All sprites are cached by arguments (`lru_cache`): build chips/shapes inside the scene function freely; the first frame pays, later frames are cheap.
* Full-frame ops (`spotlight`, big warps) cost ~30-60 ms per frame: use them only on a few scenes.
* Avoid per-frame loops over thousands of pixels in Python; use numpy slices (see `ring`, `draw_progress`).
