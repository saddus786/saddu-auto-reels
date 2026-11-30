# Workflow in detail

## 0. Project folder
Uploads live in a read-only folder. Create `/home/claude/proj`, copy (or symlink) the voiceover, script, logo,
recordings, reference videos into it. Everything the engine writes goes there: `timing.json`, `vo.wav`, `segs/`,
`shots/`, `out/`.

`config.json`:
```json
{"format": "landscape", "fps": 30,
 "recordings": {"main": "tutorial.mp4", "second": "other.mp4"},
 "logo": "logo.png", "palette": "palette.json",
 "sub_font_medium": "", "sub_font_bold": "",
 "pip": [{"t": [102.0, 148.6], "raw": [135, 214], "src": "main", "label": "ZIP ho rahi hain"}]}
```
`brand.json` follows `templates/brand.example.json` (fill with the USER's data). `palette`, `pip`, sub fonts optional.

## 1. Script + subtitles
* Split the script into spoken sentences, one per line. Keep the user's words exactly - do not rewrite.
* Subtitle line per sentence (same count). Hinglish romanisation of Hindi: natural spelling (`aap`, `karein`, `hain`).
  Use `|` to cut into clauses at natural breath points (these become separate timed subtitle chunks AND your
  `cl(i,k)` cues). Use `*...*` around 1-2 key words (they render amber + bold).
* Example: `Yahan right side mein aapko *Code* ka button dikhega,|us par click kijiye|aur *Download ZIP* chun lijiye.`

## 2. Align
`python3 align_vo.py --audio X --script script.txt --subs subs.txt --project .`
* Detects pauses with ffmpeg `silencedetect`, then dynamic programming assigns each sentence to a stretch of speech
  proportional to its character count, preferring longer pauses at boundaries. In a 72-sentence test every sentence
  duration landed within a few percent of the prediction.
* Output table: `sentence start-end`. Lines under "CHECK" differ a lot from the prediction: the audio may skip/add
  words there, or two sentences were merged. Look at them, mention them to the user, adjust script lines (merge/split) and re-run.
* If it says there are fewer pauses than sentences, merge very short sentences or ask for a voiceover with clearer pauses.
* A very long silence (>1.5 s) inside the audio is a gift: show a graphic there (download progress, loading, result).

## 3. Reading the recordings
1. `make_sheets.py rec.mp4 sheet.jpg --start 0 --dur 100 --step 5` for every 100 s -> view all sheets. The yellow label is the
   real timestamp. Note scene types: idle desktop, typing, clicking, waiting, repetitive loops.
2. Build a table: *raw time range -> what happens -> which script sentence covers it*.
3. For each click you want to highlight, extract an exact still and measure coordinates **in the decoded size**
   (`RecView.size`, usually the source size capped at 1920): `ffmpeg -ss T -i rec.mp4 -frames:v 1 s.png`, view it, read the
   position. Remember a montage scales coordinates (multiply by source_width / displayed_width).
4. Raw recordings often contain their own zoom-in/zoom-out animation: the same button has different coordinates before/after.
   Put rings only where the layout is stable and verified; otherwise use a callout chip without a pointer.

### Mapping recordings onto voiceover time
A shot is `(g0, g1, raw_a, raw_b)`: output seconds `g0..g1` show raw seconds `raw_a..raw_b`.
* speed = (raw_b-raw_a)/(g1-g0). Aim 0.6-1.2x for the action being explained, 6-12x for repetitive loops.
* Cut shots at sentence/clause boundaries (`BB[i]`, `S0[i]`, `cl(i,k)`) so the picture changes when the voice moves on.
* To place an overlay at a raw moment: `rc.raw_T(raw_seconds, shot_index)` gives the output time.
* Shots must tile the scene exactly (end of one = start of next).
* If the voice says "now click X" but the raw clip clicks earlier/later, retime the shot (slow the lead-in, or split into two shots)
  rather than ringing the wrong moment.
* Long waiting (uploading, zipping, rendering): fast-forward with a badge, or run a small PiP (`config.pip`) while a graphic scene plays.

## 4. Scene planning
Write a table before coding: `scene | sentences | idea | visual | key cues (cl(i,k))`. Typical structure of a tutorial:
hook (the promise, 1-2 s of payoff) -> welcome -> problem -> solution -> topic title -> roadmap -> step scenes
(recording + chips) -> (optional promo/CTA scene during a long wait) -> result -> recap -> subscribe/comment CTA -> branded end card.
For reels: faster - hook in 1 s, one idea per 3-4 s, big text, 1-2 recording crops, CTA card at the end.

## 5. Coding scenes
See `scene-cookbook.md`. Rules: one function per scene, signature `(fr, T, d, t0)`, only global `T` for timing,
no state between frames (pure function of T) - this is what makes segment re-rendering and test frames possible.

## 6. Test loop
`render.py . test 3 9 17 ...` -> `shots/*.png`. View them in a grid (PIL paste) - check: overlaps, text outside safe zone,
subtitle collision (keep content above `sub_top()`), rings on the right target, readable sizes on a phone (min ~26 px text in 1080 wide).
Fix, re-test. Typical first-pass problems: elements too high/low (centre of mass should sit in the middle 60% of the free area), cards touching
(leave gaps >= 30 px), titles overlapping icons (measure with `text_w`).

## 7. Rendering
```bash
(setsid nohup python3 $SK/scripts/render.py . render > render.log 2>&1 < /dev/null &)
sleep 240; tail -3 render.log        # repeat until ALL DONE
```
Scenes already rendered are skipped. To redo a scene delete `segs/seg_<frame>_<name>.mp4` and run `render` again (or name it:
`render scene1 scene2`). Then `sfx.py .` (optional) and `render.py . mux`.

## 8. SFX (optional but nice)
`sfx.py` adds a whoosh at each sentence boundary by default. For precision write `sfx.json` before running:
`{"bounds":[scene start times...], "events":[{"t":12.4,"type":"click"},{"t":30,"type":"ding"}]}` - clicks when a button is pressed,
dings on success/checkmarks, pops when cards land, ticks while typing. Keep total subtle.

## 9. Final QA
Extract frames from `out/final.mp4` at: each scene start+0.5 s, the busiest moments, the last 3 seconds. Check duration == audio,
resolution/format as requested, subtitle spelling, brand details (phone number etc.), no black frames, end card readable.
`ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate final.mp4`.

## 10. Delivery message (short)
Format + length, what the structure is, assumptions (defaults used, demo numbers), alignment is pause-based -> ask them to watch once,
and offer to re-render specific scenes.
