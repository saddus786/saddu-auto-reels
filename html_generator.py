"""AI Motion-Graphics Coder v3.5 (High-Engagement Full-Animation Engine):
Forces non-stop kinetic 30fps animations on every frame (3D float, animated SVG cursors,
live typing, drawing charts, red stamp slams, confetti bursts & kinetic Devanagari subtitles)."""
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


def _call_gemini_text(prompt: str, temperature: float = 0.72) -> str:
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


def generate_html_reel(plan: dict, timing: dict, brand_name: str, brand_phone: str, brand_handle: str) -> str:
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

    prompt = f"""You are a world-class Viral Instagram Reels Motion-Graphics Director (After Effects / Remotion level in pure HTML/CSS/SVG + JS).
Write a SINGLE self-contained HTML file (`<!DOCTYPE html>...</html>`) for an ultra-engaging, HIGH-SALES **1080x1920 vertical Instagram Reel** for **{brand_name}** (Phone/WhatsApp: **{brand_phone}**, Handle: **{brand_handle}**).

### VISUAL DIRECTION (UNIQUE THEME FOR THIS REEL)
{json.dumps(plan["visual_direction"], ensure_ascii=False, indent=2)}

### TOPIC & CONVERSION GOALS
- Topic: {plan["topic"]} ({plan["service_category"]})
- Comment Engagement Keyword: "{plan["cta_keyword"]}"
- Direct Sales CTA: "{brand_name}" + "{brand_phone}" (Call & WhatsApp)

### EXACT VOICEOVER-SYNCED SCENES & TIMESTAMPS (total duration: {timing["duration_s"]:.2f}s)
{json.dumps(scenes_spec, ensure_ascii=False, indent=2)}

### MANDATORY FULL-ANIMATION & HIGH-ENGAGEMENT RULES (NEVER STATIC!):
1. **ZERO EXTERNAL RESOURCES**: No Google Fonts, CDNs, or external images. Use:
   `font-family: 'Noto Sans Devanagari', 'DejaVu Sans', system-ui, sans-serif;`
   Draw all icons, mouse cursors, WhatsApp/Google/Instagram badges, checkmarks, charts & confetti in crisp **inline SVG**.
2. **EXACT CANVAS**: `html, body {{ width: 1080px; height: 1920px; margin: 0; padding: 0; overflow: hidden; }}`
3. **100% DETERMINISTIC `window.renderFrame(t)` — NO CSS `@keyframes` FOR TIMING**:
   - Compute ALL animations from exact `t` inside `window.renderFrame(t)` using `clamp`, `easeOutCubic`, `easeOutBack` (overshoot spring!), and `Math.sin(t * ...)`.
   - Show ONLY the 1 active scene (`display: flex`, others `display: none`) where `t >= start_s && t < end_s` (last scene for `t >= last.start_s`).
4. **NON-STOP KINETIC MOTION ON EVERY SINGLE FRAME (ZERO FROZEN SCREENS!)**:
   - **Top Progress Bar (`height: 8px`)** at `top: 0` smoothly filling `0% -> 100%` across `{timing["duration_s"]:.2f}s`.
   - **Top HUD (`top: 96px`)**: Left pill = `{brand_name} • 📞 {brand_phone}` with pulsing green live dot; Right pill = active scene tag.
   - **Animated Background**: Floating blurred color orbs + slowly drifting subtle dot/blueprint grid reacting to `t`.
   - **Continuous 3D Float**: Apply subtle `perspective(1200px) rotateY(${{Math.sin(t*1.8)*3.5}}deg) translateY(${{Math.sin(t*2.4)*9}}px)` to the main UI card so it feels alive every frame!
   - **Rich Per-Scene Choreographed Animations** (filling `top: 215px` to `1470px`, width `950px`, NO big empty gaps!):
     * **Scene 1 (HOOK)**: Big kinetic headline popping in word-by-word + main interactive UI (e.g. live typing search/notification OR fast counting number `0 -> 300%`) + dramatic **Red Stamp Slam** (`scale(2.4 -> 1.0) rotate(-10deg)` with 0.15s micro-shake!).
     * **Scene 2 (PROBLEM)**: Animated **SVG Line/Bar Chart** drawing itself via `stroke-dashoffset` / bar height growth + animated leaking-leads counter + pulsing red `CRITICAL LOSS` alert pill.
     * **Scene 3 (SOLUTION)**: Multi-node **Animated Flowchart / Live WhatsApp Chat** with flowing dashed SVG connector (`stroke-dashoffset` animated by `t*60`), typing dots `...` transforming into instant reply, and sequential `easeOutBack` green checkmarks.
     * **Scene 4 (RESULTS)**: Large upward **SVG Growth Curve** with glowing moving dot along path + 3 staggered KPI cards popping in + animated fill bars (`0% -> 95%`).
     * **Scene 5 (ENGAGE / COMMENT CTA)**: Live typing Instagram comment box (`"{plan['cta_keyword']}"` letter by letter) + **animated SVG mouse cursor** gliding onto the `Post` button, clicking it with expanding ripple circle, revealing **"✓ Instant DM Sent!"** card + **18 animated SVG confetti particles** bursting outward!
     * **Scene 6 (CONTACT / SALES OUTRO)**: Bold **{brand_name}** monogram + huge **`{brand_phone}`** (`88px` bold) + pulsing **WhatsApp Now** & **Call Now** buttons with animated SVG cursor clicking Call/WhatsApp + services strip (`Websites • WhatsApp Auto • CRM • SEO`).
5. **KINETIC SUBTITLE BAR (`id="subtitle"`, at `bottom: 150px`, centered, max-width `960px`)**:
   - Find active chunk where `t >= chunk.start_s && t <= chunk.end_s + 0.08`.
   - Animate a snappy pop-in bounce (`scale(0.88 -> 1.0)`) in the first `0.15s` of each chunk!
   - Font size `52px`, weight `900`, crisp high-contrast pill, rendering `*keyword*` in a bright accent pill (`background: accent_primary; color: #fff; padding: 2px 16px; border-radius: 14px`).
6. Output **ONLY** the complete `<!DOCTYPE html>...</html>` code."""

    raw = _call_gemini_text(prompt, temperature=0.72)
    return _extract_html(raw)


def repair_html_reel(broken_html: str, error_msg: str) -> str:
    prompt = f"""Fix this 1080x1920 animated HTML Reel so `window.renderFrame(t)` has ZERO JS errors, switches all 6 scenes cleanly with rich motion, and renders `#subtitle` clearly.

ERROR DETECTED:
{error_msg}

BROKEN HTML:
{broken_html[:28000]}

Return ONLY the fixed complete `<!DOCTYPE html>...</html>` file."""
    raw = _call_gemini_text(prompt, temperature=0.2)
    return _extract_html(raw)
