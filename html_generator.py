"""AI Motion-Graphics Coder: Prompts Gemini to write a 100% custom, zero-template
HTML/CSS/SVG animated 1080x1920 Instagram Reel tailored specifically to each script,
with deterministic window.renderFrame(t) timing synced to the exact voiceover."""
import os
import re
import json
import requests


def _extract_html(raw: str) -> str:
    text = raw.strip()
    m = re.search(r"```(?:html)?\s*(<!DOCTYPE html[\s\S]*?</html>)\s*```", text, re.IGNORECASE)
    if m:
        return m.group(1).strip()
    m2 = re.search(r"(<!DOCTYPE html[\s\S]*?</html>)", text, re.IGNORECASE)
    if m2:
        return m2.group(1).strip()
    return text


def _call_gemini_text(prompt: str, temperature: float = 0.75) -> str:
    api_key = os.environ["GEMINI_API_KEY"]
    models = [
        os.environ.get("GEMINI_CODE_MODEL", "gemini-3.5-flash-lite"),
        "gemini-3.6-flash",
    ]
    last_err = None
    for model in models:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
            resp = requests.post(
                url,
                json={
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"temperature": temperature, "maxOutputTokens": 16384},
                },
                timeout=150,
            )
            if resp.status_code != 200:
                last_err = f"{model} HTTP {resp.status_code}: {resp.text[:200]}"
                continue
            return resp.json()["candidates"][0]["content"]["parts"][0]["text"]
        except Exception as e:
            last_err = f"{model} error: {e}"
    raise RuntimeError(f"Gemini HTML generation failed: {last_err}")


