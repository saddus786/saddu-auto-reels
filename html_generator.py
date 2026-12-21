"""AI Motion-Graphics Director v16 (100% Zero-Template From-Scratch Bespoke Visual Engine):
- Integrates the bundled tech-sakha-video-studio SKILL style-guide rules automatically!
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
from pathlib import Path
import requests
from icon_library import detect_scene_icons

_SKILL_GUIDE_PATH = Path(__file__).resolve().parent / "tech-sakha-video-studio" / "references" / "style-guide.md"


def _load_skill_style_excerpt(max_chars: int = 1800) -> str:
    """Loads design & retention guidelines from the bundled tech-sakha-video-studio skill."""
    try:
        if _SKILL_GUIDE_PATH.exists():
            return _SKILL_GUIDE_PATH.read_text(encoding="utf-8")[:max_chars]
    except Exception:
        pass
    return ""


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
    models = list(dict.fromkeys([
        os.environ.get("GEMINI_CODE_MODEL", "gemini-3.5-flash-lite"),
        "gemini-3.5-flash-lite",
        "gemini-3.5-flash",
        "gemini-3.6-flash",
    ]))
    last_err = None
    for model in models:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
            resp = requests.post(
                url,
                json={
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"temperature": temperature, "maxOutputTokens": 24576},
                },
                timeout=120,
            )
            if resp.status_code in (429, 500, 503):
                last_err = f"{model} HTTP {resp.status_code}"
                time.sleep(2)
                continue
            if resp.status_code != 200:
                last_err = f"{model} HTTP {resp.status_code}: {resp.text[:180]}"
                continue
            return resp.json()["candidates"][0]["content"]["parts"][0]["text"]
        except Exception as e:
            last_err = f"{model} error: {e}"
            time.sleep(2)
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
    skill_excerpt = _load_skill_style_excerpt()
    skill_section = (
        f"\n### BUNDLED TECH-SAKHA VIDEO STUDIO SKILL GUIDELINES (MANDATORY)\n{skill_excerpt}\n"
        if skill_excerpt else ""
    )
    prompt = f"""You are a world-class Creative Director & Motion-Graphics Coder building a **100% ORIGINAL, ZERO-TEMPLATE 1080x1920 vertical Instagram Reel** in a single self-contained HTML file (`<!DOCTYPE html>...</html>`) for **{brand_name}** (Phone/WhatsApp: **{brand_phone}**, Handle: **{brand_handle}**).
{skill_section}
### CRITICAL CREATIVE MANDATE — BUILD EVERYTHING FROM ZERO FOR THIS EXACT SCRIPT!
- **ZERO REUSED TEMPLATES:** Do NOT use any generic dark-red dashboard or fixed 9-tile grid! Invent a **completely fresh visual identity, color palette, background texture, layout composition, custom SVG icons, and animation choreography** crafted specifically for this script's story!
- **MANDATORY BRIGHT LUXURY LIGHT THEME (DARK/BLACK BACKGROUNDS STRICTLY BANNED!):**
  - `body` background MUST be a vibrant, luminous **LIGHT** gradient/mesh (`#ffffff`, `#f8fafc`, `#eef4ff`, `#ecfdf5`, `#fff7ed`, `#f5f3ff`, `#f0f9ff`) with soft pastel glowing orbs + subtle architectural dot grid (`rgba(15,23,42,0.07)`).
  - NEVER use black, charcoal, or dark navy backgrounds. Use pure-white floating cards (`#ffffff`), soft luxury shadows, vibrant accent pills, and crisp `#0f172a` slate text!
- Render each scene's `matched_brand_icons` as floating glossy icon pills synced to the spoken words, mix snappy 6-frame color-wipe transitions, glowing callout badges, smooth vector connectors, live interactive mockups (CRM Kanban, WhatsApp chat, Call Reminders, Google Search bar, Comment Post click + confetti), and laser growth scanner!

### MANDATORY FRESH VISUAL SEED: {fresh_mood}
### VISUAL DIRECTION SEED
{json.dumps(plan["visual_direction"], ensure_ascii=False, indent=2)}

### TOPIC & CONVERSION GOALS
- Topic: {plan["topic"]} ({plan["service_category"]})
- Comment Engagement Keyword: "{plan["cta_keyword"]}"
- Direct Sales CTA: "{brand_name}" + "{brand_phone}" (Call & WhatsApp)

### EXACT VOICEOVER-SYNCED SCENES & TIMESTAMPS (total duration: {timing["duration_s"]:.2f}s)
{json.dumps(scenes_spec, ensure_ascii=False, indent=2)}

### MANDATORY TECHNICAL & LAYOUT RULES:
1. `html, body {{ width: 1080px; height: 1920px; margin: 0; padding: 0; overflow: hidden; }}` (No external CDNs; only `__FOUNDER_AVATAR__`.)
2. Use `font-family: 'Noto Sans', 'Noto Sans Devanagari', 'DejaVu Sans', system-ui, sans-serif;`
3. Top-left pill (`top: 78px; left: 44px`): `<img src="__FOUNDER_AVATAR__" style="width:54px;height:54px;border-radius:50%;object-fit:cover;">` + `{brand_name}` + `{brand_handle}`.
4. Top-right green pill (`top: 78px; right: 44px`): animated ringing phone SVG + `{brand_phone}`. NEVER display `01 // HOOK` or `1/6` tags.
5. Full-height 3-zone vertical stack (`top: 185px; bottom: 295px; left: 50px; right: 50px;`) with ZERO empty space: Zone A header, Zone B hero UI, Zone C live action deck.
6. Final scene: `145px` circular `<img src="__FOUNDER_AVATAR__">` + bold `{brand_name}` + huge `{brand_phone}` + animated `WhatsApp Now` & `Call Now` buttons.
7. 100% deterministic `window.renderFrame(t)` (no CSS `@keyframes` for timing); show ONLY active scene where `t >= start_s && t < end_s`; visual change every 2–4 seconds.
8. Outlined kinetic subtitles (`id="subtitle"`, `bottom: 130px`, max-width `960px`) rendering `*highlighted*` words as vibrant accent pills.
9. Output **ONLY** the complete `<!DOCTYPE html>...</html>` file."""

    raw = _call_gemini_text(prompt, temperature=0.85)
    html = _extract_html(raw)
    if avatar_uri:
        html = html.replace("__FOUNDER_AVATAR__", avatar_uri)
    return html


def repair_html_reel(broken_html: str, error_msg: str, avatar_uri: str = "") -> str:
    safe_html = broken_html.replace(avatar_uri, "__FOUNDER_AVATAR__") if avatar_uri else broken_html
    prompt = f"""Fix this 1080x1920 bespoke animated HTML Reel so `window.renderFrame(t)` has ZERO JS errors, switches all 6 scenes cleanly with rich motion graphics & smooth vector animations, keeps `__FOUNDER_AVATAR__`, has NO `01 // HOOK` tags, and displays `#subtitle` clearly.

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
