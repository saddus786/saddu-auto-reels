"""AI Motion-Graphics Director v15 (100% Zero-Template From-Scratch Bespoke Visual Engine):
- Builds EVERY Reel's theme, color palette, background texture, custom SVG illustrations,
  crisp SaaS glowing callouts & smooth vector connectors, step-by-step popups, and scene transitions FROM ZERO
  matched directly to each exact spoken Hindi/English sentence!
- Injects real Founder Avatar photo (__FOUNDER_AVATAR__) + live ringing 9953646502 call pill
- Deterministic 30fps window.renderFrame(t) with zero external CDNs."""
import os
import re
import json
import time
import random
import requests
from icon_library import detect_scene_icons


def _extract_html(raw: str) -> str:
    text = raw.strip()
    m = re.search(r"```(?:html)?\s*(<!DOCTYPE html[\s\S]*?</html>)\s*```", text, re.IGNORECASE)
    if m:
        return m.group(1).strip()
    m2 = re.search(r"(<!DOCTYPE html[\s\S]*?</html>)", text, re.IGNORECASE)
    if m2:
        return m2.group(1).strip()
    return text


def _call_gemini_text(prompt: str, temperature: float = 0.85) -> str:
    api_key = os.environ["GEMINI_API_KEY"]
    models = [
        os.environ.get("GEMINI_CODE_MODEL", "gemini-3.5-flash"),
        "gemini-3.6-flash",
        "gemini-3.5-flash-lite",
    ]
    last_err = None
    for attempt in range(3):
        for model in models:
            try:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
                resp = requests.post(
                    url,
                    json={
                        "contents": [{"parts": [{"text": prompt}]}],
                        "generationConfig": {"temperature": temperature, "maxOutputTokens": 24576},
                    },
                    timeout=180,
                )
                if resp.status_code in (429, 500, 503):
                    last_err = f"{model} HTTP {resp.status_code}"
                    time.sleep(5 * (attempt + 1))
                    continue
                if resp.status_code != 200:
                    last_err = f"{model} HTTP {resp.status_code}: {resp.text[:180]}"
                    continue
                return resp.json()["candidates"][0]["content"]["parts"][0]["text"]
            except Exception as e:
                last_err = f"{model} error: {e}"
                time.sleep(3)
    raise RuntimeError(f"Gemini HTML generation failed: {last_err}")


