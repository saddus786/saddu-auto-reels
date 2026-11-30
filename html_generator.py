"""AI Motion-Graphics Coder v3: Prompts Gemini to write a bold, zero-template,
high-converting 1080x1920 HTML/CSS/SVG Reel with full-canvas UI, persistent phone trust bar,
deterministic window.renderFrame(t) scene switching, and Devanagari+English subtitles."""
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


def _call_gemini_text(prompt: str, temperature: float = 0.72) -> str:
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

    prompt = f"""You are an elite Viral Motion-Graphics Director & Frontend Engineer (Remotion / After Effects quality in pure HTML/CSS/SVG).
Write a SINGLE self-contained HTML file (`<!DOCTYPE html>...</html>`) for a high-sales **1080x1920 vertical Instagram Reel** for **{brand_name}** (Phone/WhatsApp: **{brand_phone}**, Handle: **{brand_handle}**).

### VISUAL DIRECTION (USE THIS EXACT UNIQUE THEME)
{json.dumps(plan["visual_direction"], ensure_ascii=False, indent=2)}

### TOPIC & CONVERSION GOALS
- Topic: {plan["topic"]} ({plan["service_category"]})
- Comment Engagement Keyword: "{plan["cta_keyword"]}"
- Direct Sales CTA: "{brand_name}" + "{brand_phone}" (Call & WhatsApp)

### EXACT VOICEOVER-SYNCED SCENES & TIMESTAMPS (total duration: {timing["duration_s"]:.2f}s)
{json.dumps(scenes_spec, ensure_ascii=False, indent=2)}

### CRITICAL ENGINEERING & VISUAL RULES (DO NOT VIOLATE):
1. **ZERO EXTERNAL LINKS/FONTS**: No Google Fonts, no CDNs, no external images. Use:
   `font-family: 'Noto Sans Devanagari', 'DejaVu Sans', system-ui, sans-serif;`
   Draw crisp inline SVG icons, checkmarks, cursors, charts, WhatsApp/Google/CRM badges.
2. **EXACT CANVAS**: `html, body {{ width: 1080px; height: 1920px; margin: 0; padding: 0; overflow: hidden; }}`
3. **100% DETERMINISTIC `window.renderFrame(t)` — NO CSS `@keyframes` FOR SCENE SWITCHING**:
   - NEVER use CSS `animation:` loops to fake motion — every single scene switch, pop-in, typing effect, counter, chart fill, and subtitle MUST be computed strictly inside `window.renderFrame(t)` using exact time `t`!
   - Show ONLY the 1 active scene (`display: flex` for active scene, `display: none` for all other 5 scenes) where `t >= start_s && t < end_s` (and last scene for `t >= last.start_s`).
   - That guarantees all 6 scenes are visually distinct and NEVER stuck looping Scene 1!
4. **FILL THE CANVAS BOLDLY (NO HUGE EMPTY GAPS!)**:
   - **Top HUD (`top: 105px`)**: Left pill = `{brand_name} • 📞 {brand_phone}` (keeps phone number visible the whole Reel for direct calls!), Right pill = active scene tag (`01 // HOOK`).
   - **Main UI Stage (`top: 230px` to `1460px`, height `1230px`, width `960px` centered)**:
     - Make headlines BIG (`66-76px`, bold) and cards LARGE (`width: 940px`, rich layered UI, big numbers, KPI chips below the main card, live typing search/chat bars, red alert stamps, animated SVG charts, floating cursor clicks). Never leave giant blank space between the card and subtitles!
   - **Bottom Subtitle Bar (`id="subtitle"`, at `bottom: 155px`, centered, max-width `950px`)**:
     - MUST be visible on every frame where a chunk is active (`t >= chunk.start_s && t <= chunk.end_s + 0.08`).
     - Font size `52px`, font-weight `900`, crisp high-contrast pill background, rendering `*keyword*` inside a vibrant accent badge (`background: accent_primary; color: #fff; padding: 2px 16px; border-radius: 14px`).
5. **HIGH-CONVERSION ENDING**:
   - Scene 5 (`05 // ENGAGE`): Interactive Instagram Comment box typing `"{plan['cta_keyword']}"` + Post click + Instant DM Sent preview card!
   - Scene 6 (`06 // CONTACT`): Giant, impossible-to-miss **{brand_name}** sales card with huge **`{brand_phone}`** digits (`88px`), pulsing **WhatsApp Now** & **Call Now** buttons, and service strip (`Websites • WhatsApp Auto • CRM • SEO`).
6. Output **ONLY** the complete `<!DOCTYPE html>...</html>` code."""

    raw = _call_gemini_text(prompt, temperature=0.7)
    return _extract_html(raw)


def repair_html_reel(broken_html: str, error_msg: str) -> str:
    prompt = f"""Fix this 1080x1920 HTML Reel so `window.renderFrame(t)` has ZERO JS errors, switches all 6 scenes cleanly based on `t`, and displays `#subtitle` clearly.

ERROR DETECTED:
{error_msg}

BROKEN HTML:
{broken_html[:28000]}

Return ONLY the fixed complete `<!DOCTYPE html>...</html>` file."""
    raw = _call_gemini_text(prompt, temperature=0.2)
    return _extract_html(raw)
