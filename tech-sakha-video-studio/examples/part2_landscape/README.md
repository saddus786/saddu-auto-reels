# Worked example: "Instagram Agent Skill - Part 2" (5:25 landscape tutorial)

Real scene code from the first video made with this style. It was written against an earlier, flat version of the
engine (`from common import *` + hard-coded 1920x1080 pixels), so **do not run it as-is** - read it for patterns:

* `g1.py` - hook (kinetic title + phone grid), welcome, problem cards stacking up, solution, topic title, roadmap
* `g2.py` - promo segment (follow cards, subscribe + bell, workflow diagram, price card, DM mock), feature cards
            (audit / caption / carousel / reels / repurpose / stories / viral), recap checklist, like-subscribe-bell,
            PHONE vs USE vote bars, end card
* `rs.py` - how a whole screen-recording tutorial was cut: shots mapped to sentence boundaries, speed changes,
            zoom keyframes, rings placed at measured pixel coordinates, step chips, breadcrumbs, typed search bar
* `subs_hinglish.py` / `script_sentences.txt` - the 72 sentences and the Hinglish subtitle lines (| = clause, * = highlight)

New projects should use `templates/scenes_template.py` + the current engine API in `references/scene-cookbook.md`.