def generate_html_reel(plan: dict, timing: dict, brand_name: str, brand_phone: str, brand_handle: str) -> str:
    """Asks Gemini to design & code a completely custom 1080x1920 animated HTML/CSS/SVG Reel."""
    scenes_spec = []
    for idx, sc in enumerate(plan["scenes"]):
        st = timing["scenes"][idx]
        scenes_spec.append({
            "index": idx,
            "tag": sc.get("tag", f"0{idx+1} // SCENE"),
            "start_s": round(st["start_s"], 3),
            "end_s": round(st["end_s"], 3),
            "headline": sc.get("headline", ""),
            "ui_concept": sc.get("ui_concept", ""),
            "ui_items": sc.get("ui_items", []),
            "subtitle_chunks": st["chunks"],
        })

    prompt = f"""You are an elite Motion Graphics Designer and Frontend UI Engineer (like Remotion / After Effects in HTML/CSS/SVG).
Write a SINGLE self-contained HTML file (`<!DOCTYPE html>...</html>`) that renders a viral, studio-grade **1080x1920 vertical Instagram Reel** for **{brand_name}** (Phone: **{brand_phone}**, Handle: **{brand_handle}**).

### VISUAL DIRECTION (INVENT THIS EXACT LOOK — DO NOT USE A GENERIC TEMPLATE)
{json.dumps(plan["visual_direction"], ensure_ascii=False, indent=2)}

### TOPIC & CTA
- Topic: {plan["topic"]}
- Service: {plan["service_category"]}
- Comment Keyword CTA: "{plan["cta_keyword"]}"
- Brand Closing CTA: "{brand_name}" + "{brand_phone}" (WhatsApp & Call Now buttons)

### EXACT VOICEOVER-SYNCED SCENES & TIMESTAMPS (total duration: {timing["duration_s"]:.2f}s)
{json.dumps(scenes_spec, ensure_ascii=False, indent=2)}

### STRICT TECHNICAL & DESIGN RULES (MUST FOLLOW 100%):
1. **ZERO EXTERNAL RESOURCES**: Do NOT load Google Fonts, CDN scripts, or external images. Use local fonts:
   `font-family: 'Noto Sans Devanagari', 'DejaVu Sans', system-ui, sans-serif;`
   Draw all icons, logos, checkmarks, cursors, charts, WhatsApp/Google/Instagram badges using crisp **inline SVG**.
2. **EXACT CANVAS**: `html, body {{ width: 1080px; height: 1920px; margin: 0; padding: 0; overflow: hidden; }}`
3. **DETERMINISTIC FRAME ENGINE (`window.renderFrame(t)`)**:
   - Do NOT rely on CSS `@keyframes`, `setInterval`, or `requestAnimationFrame` for timing!
   - Implement `window.renderFrame = function(t) {{ ... }}` where `t` is the exact time in seconds (`0` to `{timing["duration_s"]:.2f}`).
   - Inside `window.renderFrame(t)`:
     a) Activate the exact scene where `t >= start_s && t < end_s` (show last scene when `t >= last.start_s`), with crisp opacity/scale transition in the first 0.28s and last 0.22s of each scene.
     b) Drive **REAL, RICH, CUSTOM UI ANIMATIONS** using `p = clamp((t - start_s) / (end_s - start_s), 0, 1)` and easing functions (`easeOutCubic`, `easeOutBack`):
        - Typing animations (e.g. search bar / comment box / terminal slicing text by `p`)
        - Pop-in cards, sequential checklist ticks, WhatsApp chat bubbles appearing one-by-one with typing dots
        - Animated SVG line charts (`stroke-dashoffset`), progress bars, animated number counters (`0 -> 300%`), or dramatic red stamp slams (`NOT FOUND` / `BAND` / `100% AUTO`)
        - Animated cursor moving & clicking buttons (Follow / Comment / Send / Call)
     c) Render the **BOTTOM SUBTITLE BAR** (at `bottom: 170px`, centered, max-width `940px`) in bold **Devanagari Hindi + English mix** (`font-size: 52px; font-weight: 800; line-height: 1.35`):
        - Find the active chunk from `subtitle_chunks` where `t >= chunk.start_s && t <= chunk.end_s`.
        - Render `*highlighted*` words inside a vibrant rounded accent pill (`background: accent_primary; color: #fff; padding: 4px 16px; border-radius: 14px`)!
4. **SAFE ZONES FOR INSTAGRAM REELS**:
   - Top HUD bar (brand pill on left, scene tag pill like `01 // HOOK` on right) at `top: 120px` (leaving top 110px clear).
   - Main UI stage centered nicely between `y = 260px` and `y = 1420px` (never overlapping the bottom subtitle bar!).
   - Bottom subtitle bar at `bottom: 165px` (leaving bottom 140px clear for Instagram caption UI).
5. **DUAL HIGH-CONVERTING ENDING**:
   - Second-to-last scene: Interactive Instagram **Comment Box** typing `"{plan['cta_keyword']}"` + clicking Post + instant DM notification (`"Link sent to your DM!"`).
   - Final scene: Bold, ultra-clean **{brand_name}** brand card with monogram logo, **`{brand_phone}`** in huge crisp digits, **WhatsApp** & **Call Now** pill buttons, and services strip (`Websites • WhatsApp Auto • CRM • SEO`).
6. **VISUAL POLISH**:
   - Crisp soft shadows, subtle animated background mesh/grid/glow orbs reacting to `t`, high text contrast (never dark text on dark bg or light text on light bg!), clean typography, zero overflow or text clipping.
7. Output **ONLY** the complete `<!DOCTYPE html>...</html>` code. No explanations."""

    raw = _call_gemini_text(prompt, temperature=0.72)
    return _extract_html(raw)


def repair_html_reel(broken_html: str, error_msg: str) -> str:
    """Asks Gemini to fix a broken reel.html when Playwright smoke-test catches an error."""
    prompt = f"""Fix the following 1080x1920 HTML Reel so that `window.renderFrame(t)` runs with ZERO JavaScript errors and renders bright, visible UI elements on screen.

ERROR DETECTED:
{error_msg}

BROKEN HTML:
{broken_html[:28000]}

Return ONLY the fixed complete `<!DOCTYPE html>...</html>` file with zero markdown commentary."""
    raw = _call_gemini_text(prompt, temperature=0.25)
    return _extract_html(raw)
