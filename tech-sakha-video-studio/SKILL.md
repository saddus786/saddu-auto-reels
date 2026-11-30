---
name: tech-sakha-video-studio
description: Build premium motion-graphics videos (reels 1080x1920 or long/YouTube 1920x1080 MP4) from a script + voiceover + branding details, optionally with screen-recording/B-roll and a reference video for style. Light premium look - soft gradient background, kinetic headlines, floating UI cards, step chips, callouts, synced subtitles, light SFX, branded end card. Use this skill whenever the user wants an explainer, tutorial, promo, reel, YouTube video, "motion graphics video", "voiceover ke saath video", "script se video bana do", "meri tarah premium video", or gives a script/voiceover/tutorial recording/logo and asks for a finished video - even if they never say "skill" or "motion graphics". Also use when they want a video made in the style of a reference video or a previous Tech Sakha video.
---

# Tech Sakha Video Studio

Turns **script + voiceover + branding (+ recordings + reference)** into a finished, voiceover-synced MP4 with premium
motion graphics. The visuals are drawn by Python (numpy/OpenCV/PIL) and encoded with ffmpeg, so it works in the Claude
sandbox with *Code execution and file creation* enabled - no editing software, no internet needed.

Everything is built from small reusable pieces (engine in `scripts/engine/`), but **you design every scene yourself**
for the specific script - there is no fixed template to fill. Quality comes from: (1) timing every visual to the
voiceover, (2) showing recordings at a readable pace with highlights, (3) never leaving the screen static.

## The 6 inputs (collect first)

Read `INPUTS_TEMPLATE.md` to the user if anything is missing. Ask once, briefly, for what is missing; proceed with
sensible defaults for optional items and *say which defaults you used*.

| # | Input | Required? | If missing |
|---|-------|-----------|-----------|
| 1 | **Script** (spoken words; Hindi/Hinglish/English/any) | yes | ask - you cannot invent the script |
| 2 | **Voiceover audio** (mp3/wav/m4a/mpeg) | yes | ask - length of video = length of audio |
| 3 | **Branding**: name, handle, phone/CTA, services, logo file, colours | yes (at least name + logo or letter) | ask. Never reuse another person's details (see `templates/brand.example.json` - example only) |
| 4 | **B-roll / key images / screen recordings** | only if the video shows software or footage | design everything with motion graphics |
| 5 | **Format**: reel (vertical 1080x1920) or long video (1920x1080) | yes | ask; reel/short/shorts/Instagram -> vertical, YouTube/tutorial/long -> landscape |
| 6 | **Reference video(s)** whose style they like | optional | use the default Tech Sakha look (light pastel, Poppins) |

Also ask (or infer) the **subtitle language**: Roman Hinglish is the default for Hindi speakers (the bundled Poppins font
has no Devanagari). If they want Devanagari/other scripts on screen, ask for a `.ttf` of that script and set
`sub_font_medium` / `sub_font_bold` in `config.json`.

## Quick start (details in `references/workflow.md`)

```bash
SK=/mnt/skills/user/tech-sakha-video-studio          # path where this skill is installed (check with ls /mnt/skills/*)
bash $SK/scripts/env_check.sh                         # ffmpeg, python libs, CPU count
mkdir -p /home/claude/proj && cd /home/claude/proj    # copy the user's uploads here (uploads dir is read-only)
python3 $SK/scripts/align_vo.py --audio vo.mp3 --script script.txt --subs subs.txt --project .   # timing.json + vo.wav
cp $SK/templates/config.example.json config.json      # format, recordings, logo, palette
cp $SK/templates/scenes_template.py scenes.py         # then write the scenes (see cookbook)
python3 $SK/scripts/render.py . info                  # scene table + coverage check (no gaps allowed)
python3 $SK/scripts/render.py . test 5 20 42          # PNG frames -> shots/ ; LOOK at them
(setsid nohup python3 $SK/scripts/render.py . render > render.log 2>&1 < /dev/null &)   # long render, detached
python3 $SK/scripts/sfx.py .                          # optional light SFX -> mix.wav
python3 $SK/scripts/render.py . mux                   # out/final.mp4
```

## Workflow (summary)

1. **Set up & check environment.** `env_check.sh`. One CPU core renders ~2-3 s of compute per video second, so a
   5-minute video takes ~15 min of rendering: run it detached and poll (`sleep 240; tail render.log`). A plain
   `cmd &` inside a tool call gets killed when the call ends - always `setsid nohup ... < /dev/null &`.
