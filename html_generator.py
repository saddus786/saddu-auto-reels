"""AI Motion-Graphics Coder v5 (Final Dynamic Full-Animation Engine):
- Injects real Founder Avatar photo cleanly (via __FOUNDER_AVATAR__ placeholder -> inline data URI)
- Zero '01 // HOOK' / '02 // PROBLEM' tags -> replaced with live animated ringing call pill (9953646502)
- 100% dynamic color palettes, layouts & kinetic 30fps animations tailored to each script"""
import os
import re
import json
import time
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
        "gemini-3.5-flash",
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
                        "generationConfig": {"temperature": temperature, "maxOutputTokens": 16384},
                    },
                    timeout=150,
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
        scenes_spec.append({
            "index": idx,
            "start_s": round(st["start_s"], 3),
            "end_s": round(st["end_s"], 3),
            "headline": sc.get("headline", ""),
            "ui_concept": sc.get("ui_concept", ""),
            "ui_items": sc.get("ui_items", []),
            "subtitle_chunks": st["chunks"],
        })

    prompt = f"""You are a world-class Viral Instagram Reels Motion-Graphics Director (After Effects / Remotion quality in pure HTML/CSS/SVG + JS).
Write a SINGLE self-contained HTML file (`<!DOCTYPE html>...</html>`) for an ultra-engaging, HIGH-SALES **1080x1920 vertical Instagram Reel** for **{brand_name}** (Phone/WhatsApp: **{brand_phone}**, Handle: **{brand_handle}**).

### UNIQUE VISUAL DIRECTION (INVENT THIS EXACT LOOK — NEVER REPEAT GENERIC TEMPLATES)
{json.dumps(plan["visual_direction"], ensure_ascii=False, indent=2)}

### TOPIC & CONVERSION GOALS
- Topic: {plan["topic"]} ({plan["service_category"]})
- Comment Engagement Keyword: "{plan["cta_keyword"]}"
- Direct Sales CTA: "{brand_name}" + "{brand_phone}" (Call & WhatsApp)

### EXACT VOICEOVER-SYNCED SCENES & TIMESTAMPS (total duration: {timing["duration_s"]:.2f}s)
{json.dumps(scenes_spec, ensure_ascii=False, indent=2)}

### MANDATORY BRANDING, HUD & FULL-ANIMATION RULES:
1. **FOUNDER PROFILE PHOTO**: Use `<img src="__FOUNDER_AVATAR__" style="width:52px;height:52px;border-radius:50%;object-fit:cover;">` in the top-left HUD pill beside `{brand_name}`, in the Comment/DM scene, and as a large `140px` circular portrait with glowing ring on the final `{brand_name}` Contact Card!
2. **NO NUMBERED SCENE TAGS!**: NEVER show `01 // HOOK`, `02 // PROBLEM`, `03 // SOLUTION`, or any `1/2/3` step counter badge in the top-right corner!
3. **LIVE ANIMATED RINGING CALL PILL (TOP-RIGHT HUD)**:
   - Place a sleek pill at top-right (`top: 96px; right: 48px`) showing a **vibrant green animated ringing phone icon** (SVG handset wobbling `rotate(${{Math.sin(t*22)*14}}deg)` + pulsing concentric green ring waves driven by `t`!) next to **`{brand_phone}`** in crisp bold digits! Keep it visible and ringing smoothly throughout the entire Reel.
4. **ZERO EXTERNAL RESOURCES**: No Google Fonts, CDNs, or external URLs (only `__FOUNDER_AVATAR__`). Use:
   `font-family: 'Noto Sans Devanagari', 'DejaVu Sans', system-ui, sans-serif;`
5. **EXACT CANVAS**: `html, body {{ width: 1080px; height: 1920px; margin: 0; padding: 0; overflow: hidden; }}`
6. **100% DETERMINISTIC `window.renderFrame(t)` — NO CSS `@keyframes` FOR TIMING**:
   - Compute ALL animations from exact `t` inside `window.renderFrame(t)` (`clamp`, `easeOutCubic`, `easeOutBack`, `Math.sin`).
   - Show ONLY the 1 active scene (`display: flex`, others `display: none`) where `t >= start_s && t < end_s` (last scene for `t >= last.start_s`).
7. **NON-STOP KINETIC MOTION ON EVERY FRAME (FILL THE CANVAS BOLDLY)**:
   - Top progress bar (`height: 8px`) filling `0% -> 100%`.
   - Floating blurred orbs / subtle moving dot-grid reacting to `t` + gentle 3D perspective float on hero cards.
   - Main UI stage fills `top: 215px` to `1470px` (width `950px`) with rich, script-specific UIs: live typing Google Search / WhatsApp Chat / CRM Workflow / animated SVG line & bar graphs drawing live / red stamp slams (`NOT FOUND` / `BAND`) / animated SVG mouse cursor clicking `Post` + confetti burst on Scene 5 / Founder Photo + giant `{brand_phone}` + pulsing `WhatsApp Now` & `Call Now` buttons on Scene 6!
8. **KINETIC OUTLINED SUBTITLES (`id="subtitle"`, at `bottom: 155px`, max-width `950px`)**:
   - Bold `54px` Devanagari+English text with crisp outline/high-contrast backing, snapping in with `scale(0.88 -> 1.0)` on each chunk, rendering `*keyword*` in a bright accent pill!
9. Output **ONLY** the complete `<!DOCTYPE html>...</html>` code."""

    raw = _call_gemini_text(prompt, temperature=0.75)
    html = _extract_html(raw)
    if avatar_uri:
        html = html.replace("__FOUNDER_AVATAR__", avatar_uri)
    return html


def repair_html_reel(broken_html: str, error_msg: str, avatar_uri: str = "") -> str:
    safe_html = broken_html.replace(avatar_uri, "__FOUNDER_AVATAR__") if avatar_uri else broken_html
    prompt = f"""Fix this 1080x1920 animated HTML Reel so `window.renderFrame(t)` has ZERO JS errors, switches all 6 scenes cleanly, keeps `__FOUNDER_AVATAR__`, has NO `01 // HOOK` tags, and displays `#subtitle` clearly.

ERROR DETECTED:
{error_msg}

BROKEN HTML:
{safe_html[:28000]}

Return ONLY the fixed complete `<!DOCTYPE html>...</html>` file."""
    raw = _call_gemini_text(prompt, temperature=0.2)
    html = _extract_html(raw)
    if avatar_uri:
        html = html.replace("__FOUNDER_AVATAR__", avatar_uri)
    return html