def generate_html_reel(
    plan: dict,
    timing: dict,
    brand_name: str,
    brand_phone: str,
    brand_handle: str,
    avatar_uri: str = "",
) -> str:
    scenes_spec = []
    for idx, sc in enumerate(plan["scenes"]):
        st = timing["scenes"][idx]
        vo_combo = " ".join([sc.get("voiceover_hindi", ""), sc.get("headline", ""), " ".join(sc.get("ui_items", []))])
        matched_icons = detect_scene_icons(vo_combo, max_icons=3)
        scenes_spec.append({
            "index": idx,
            "start_s": round(st["start_s"], 3),
            "end_s": round(st["end_s"], 3),
            "exact_spoken_voiceover": sc.get("voiceover_hindi", ""),
            "headline": sc.get("headline", ""),
            "ui_concept": sc.get("ui_concept", ""),
            "ui_items": sc.get("ui_items", []),
            "matched_brand_icons": [{"label": ic["label"], "svg": ic["svg"]} for ic in matched_icons],
            "subtitle_chunks": st["chunks"],
        })

    fresh_mood = random.choice([
        "Pearl White + Royal Cobalt & Emerald Glassmorphism on subtle architectural dot grid",
        "Warm Ivory Paper + Terracotta Coral & Teal Agency Editorial with soft pastel mesh orbs",
        "Mint Fresh SaaS + Sky Blue & Deep Slate Cards on clean isometric graph grid",
        "Soft Lavender Pastel + Electric Violet & Rose Gold with floating frosted cards",
        "Crisp Sky Blueprint + Sapphire & Amber Gold with dynamic vector flow lines",
        "Sunlit Peach-Cream + Indigo & Mint with bold rounded SaaS bento cards",
    ])
    prompt = f"""You are a world-class Creative Director & Motion-Graphics Coder building a **100% ORIGINAL, ZERO-TEMPLATE 1080x1920 vertical Instagram Reel** in a single self-contained HTML file (`<!DOCTYPE html>...</html>`) for **{brand_name}** (Phone/WhatsApp: **{brand_phone}**, Handle: **{brand_handle}**).

### CRITICAL CREATIVE MANDATE — BUILD EVERYTHING FROM ZERO FOR THIS EXACT SCRIPT!
- **ZERO REUSED TEMPLATES:** Do NOT use any generic dark-red dashboard or fixed 9-tile grid! Invent a **completely fresh visual identity, color palette, background texture, layout composition, custom SVG icons, and animation choreography** crafted specifically for this script's story!
- **CLEAN LUXURY SAAS + 1-ON-1 AGENCY MOTION GRAPHICS FEEL:**
  Make the viewer feel like a sharp human consultant is sitting across from them, drawing and explaining 1-on-1 why this is urgent for their business:
  - **MANDATORY BRIGHT LUXURY LIGHT THEME (DARK/BLACK BACKGROUNDS STRICTLY BANNED!):**
    - `body` background MUST be a vibrant, luminous **LIGHT** gradient/mesh (`#ffffff`, `#f8fafc`, `#eef4ff`, `#ecfdf5`, `#fff7ed`, `#f5f3ff`, `#f0f9ff`) with soft pastel glowing orbs + subtle architectural dot/notebook grid (`rgba(15,23,42,0.07)`).
    - NEVER use black, charcoal, or dark navy backgrounds (`#000`, `#07090f`, `#0b0f19`, `#111827`). Use crisp pure-white floating cards (`#ffffff`), rich colored borders, soft luxury shadows (`0 28px 70px rgba(15,23,42,0.12)`), vibrant accent pills, and crisp `#0f172a` dark slate text!
  - Use **clean, crisp luxury SaaS animations** (NO messy hand-drawn red circles or scribbles!): smooth glowing badge highlights, crisp vector flow arrows, step-by-step progressive card reveals, and floating pop-ups timed to each spoken concept!
  - Draw **custom inline SVG illustrations & rich interactive UI mockups** matching EACH exact spoken sentence (e.g., if the sentence talks about missed leads & forgotten follow-ups, animate red alert cards piling up with a crisp glowing red "LOST" status badge; if it talks about Smart CRM / Sales Pipeline / WhatsApp Auto-Followup / Call Reminders / Team Tasks, actually draw an animated Sales Pipeline board, live WhatsApp chat bubbles popping in, ringing Call Reminder popups, and Team checkboxes ticking live!).
  - Give **EVERY scene (1 to 6) a DIFFERENT layout structure AND a DIFFERENT kinetic transition** (color-wipe flash, slide-wipe, zoom-punch, 3D tilt-in, card-fan) so there is NEVER a repetitive pattern!
  - **COMPLETE VIRAL MOTION-GRAPHICS TOOLKIT (NEVER DROP THESE DETAILS!):**
    - Render the scene's `matched_brand_icons` (real multi-color SVGs provided in each scene JSON) as floating glossy icon pills synced to the spoken words!
    - Mix our signature viral animations across scenes based on what fits the script: (a) **Snappy 6-frame Color-Wipe Transitions** between scenes, (b) **Clean Glowing Callout Badges & Smooth Vector Flow Connectors** (STRICTLY NO hand-drawn red circles or scribbles!), (c) **Tilted Red Stamp Slam** (`LEAKAGE!` / `NOT FOUND!` / `SAVED!`) on pain/cost scenes, (d) **Live Interactive Mockups** (sliding CRM Kanban cards, live typing WhatsApp chat with `⚡ 2s AI Reply`, ringing Call Reminder cards, live Google Search bar), (e) **Animated Laser Growth Scanner + Dancing Audio Waveform** on results scenes, and (f) **Animated Mouse Cursor Clicking Comment `Post` + Confetti Burst** on engagement scenes!

### MANDATORY FRESH VISUAL SEED FOR THIS REEL (DO NOT REUSE PREVIOUS REEL LOOKS): {fresh_mood}
### VISUAL DIRECTION SEED (Feel free to elevate even further to fit the script)
{json.dumps(plan["visual_direction"], ensure_ascii=False, indent=2)}

### TOPIC & CONVERSION GOALS
- Topic: {plan["topic"]} ({plan["service_category"]})
- Comment Engagement Keyword: "{plan["cta_keyword"]}"
- Direct Sales CTA: "{brand_name}" + "{brand_phone}" (Call & WhatsApp)

### EXACT VOICEOVER-SYNCED SCENES & TIMESTAMPS (total duration: {timing["duration_s"]:.2f}s)
Study EVERY `exact_spoken_voiceover` line below and choreograph custom visuals & step-by-step popups that visually explain THAT EXACT SENTENCE:
{json.dumps(scenes_spec, ensure_ascii=False, indent=2)}

### MANDATORY TECHNICAL & LAYOUT RULES (STRICTLY ENFORCED BY VERIFIER):
1. **EXACT CANVAS & ZERO EXTERNAL RESOURCES:**
   - `html, body {{ width: 1080px; height: 1920px; margin: 0; padding: 0; overflow: hidden; }}`
   - No Google Fonts, CDNs, or external URLs (only `__FOUNDER_AVATAR__`).
   - Use `font-family: 'Noto Sans', 'Noto Sans Devanagari', 'DejaVu Sans', system-ui, sans-serif;`
2. **FOUNDER AVATAR & LIVE RINGING CALL HUD (ALWAYS VISIBLE, ZERO SCENE NUMBERS):**
   - Top-left (`top: 78px; left: 44px`): Sleek pill with `<img src="__FOUNDER_AVATAR__" style="width:54px;height:54px;border-radius:50%;object-fit:cover;">` + `{brand_name}` + `{brand_handle}`.
   - Top-right (`top: 78px; right: 44px`): Vibrant green pill (`#16a34a`) with an animated ringing phone SVG icon (`rotate(${{Math.sin(t*22)*14}}deg)` + pulsing ring driven by `t`) and **`{brand_phone}`**.
   - NEVER display `01 // HOOK`, `02 // PROBLEM`, or `1/6` tags anywhere.
   - Final scene (Scene 6): Large `145px` circular `<img src="__FOUNDER_AVATAR__">` + bold `{brand_name}` + huge `{brand_phone}` + animated `WhatsApp Now` & `Call Now` buttons!
3. **ZERO EMPTY SPACE — MANDATORY FULL-HEIGHT 3-ZONE VERTICAL STACK (`top: 185px` to `bottom: 295px`, height `1440px`, width `980px`):**
   - NEVER put a single small card at the top leaving 50% blank space below!
   - Every scene container MUST use `position:absolute; top:185px; bottom:295px; left:50px; right:50px; display:flex; flex-direction:column; justify-content:space-between; gap:24px;` and ALWAYS fill ALL 3 vertical zones from top to bottom:
     - **ZONE A — TOP HEADER (~220px):** Bold `62-70px` high-contrast headline + floating glossy `matched_brand_icons` pills + animated status tag.
     - **ZONE B — CENTER HERO UI (~720px, `flex: 1`):** Oversized, richly animated primary visual (full-height Excel/CRM Kanban/WhatsApp iPhone/Growth Chart/Comment Box/Founder Contact Card) with crisp glowing highlight pills, smooth animated flow connectors (no hand-drawn red circles), sliding cards, live counters, and red stamp slams.
     - **ZONE C — BOTTOM LIVE ACTION DECK (~340px):** A second rich animated card/strip directly beneath Zone B (e.g., 3 giant animated KPI metric boxes, live WhatsApp/CRM notification toast stack, animated 3-step `Step 1 → Step 2 → Step 3` flow bar, or Before-vs-After impact pills) so the entire screen from `y=185px` down to `y=1625px` is 100% lush, filled, and alive on EVERY frame!
4. **100% DETERMINISTIC `window.renderFrame(t)`:**
   - Do NOT rely on CSS `@keyframes` for timing. Compute ALL positions, scales, opacities, smooth vector connectors, typing text, counters, and scene switches purely from `t` inside `window.renderFrame(t)`.
   - Show ONLY the active scene (`display: flex`, others `display: none`) where `t >= start_s && t < end_s` (and last scene for `t >= last.start_s`).
   - Include a snappy 6-frame transition effect between scenes (color wipe, slide-in, zoom-punch, 3D flip) AND break every scene into **2–3 progressive visual beats (every 2.5–3.5 seconds)** where new cards, counters, charts, or notifications pop in synced to `t` so NO two consecutive seconds ever look static!
5. **KINETIC OUTLINED SUBTITLES (`id="subtitle"`, at `bottom: 130px`, max-width `960px`):**
   - Render the active `subtitle_chunks` item for current `t` in bold `52px` white text with crisp black outline (`-webkit-text-stroke: 3px #000; paint-order: stroke fill; text-shadow: 0 6px 0 #000;`), turning `*highlighted*` words into a vibrant accent pill with pop-in scale!
6. Output **ONLY** the complete, bug-free `<!DOCTYPE html>...</html>` file."""

    raw = _call_gemini_text(prompt, temperature=0.85)
    html = _extract_html(raw)
    if avatar_uri:
        html = html.replace("__FOUNDER_AVATAR__", avatar_uri)
    return html


def repair_html_reel(broken_html: str, error_msg: str, avatar_uri: str = "") -> str:
    safe_html = broken_html.replace(avatar_uri, "__FOUNDER_AVATAR__") if avatar_uri else broken_html
    prompt = f"""Fix this 1080x1920 bespoke animated HTML Reel so `window.renderFrame(t)` has ZERO JS errors, switches all 6 scenes cleanly with rich motion graphics & pen-draw SVG animations, keeps `__FOUNDER_AVATAR__`, has NO `01 // HOOK` tags, and displays `#subtitle` clearly.

ERROR DETECTED:
{error_msg}

BROKEN HTML:
{safe_html[:32000]}

Return ONLY the fixed complete `<!DOCTYPE html>...</html>` file."""
    raw = _call_gemini_text(prompt, temperature=0.25)
    html = _extract_html(raw)
    if avatar_uri:
        html = html.replace("__FOUNDER_AVATAR__", avatar_uri)
    return html
