# Style guide - the "Tech Sakha premium" look

## Visual DNA
* **Background**: very light lilac/white with large soft pastel gradient blobs (violet, pink, sky-blue) that drift slowly. Never flat white, never dark
  (unless the reference demands it - see "Adapting to a reference").
* **Typography**: Poppins Bold for headlines (navy), Poppins Medium for chips/subtitles, Lora *Italic* small lead-in lines in muted grey-violet
  above big headlines ("socho agar Claude...", "roz ka kaam"). Key words in a violet->magenta gradient.
* **Colour roles**: NAVY text, VIOLET/MAGENTA brand gradient, BLUE actions (Follow, Add), GREEN success/check, RED no/warning/YouTube, AMBER highlights/price tags.
* **Surfaces**: white rounded cards (r 28-46) with soft violet shadow, optional 3-4 px pastel border; pill chips; mock UI windows with
  skeleton bars (light grey-lilac rounded lines); circular white badges for big numbers.
* **Icons**: simple flat/gradient (Instagram, YouTube, bell, check, cross, folder/zip, clock, heart, send, sparkle, cursor...) from `icons.py`.
* **Subtitles**: navy rounded pill at the bottom, white Medium text, key words amber Bold, fade/slide per clause. Always on.
* **Progress bar**: 6 px violet->magenta line at the very top.
* **Recording scenes**: recording full-bleed (landscape) or as a rounded card (vertical), `STEP n | label` chips top-left, tag chip top-right, rings/callouts on the action.

## Motion rules
* Entrances: ease-out cubic with slight overshoot (`pop`, `Line.draw(mode='pop'|'up')`), 0.35-0.6 s, staggered 0.07-0.15 s per word/item.
* Exits: fade + 20 px rise before the scene ends (`out=` parameter); the driver adds a 0.2 s fade of the whole scene.
* Idle life: gentle float (`drift=bob(T,6,1.8)`), pulsing rings, blinking caret, spinner, sparkles - something always moves.
* Cursor: use `cursor_to` along a path; click = `click_scale` squash + state change (Follow -> Following, Subscribe -> Subscribed).
* Numbers count up (`int(999*e_out(prog(...)))`), bars grow, lines draw, checklists tick one by one.
* Camera-ish moves on recordings: smooth zoom keyframes (`zinfo`) into the UI part being explained, then back out.
* Never move faster than the eye can read: text must stay still >= 1.2 s after it lands.

## Scene pattern catalogue (pick what illustrates the sentence)
| Spoken idea | Visual pattern |
|---|---|
| Promise / hook | kinetic 2-3 line headline + one icon/phone mock; big number in a white circle with chips orbiting |
| Problem / pain | task cards dropping in one by one with red "!" badges + spinning clock |
| Solution | A + B = C row of icon cards, then "Sab kaam aasan!" and ticking chips |
| Topic title | stacked headline: small / gradient big / small |
| Process overview | 3-5 node row connected by an animated line (download -> zip -> upload) with a moving cursor |
| Tease ("watch till the end") | two cards (Kya karti hai / Kya nahi karti) with skeleton bars + progress bar to the end |
| Software steps | recording + STEP chips + rings + typed bar for tiny typing + breadcrumbs (A > B > C) |
| Waiting | fast-forward badge, PiP of the process, or an unrelated promo graphic scene |
| Follow / subscribe / DM CTA | profile cards with Follow button + cursor, channel card with Subscribe + ringing bell, DM composer typing + send |
| Offer / price | price card with count-up number + benefit chips with checks |
| Workflow explanation | 3 cards connected by arrows with dots flowing along them |
| Feature list | grid of feature cards: icon tile, title, skill/tool chip, tiny live visual (bars, score, bubbles, stack, calendar) |
| "X is NOT done by it" | big red cross over the thing (phone/upload arrow) + red pill; contrast with a green "does" card |
| Recap | big green check + checklist chips appearing one by one |
| Poll / next video | animated vote bars (PHONE vs USE) |
| End | branded end card: logo/monogram, name, CTA line, big phone number, WhatsApp + Call buttons, services line |

## Retention checklist
* Hook payoff in the first 3 s; no logo intro animation before the hook.
* A visual change every 2-4 s (card, word, zoom, ring, counter).
* Re-state the key promise visually before the first step.
* Every step has: chip (what step), callout/ring (where to click), subtitle (what is said).
* Fast-forward boring parts; keep action parts 0.6-1x.
* Mid-video CTA only if the script has one (follow / subscribe) and make it animated, not a static banner.
* End with a clear next action (comment keyword / call / DM) and the branded card.
* Short on-screen text: max ~6 words per headline line; details live in the subtitle.

## Adapting to a reference video
1. `palette_from_ref.py ref.mp4 .` -> `reference_sheet.jpg` + `palette.json` (automatic colours are rough - product colours may sneak in).
2. View the sheet. Write down: background tone (light/dark/gradient), type style (weight, case, gradient words?), surface style
   (glass cards? flat? shadows?), icon style (3D/flat), motion pace (cuts per 10 s), layout (centered / left text + right visual), accent colours.
3. Edit `palette.json`: any constant of `core.py` can be overridden (`NAVY`, `VIOLET`, `MAGENTA`, `BLUE`, `GREEN`, `RED`, `AMBER`, `LILAC`,
   `BG_BASE`, `BG_BLOBS_A/B` = `[cx, cy, rx, ry, [r,g,b], strength]`). Light reference with different hues = just recolour.
4. Layout/pattern differences: change composition in `scenes.py` (e.g. left-text/right-visual like the Amazon-style reference: headline on the left in two weights,
   a floating browser-window mock with 2-3 overlapping cards on the right, gradient on the emphasised words).
5. Dark reference: set `BG_BASE` dark, `NAVY` to near-white for text, `WHITE`-filled cards to dark surfaces (`shape_spr(fill=(30,28,60))`) and keep contrast >= 4.5:1.
6. Take style only - never reproduce the reference's footage, logo, copy or brand.

## Branding
* Logo: show the **entire** logo (`I.logo_circle(d)` fits it in a circle, `I.logo_card(w)` keeps its aspect). Never crop to a face unless asked.
* Name, handle, phone exactly as given. Phone number large on the end card; WhatsApp + Call buttons when a phone exists.
* If the brand wants a simple monogram on the end card: `I.monogram('T', (234,56,78), 200)` (`outro_card(..., logo='monogram')`).
* Mention services as a quiet grey line, not as a sales banner.