2. **Prepare text.** `script.txt` = one spoken sentence per line (split long paragraphs at sentence ends).
   `subs.txt` = the on-screen subtitle for each line (same count): `|` breaks a line into timed clauses of ~3-6
   words, `*word*` highlights key words (1-2 per line). Romanise if the user wants Hinglish.
3. **Align voiceover** with `align_vo.py` (pause-based; there is no speech recogniser). Read the printed table and
   the CHECK warnings; if the audio differs from the script anywhere, tell the user.
4. **Style.** Default = light premium look (`references/style-guide.md`). If a reference video is given run
   `palette_from_ref.py`, **look at the sheet**, then adapt palette/layout (never copy their footage or logo - only style).
5. **Understand recordings** (if any): `make_sheets.py` contact sheets, then finer sheets and exact stills for each
   click. Write down raw timestamps of every action and measure pixel coordinates of click targets.
6. **Plan scenes** = one block per idea, aligned to sentence indices. Mix recording scenes with motion-graphic scenes;
   where there is no recording, *illustrate what the speaker says* (cards, icons, diagrams, counters, mock UIs).
7. **Write `scenes.py`** with the engine API (`references/scene-cookbook.md`). Anchor every element to `S0[i]`, `cl(i,k)`,
   `BB[i]`; keep layout relative to `W, H, CX, CY`.
8. **Test frames** at 2-3 moments per scene, view them in grids, fix overlaps / off-target rings / unsafe text.
9. **Render detached, mux, QA** frames from the final MP4 (esp. transitions, subtitles, end card).
10. **Deliver**: copy `out/final.mp4` to `/mnt/user-data/outputs/`, `present_files`, then a short note: format, length,
    assumptions, what to double-check.

## Non-negotiables (these made the first videos work)

* **Sync is the product.** Visual events happen when the words are spoken; recording clicks are highlighted when the
  voice says them. A graphic that arrives 2 s late feels wrong; use `cl(i,k)` for clause-level cues.
* **Recordings must be readable.** Slow down (0.6-1x) on the important action, fast-forward waiting/repetition (6-12x)
  with a visible badge, zoom into tiny UI, add step chips + callouts + rings. Use VO silences for graphics.
  Only draw a ring when you verified the target's pixel position **at that exact raw timestamp** (raw recordings often
  have baked-in zoom, so coordinates change between moments).
* **No dead air.** A new visual event at least every 2-4 s; entrances use ease-out + slight overshoot; scenes fade
  elements out before cutting. Do not leave the same static card on screen for more than ~4 s.
* **Safe zones.** Vertical: nothing important in the top 150 px or bottom 250 px, subtitles above the bottom band.
  Landscape: keep graphics above `sub_top()`.
* **Branding is exact.** Use the user's name/phone/handle character-for-character; show the **full logo** (never a
  face-only crop) unless they ask otherwise; end card = logo or monogram + CTA + phone + WhatsApp/Call buttons if given.
* **Do not invent facts** (stats, prices, claims). Demo numbers inside mock UIs must be obviously illustrative or omitted.
  Prices/offers/URLs come only from the script or brand details.
* **Honesty about limits.** Alignment is pause-based, not word-level; tell the user to review once. You cannot promise
  views or reach - the skill reproduces a premium production style and a retention-friendly structure, nothing more.
* **Light SFX only** (whoosh at scene changes, soft pop/click/ding at key moments); voiceover stays dominant.
* Render in **segments** (one MP4 per scene) so a fix only re-renders that scene: delete its `segs/seg_*_name.mp4`.

## Files in this skill

* `references/workflow.md` - every step in detail, commands, how to map recordings to sentences, QA checklist
* `references/style-guide.md` - visual language, palette, typography, motion rules, scene pattern catalogue, retention
* `references/scene-cookbook.md` - engine API (functions, signatures) + copy-paste recipes for common scenes
* `references/format-specs.md` - reel vs long video differences, safe zones, recordings in vertical, phone recordings
* `references/troubleshooting.md` - known problems and fixes
* `templates/` - `scenes_template.py`, `config.example.json`, `brand.example.json`
* `examples/part2_landscape/` - real scene code of a finished 5-minute tutorial (read for patterns)
* `scripts/` - `align_vo.py`, `render.py`, `sfx.py`, `make_sheets.py`, `palette_from_ref.py`, `env_check.sh`, `engine/`
* `assets/fonts/` - Poppins + Lora Italic (SIL OFL licence)
