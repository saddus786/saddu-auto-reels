# Troubleshooting

| Symptom | Cause / fix |
|---|---|
| Render stops after the tool call returns | the process was killed with the shell: start with `(setsid nohup ... > log 2>&1 < /dev/null &)` |
| `render.py info` says gap/overlap | scenes must tile all frames: check sentence indices passed to `G/R`, last scene must end at `len(S0)` |
| `align_vo.py` fails: more sentences than pauses | merge short sentences; or lower the silence threshold by editing `tries`; or ask for a re-recording with pauses |
| Many CHECK warnings in alignment | script text differs from the audio (ad-libs, skipped lines). Fix the script to what is actually said |
| Subtitle appears early/late by ~0.3-0.5 s | expected for pause-based alignment; shift clause cuts by editing `|` positions, or nudge cues with `+0.2` |
| Ring is off target | the raw recording zoomed at that moment: re-measure on a still at the exact raw second (`rc.raw_time(T)`), or drop the ring and use a callout |
| Raw frame shows "Loading..." in the shot | choose a later raw range (`raw_a`, `raw_b`) |
| Text overlaps subtitle | keep content above `sub_top()`; lower font; move up |
| Boxes touching | leave >= 30 px gaps: card width <= (available - gaps)/n |
| Devanagari shows boxes | Poppins has no Devanagari: use Hinglish on screen or set `sub_font_medium/bold` to a Devanagari .ttf (text via `text_spr(..., wt='SM')`) |
| ModuleNotFoundError cv2/scipy | no network to install; tell the user which libs are missing; scipy is only needed by `sfx.py` (skip SFX) |
| Very slow render | 1 CPU: ~2-3 s per video second. Don't re-render everything; use segments; reduce heavy full-frame operations (`spotlight`, big blurs) |
| Huge MP4 | raise `-crf` (15 -> 20) in `render.py encoder()` |
| Black frame at a cut | `Clip` ran out of frames: shot's `raw_b` beyond the recording length - clamp it |
| First frames of a recording scene look dim | `fade_in=True` crossfades from the background (intended). Use `fade_in=False` after another recording scene |
