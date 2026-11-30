# Reel (vertical) vs long video (landscape)

| | Landscape (long / YouTube) | Vertical (reel / short) |
|---|---|---|
| `config.format` | `landscape` | `vertical` |
| Canvas | 1920x1080 | 1080x1920 |
| Safe zone | keep content above `sub_top()`, 40 px margins | **top 150 px and bottom 250 px stay empty**; subtitles sit just above the bottom band |
| Subtitle | 40 px, max 1380 px wide | 44 px, max 880 px wide, wraps to 2-3 lines |
| Recording | 16:9 recording is full-bleed | rounded **card** (1000 px wide) showing a cover-crop - use zoom keyframes to follow the action; portrait phone recordings are shown whole in a tall card |
| Step chips | top-left + tag top-right | top (below safe margin), tag chip underneath |
| Pace | 1 idea per 5-15 s, recordings can run 10-30 s | 1 idea per 2-4 s, hook in the first second, recordings 3-6 s crops |
| Titles | 2-3 lines, size 70-100 | 2-4 stacked short lines, size 80-110 (`fs()` shrinks 14%) |
| Layouts | side-by-side columns work | stack vertically (cards one under another), single column |

Writing layout code that works in both: use `CX, CY, W, H`, relative offsets, `fs(size)`, and branch on `FORMAT` where columns would become rows:
```python
if FORMAT == 'vertical': xs, ys = [CX]*3, [CY-300, CY, CY+300]
else:                    xs, ys = [CX-480, CX, CX+480], [CY]*3
```
Check both `test` frames when the user wants both formats (render twice with two `config.json` files in two project folders; scenes can be shared with `import`).

## Recording details
* `RecView` picks the layout from the source aspect ratio. Overlay coordinates are in **decoded recording pixels**; always draw rings with
  `x, y = rc.m(T, px, py)`.
* Vertical + landscape recording: the card shows the central crop (~1260 of 1920 px wide). Zoom with `zoom=lambda T: zinfo(T, [(t, z, fx, fy), ...])`
  to move the crop (fx, fy = focus in recording pixels, z >= 1).
* Phone screen recordings (portrait): shown fully; great for reels about apps. Taps: put a ring at the tap position.
* Audio of recordings is discarded (voiceover only).

## Output
H.264 High, yuv420p, bt709, 30 fps, AAC 192 kbps, `+faststart`. Reels: <= 90 s for Shorts/Reels limits unless the user says otherwise.

## Vertical layout tip
In a recording scene the card sits at y 420-1250. The free band above it (y ~300-400, below the STEP chips) is the place for a big one-line
headline of what the step does ("Code pe click karo"); the band below the card (y 1260-1600) is for a callout/checklist. Use `Line(...)` in the overlay.
