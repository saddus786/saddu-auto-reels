"""Saddu.com Autonomous AI Growth & Reels Engine v3:
1. Audits your Instagram account performance (Meta Insights API) to learn winning topics & peak hours
2. Hunts live viral Indian business trends via Gemini Google Search Grounding
3. AI Creative Director designs a fresh topic + unique color theme + high-converting 6-scene script
4. Locked single-voice Indian Hindi TTS (edge-tts primary, phonetic normalizer) -> ZERO mid-video voice change!
5. AI Motion-Graphics Coder writes custom 1080x1920 HTML/CSS/SVG + Playwright anti-stuck verification + auto-repair
6. Renders 30fps H.264/AAC MP4, uploads to Hostinger FTP & publishes live to Instagram Reels
"""
import os
import re
import sys
import json
import uuid
import base64
import ftplib
import subprocess
from pathlib import Path
from datetime import datetime
import requests
from dotenv import load_dotenv

from trend_hunter import fetch_viral_trend_angles
from content_calendar import pop_next_calendar_slot, mark_calendar_slot_done
from ig_analytics_auditor import run_instagram_audit, summarize_audit_for_prompt
from html_generator import generate_html_reel, repair_html_reel
from fallback_reel_builder import build_fallback_html
from infinite_canvas_builder import build_infinite_canvas_html
from studio_engines import (
    build_google_search_radar_html,
    build_dark_neon_saas_html,
    build_blueprint_whatsapp_html,
    build_pastel_viral_mesh_html,
)
from render_html_reel import verify_html_reel, render_html_to_mp4
from remotion_renderer import render_with_remotion
from instagram_publisher import InstagramReelsPublisher
from cover_generator import generate_reel_cover
from social_cross_poster import publish_facebook_reel, publish_youtube_short
from reference_cloner import download_and_extract_reference, analyze_reference_reel_to_plan, build_timing_from_reference_audio

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
TOPICS_FILE = BASE_DIR / "used_topics.json"
THEMES_FILE = BASE_DIR / "used_themes.json"
AUDIT_FILE = BASE_DIR / "ig_audit_report.json"
PERF_LOG_FILE = BASE_DIR / "performance_log.json"
CALENDAR_FILE = BASE_DIR / "content_calendar_30d.json"

BRAND_NAME = os.environ.get("BRAND_NAME", "Saddu.com")
BRAND_PHONE = os.environ.get("BRAND_PHONE", "9953646502")
BRAND_HANDLE = os.environ.get("BRAND_HANDLE", "@saddu.com")
NICHE = os.environ.get(
    "CONTENT_NICHE",
    "Website Development, Custom CRM, WhatsApp & Instagram Automation, AI Chatbots, AI Voice Assistants, SEO, Mobile Apps & Full AI Business Automation",
)
CUSTOM_TOPIC = os.environ.get("CUSTOM_TOPIC", "").strip()
REFERENCE_REEL_URL = os.environ.get("REFERENCE_REEL_URL", "").strip()
CLONE_AUDIO_MODE = os.environ.get("CLONE_AUDIO_MODE", "rebrand_saddu_voice").strip().lower()
CUSTOM_SCRIPT = os.environ.get("CUSTOM_SCRIPT", "").strip()
# Auto-detect if user pasted a full multi-sentence script into custom_topic
if not CUSTOM_SCRIPT and CUSTOM_TOPIC and (len(CUSTOM_TOPIC.split()) >= 12 or "\n" in CUSTOM_TOPIC or "।" in CUSTOM_TOPIC):
    CUSTOM_SCRIPT = CUSTOM_TOPIC
    CUSTOM_TOPIC = ""


def _split_custom_script_into_6_scenes(raw_script: str) -> list[str]:
    """Splits user's EXACT script cleanly into 6 balanced scenes WITHOUT changing a single word."""
    cleaned = re.sub(r"\*\*|__", "", raw_script).strip()
    raw_lines = [ln.strip() for ln in cleaned.splitlines() if ln.strip()]
    sentences: list[str] = []
    for ln in raw_lines:
        parts = [p.strip() for p in re.split(r"(?<=[।?!.])\s+", ln) if p.strip()]
        sentences.extend(parts or [ln])
    if not sentences:
        return [cleaned] * 6
    if len(sentences) <= 6:
        # Pad by splitting longest sentence on comma/conjunction if fewer than 6
        while len(sentences) < 6:
            idx = max(range(len(sentences)), key=lambda i: len(sentences[i]))
            s = sentences[idx]
            mid = len(s) // 2
            split_at = s.find(",", mid // 2)
            if split_at == -1:
                split_at = s.find(" ", mid)
            if split_at <= 0:
                break
            sentences[idx:idx+1] = [s[:split_at+1].strip(), s[split_at+1:].strip()]
        while len(sentences) < 6:
            sentences.append(sentences[-1])
        return sentences[:6]
    # Group >6 sentences evenly into 6 scenes preserving exact order & wording
    total_chars = sum(len(s) for s in sentences)
    target = max(1, total_chars / 6.0)
    buckets: list[list[str]] = [[] for _ in range(6)]
    b_idx = 0
    for i, s in enumerate(sentences):
        remaining_sents = len(sentences) - i
        remaining_buckets = 6 - b_idx
        if remaining_sents == remaining_buckets:
            buckets[b_idx].append(s)
            b_idx += 1
        else:
            buckets[b_idx].append(s)
            if b_idx < 5 and sum(len(x) for x in buckets[b_idx]) >= target * 0.88:
                b_idx += 1
    return [" ".join(b).strip() for b in buckets]
_vg = os.environ.get("VOICE_GENDER", "auto").strip().lower()
VOICE_GENDER = ("male" if (datetime.now().hour // 2) % 2 == 0 else "female") if _vg == "auto" else _vg
RENDER_STYLE = os.environ.get("RENDER_STYLE", "auto_dynamic").strip().lower()
AVATAR_FILE = BASE_DIR / "assets" / "founder_avatar.jpg"


def _load_avatar_uri() -> str:
    if AVATAR_FILE.exists():
        b64 = base64.b64encode(AVATAR_FILE.read_bytes()).decode("ascii")
        return f"data:image/jpeg;base64,{b64}"
    return ""
TTS_ENGINE = os.environ.get("TTS_ENGINE", "gemini").strip().lower()
USE_REMOTION = os.environ.get("USE_REMOTION", "true").strip().lower() == "true"


def _load_list(path: Path) -> list[str]:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return []


def _append_list(path: Path, value: str, cap: int = 250) -> None:
    items = _load_list(path)
    items.append(value)
    path.write_text(json.dumps(items[-cap:], ensure_ascii=False, indent=2), encoding="utf-8")


def _normalize_hindi_for_tts(text: str) -> str:
    """Ironclad phonetic normalizer so TTS NEVER mispronounces Saddu.com or 9953646502."""
    t = text
    # Catch English, Devanagari, and common typo/slur variants of Saddu.com
    t = re.sub(r"(?:saddu\s*\.?\s*com|saddudotcom|सद्दू\s*\.?\s*कॉम|सद्दू\s+डॉट\s+कॉम|सदू\s*\.?\s*कॉम|साद्दू\s*\.?\s*कॉम|साथियो\s*\.?\s*कॉम)", "सद्दू डॉट कॉम", t, flags=re.IGNORECASE)
    # Lock 9953646502 in any spaced/dashed format to exact unambiguous spoken Hindi-English digits
    t = re.sub(r"9[\s-]*9[\s-]*5[\s-]*3[\s-]*6[\s-]*4[\s-]*6[\s-]*5[\s-]*0[\s-]*2", "डबल नाइन, फाइव थ्री, सिक्स फोर, सिक्स फाइव, ज़ीरो टू", t)
    t = t.replace("24/7", "24 घंटे").replace("24x7", "24 घंटे")
    t = re.sub(r"\bCRM\b", "सी आर एम", t)
    t = re.sub(r"\bSEO\b", "एस ई ओ", t)
    t = re.sub(r"\bAI\b", "ए आई", t)
    t = re.sub(r"\bDM\b", "डी एम", t)
    t = re.sub(r"\bROI\b", "आर ओ आई", t)
    return t


def generate_creative_brief(used_topics: list[str], used_themes: list[str], trend_notes: str, audit_notes: str, calendar_slot: dict | None = None) -> dict:
    """AI Creative Director: combines viral web trends + Instagram audit learnings to design a fresh,
    high-sales Reel with a brand-new visual theme, Devanagari+English script, and dual CTA."""
    api_key = os.environ["GEMINI_API_KEY"]
    model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
    avoid_topics = ", ".join(used_topics[-25:]) or "None yet"
    avoid_themes = ", ".join(used_themes[-6:]) or "None yet"

    import random
    pillars = [
        "AI Voice Assistant & Auto-Calling Bot (answers every business phone call 24/7 in natural Hindi & books appointments)",
        "Custom CRM & Excel-to-Automation Upgrade (stop losing leads in Excel sheets & registers — automate follow-ups)",
        "Google & ChatGPT AI Search SEO (why Indian businesses show NOT FOUND on Google & lose daily calls)",
        "High-Converting Business Website & E-Commerce Store (lightning fast mobile UI that converts 3x inquiries)",
        "Custom Mobile App Development for Android & iOS (turn repeat customers into loyal app buyers)",
        "AI Chatbot for Website, WhatsApp & Instagram (replies in 2 seconds, shares catalog & collects payment links)",
        "Instagram Comment-to-DM Sales Funnel Automation (turn every Reel comment into an instant WhatsApp lead)",
        "Clinic, Salon, Real Estate & Coaching Auto-Booking + CRM Follow-Up System",
        "WhatsApp Business API Auto-Catalog, Order Recovery & Invoice Automation",
        "Full Business AI & Digital Marketing Automation (replace ₹65,000/mo manual chaos with 24x7 AI agents)",
    ]
    chosen_pillar = random.choice([p for p in pillars if p.split("(")[0].strip().lower() not in avoid_topics.lower()] or pillars)
    exact_user_scenes: list[str] | None = None
    if CUSTOM_SCRIPT:
        exact_user_scenes = _split_custom_script_into_6_scenes(CUSTOM_SCRIPT)
        numbered = "\n".join(f"  Scene {i+1}: {line}" for i, line in enumerate(exact_user_scenes))
        topic_rule = (
            "CRITICAL — USER PROVIDED AN EXACT CUSTOM SCRIPT! DO NOT REWRITE OR CHANGE THE VOICEOVER WORDS!\n"
            "You MUST use these EXACT 6 voiceover_hindi lines verbatim in scenes 1 to 6, and design ultra-convincing, "
            "high-contrast visual headlines, subtitle_chunks, and ui_items that match EACH exact sentence:\n"
            f"{numbered}"
        )
    elif CUSTOM_TOPIC:
        topic_rule = f"Use this exact topic: {CUSTOM_TOPIC}."
    elif calendar_slot:
        topic_rule = (
            f"FOLLOW THIS 30-DAY STRATEGIC CALENDAR BRIEF:\n"
            f"- Topic: {calendar_slot.get('topic')}\n"
            f"- Service: {calendar_slot.get('service_category')}\n"
            f"- Hook Formula: {calendar_slot.get('hook_formula')}\n"
            f"- Opening Hook Angle: {calendar_slot.get('hook_angle')}\n"
            f"- Preferred CTA Keyword: {calendar_slot.get('cta_keyword', 'AUTO')}"
        )
    else:
        topic_rule = f"MUST focus specifically on this service pillar: {chosen_pillar}. Do NOT repeat any of these previous topics: {avoid_topics}."

    prompt = f"""You are the Chief Growth & Creative Director for {BRAND_NAME} (Phone/WhatsApp: {BRAND_PHONE}), an Indian Website Development, WhatsApp/Instagram Automation, Custom CRM, SEO & Digital Marketing Automation agency.
Your #1 goal: generate MAXIMUM inbound phone calls, WhatsApp messages, and comment DMs from Saddu.com's exact target audience (Priority #1: Product Manufacturers & Factory Owners; Priority #2: International Exporters; Priority #3: Traders, Wholesalers & Suppliers; Priority #4: Service Providers & all small-to-large businesses).

{topic_rule}

LIVE VIRAL TRENDS IN OUR NICHE:
{trend_notes or "Focus on high-urgency Indian business lead loss, slow replies, invisible websites, or manual CRM chaos."}

{audit_notes}

Choose a **COMPLETELY DIFFERENT visual theme & color mood** from recent themes: {avoid_themes}.
ALWAYS use BRIGHT, LUMINOUS, LUXURY LIGHT-THEME aesthetics (`"is_dark": false` — NEVER dark/black backgrounds!). Rotate boldly across fresh light palettes: Pearl White + Royal Blue Mesh, Warm Ivory Copy-Pen Paper + Coral/Teal, Mint Fresh SaaS + Emerald, Soft Lavender Pastel + Violet, Crisp Sky Blueprint + Cobalt, Peach-Cream Luxury Light + Indigo.

Return STRICT JSON only (no markdown fences) matching this exact schema:
{{
  "topic": "Short punchy English topic title (3-5 words)",
  "service_category": "Website Dev | WhatsApp Automation | Custom CRM | SEO & AI Search | IG Automation | Digital Marketing",
  "cta_keyword": "ONE_WORD_UPPERCASE_KEYWORD (e.g. AUDIT, AUTO, CRM, WEBSITE, SEO, SALES)",
  "visual_direction": {{
    "theme_name": "Unique 2-4 word theme name",
    "is_dark": false,
    "bg_primary": "#hex",
    "bg_secondary": "#hex",
    "card_bg": "#hex",
    "text_primary": "#hex",
    "text_muted": "#hex",
    "accent_primary": "#hex",
    "accent_secondary": "#hex",
    "danger_color": "#ef4444",
    "mood_notes": "Short art direction describing layout, bold UI cards & animation energy"
  }},
  "scenes": [
    {{
      "tag": "01 // HOOK",
      "visual_module": "missed_leads_inbox | crm_kanban_pipeline | whatsapp_live_chat | unified_hub_orbit | call_reminder_board | before_after_battle | google_search_flip | ai_voice_call | cost_slash_invoice | revenue_surge_scanner | comment_dm_funnel | brand_outro_card",
      "headline": "Short punchy 3-5 word visual headline",
      "voiceover_hindi": "Punchy conversational Hindi Devanagari + English tech words sentence (8-13 words)",
      "subtitle_chunks": [
        "Chunk 1 in Devanagari + English with *highlighted* keyword",
        "Chunk 2 in Devanagari + English with *highlighted* keyword"
      ],
      "ui_concept": "Specific rich UI animation matching this exact sentence (fill screen boldly, no empty gaps)",
      "ui_items": ["Short UI label 1", "Short UI label 2", "Short UI label 3"]
    }}
  ],
  "caption": "SEO-optimized Hinglish+English Instagram & YouTube caption: (1) Search-friendly 1-line hook containing exact buyer keywords (e.g. Manufacturer CRM, Export WhatsApp Automation, Business Website India, AI Voice Agent), (2) 3 crisp benefit bullets, (3) Comment CTA ('Comment [KEYWORD] for Free Demo'), (4) Direct Call/WhatsApp ({BRAND_NAME}, {BRAND_PHONE}), and (5) 12-15 high-intent Indian B2B SEO hashtags (#ManufacturersIndia #ExportersIndia #B2BAutomation #WhatsAppAutomation #CustomCRM #WebsiteDevelopmentIndia #DigitalMarketingIndia #SadduCom)."
}}

STRICT HIGH-CONVERSION DIRECT-RESPONSE COPYWRITING RULES:
- BANNED: Generic, boring textbook lines like "Aaj kal AI bahut zaroori hai" or "Apna business grow karein". Write like a top Indian B2B sales closer (Alex Hormozi Value Equation + Indian founder pain psychology) so business owners feel immediate urgency to call {BRAND_PHONE}!
- Create EXACTLY 6 scenes:
  - Scene 1 (01 // HOOK): Brutal scroll-stopping pattern-interrupt with a specific ₹-rupee loss, wasted ad spend, or relatable founder headache (e.g. "Ads pe ₹50,000 kharch kiye, par 2 ghante late reply se hot client competitor le gaya!").
  - Scene 2 (02 // PROBLEM): Twist the knife on real operational chaos (missed WhatsApp leads, Excel sheet mess, staff chhutti/busy, zero follow-up, Google par NOT FOUND).
  - Scene 3 (03 // SOLUTION): Present {BRAND_NAME}'s exact unfair-advantage system with concrete speed & mechanism (2-second WhatsApp AI reply, auto-CRM pipeline, 24x7 AI Voice calling, automated follow-ups).
  - Scene 4 (04 // RESULTS): Hard Before-vs-After ROI proof (save ₹35,000+/month staff overhead, 3X faster conversions, 0% missed leads, team on auto-pilot).
  - Scene 5 (05 // ENGAGE): Zero-risk irresistible offer — ask viewers to comment the exact `cta_keyword` to get a FREE Live Demo + Custom Automation Blueprint in DM.
  - Scene 6 (06 // CONTACT): High-authority direct-response closing CTA mentioning {BRAND_NAME} and calling or WhatsApping {BRAND_PHONE} today!
- Write `voiceover_hindi` and `subtitle_chunks` in punchy, natural **Devanagari Hindi + English business words** (e.g. "क्या आपकी *Website* Google पर *NOT FOUND* दिखती है?").
- Keep total voiceover across all 6 scenes crisp (~34 to 42 seconds total) UNLESS an exact custom script is provided above (in which case keep EVERY word of the user's script verbatim!)."""

    import time
    models = list(dict.fromkeys([model, "gemini-3.5-flash-lite", "gemini-3.6-flash", "gemini-3.5-flash"]))
    last_err = None
    for attempt in range(3):
        for m in models:
            try:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
                resp = requests.post(
                    url,
                    json={
                        "contents": [{"parts": [{"text": prompt}]}],
                        "generationConfig": {"responseMimeType": "application/json", "temperature": 0.88},
                    },
                    timeout=90,
                )
                if resp.status_code in (429, 500, 503):
                    last_err = f"{m} HTTP {resp.status_code}"
                    print(f"[CreativeDirector] {last_err}, retrying...")
                    time.sleep(8 * (attempt + 1))
                    continue
                resp.raise_for_status()
                raw = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
                data = json.loads(raw)
                if exact_user_scenes and isinstance(data.get("scenes"), list):
                    for i, exact_line in enumerate(exact_user_scenes):
                        if i < len(data["scenes"]):
                            data["scenes"][i]["voiceover_hindi"] = exact_line
                return data
            except Exception as e:
                last_err = f"{m} error: {e}"
                time.sleep(4)

    print(f"[CreativeDirector] All Gemini models busy ({last_err}) -> activating Bulletproof B2B Fallback Brief!")
    if exact_user_scenes:
        heads = ["Business Growth Alert", "Stop Losing Leads", "Saddu.com AI System", "Smart CRM Automation", "Zero Manual Chaos", f"Call {BRAND_PHONE} Today"]
        return {
            "topic": "Custom B2B Automation Reel",
            "service_category": "Custom CRM",
            "cta_keyword": "CRM",
            "visual_direction": {"theme_name": "Pearl Luxury SaaS", "is_dark": False, "accent_primary": "#2563eb", "accent_secondary": "#10b981"},
            "scenes": [
                {
                    "tag": f"0{i+1}",
                    "headline": heads[i % 6],
                    "voiceover_hindi": exact_user_scenes[i],
                    "subtitle_chunks": [exact_user_scenes[i]],
                    "ui_items": ["2-Sec AI Reply", "Smart CRM Pipeline", "3X Conversions"],
                }
                for i in range(6)
            ],
            "caption": f"Apne business ko 24/7 autopilot par laayein {BRAND_NAME} ke saath! Call/WhatsApp: {BRAND_PHONE} #SadduCom #BusinessAutomation #CustomCRM #IndiaB2B",
        }
    return {
        "topic": "Factory & Export AI CRM Automation",
        "service_category": "Custom CRM",
        "cta_keyword": "CRM",
        "visual_direction": {"theme_name": "Mint SaaS Luxury", "is_dark": False, "accent_primary": "#059669", "accent_secondary": "#2563eb"},
        "scenes": [
            {"tag": "01", "headline": "70% Factory Leads Lost!", "voiceover_hindi": "क्या आपकी फैक्ट्री और एक्सपोर्ट की हॉट लीड्स भी लेट रिप्लाई से कॉम्पिटिटर ले जा रहा है?", "subtitle_chunks": ["क्या आपकी *Factory* और *Export* लीड्स", "लेट रिप्लाई से *Competitor* ले जा रहा है?"], "ui_items": ["Missed Buyer Calls", "Excel Chaos", "Slow Follow-up"]},
            {"tag": "02", "headline": "Late Quote = Lost Deal", "voiceover_hindi": "आज जो सप्लायर दो सेकंड में कोटेशन और व्हाट्सऐप रिप्लाई देता है, बल्क ऑर्डर वही जीतता है!", "subtitle_chunks": ["जो *2 Second* में Quote भेजे", "*Bulk Order* वही जीतता है!"], "ui_items": ["4 Hr Manual Delay", "Buyer Ignored PDF", "Lost ₹5L+ Order"]},
            {"tag": "03", "headline": "Saddu.com B2B Smart CRM", "voiceover_hindi": "पेश है Saddu.com का स्मार्ट बी-टू-बी सीआरएम और व्हाट्सऐप एआई ऑटोमेशन सिस्टम!", "subtitle_chunks": ["पेश है *Saddu.com* का", "*Smart B2B CRM* & *WhatsApp AI*!"], "ui_items": ["2-Sec Auto Catalog", "GST Quote Ready", "Auto Team Assign"]},
            {"tag": "04", "headline": "3X Faster Export Deals", "voiceover_hindi": "हर इंडियामार्ट और एक्सपोर्ट इन्क्वायरी पर ऑटो रिप्लाई, कॉल रिमाइंडर और तीन गुना तेज डील क्लोजिंग!", "subtitle_chunks": ["*Zero Lead Leakage* &", "*3X Faster* Deal Closing!"], "ui_items": ["Zero Missed Leads", "Auto Follow-ups", "Save ₹40,000/mo"]},
            {"tag": "05", "headline": "Comment CRM For Free Demo", "voiceover_hindi": "अपनी फैक्ट्री का फ्री लाइव एआई डेमो पाने के लिए अभी कमेंट करें CRM!", "subtitle_chunks": ["फ्री लाइव डेमो के लिए", "अभी Comment करें *CRM*!"], "ui_items": ["Free Factory Audit", "Live CRM Demo", "Instant DM Link"]},
            {"tag": "06", "headline": "Call Saddu.com Today", "voiceover_hindi": "आज ही विजिट करें Saddu.com या कॉल और व्हाट्सऐप करें 9953646502 पर!", "subtitle_chunks": ["Visit *Saddu.com* or Call", "*9953646502* Today!"], "ui_items": [BRAND_PHONE]},
        ],
        "caption": f"Apni Factory aur Export business ki leads 3X speed se close karein {BRAND_NAME} Smart CRM ke saath! Comment CRM ya Call/WhatsApp karein {BRAND_PHONE}. #ManufacturersIndia #ExportersIndia #B2BCRM #WhatsAppAutomation #SadduCom",
    }


def _tts_single_clip(text: str, out_mp3: Path) -> None:
    """Locked single-voice Hindi TTS so voice NEVER changes mid-video."""
    spoken = _normalize_hindi_for_tts(text)

    if TTS_ENGINE == "gemini" and os.environ.get("GEMINI_API_KEY", "").strip():
        api_key = os.environ["GEMINI_API_KEY"].strip()
        gemini_voice = os.environ.get("GEMINI_TTS_VOICE", "Puck" if VOICE_GENDER == "male" else "Kore")
        model = os.environ.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-tts")
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
            payload = {
                "contents": [{"parts": [{"text": spoken}]}],
                "generationConfig": {
                    "responseModalities": ["AUDIO"],
                    "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": gemini_voice}}},
                },
            }
            resp = requests.post(url, json=payload, timeout=90)
            if resp.status_code == 200:
                part = resp.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
                audio_bytes = base64.b64decode(part["data"])
                mime = (part.get("mimeType") or "").lower()
                raw_path = out_mp3.with_suffix(".wav" if "wav" in mime else ".pcm")
                raw_path.write_bytes(audio_bytes)
                cmd = (
                    ["ffmpeg", "-y", "-i", str(raw_path), "-codec:a", "libmp3lame", "-b:a", "192k", str(out_mp3)]
                    if "wav" in mime
                    else ["ffmpeg", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(raw_path), "-codec:a", "libmp3lame", "-b:a", "192k", str(out_mp3)]
                )
                subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                raw_path.unlink(missing_ok=True)
                return
        except Exception as e:
            print(f"[TTS] Gemini TTS error ({e}), falling back to edge-tts...")

    # Default & locked consistent voice: Microsoft Neural Indian Hindi (zero accent switch, zero RPM limit)
    edge_voice = os.environ.get(
        "EDGE_TTS_VOICE",
        "hi-IN-MadhurNeural" if VOICE_GENDER == "male" else "hi-IN-SwaraNeural",
    )
    subprocess.check_call(
        ["edge-tts", "--voice", edge_voice, "--rate=+8%", "--text", spoken, "--write-media", str(out_mp3)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def _probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True,
    ).strip()
    return float(out)


def _studio_master_voice(in_audio: Path, out_wav: Path) -> None:
    af = (
        "highpass=f=65,"
        "equalizer=f=145:width_type=h:width=110:g=4.2,"
        "atempo=1.04,equalizer=f=3200:width_type=h:width=1100:g=1.6,"
        "equalizer=f=8500:width_type=h:width=3000:g=2.4,"
        "acompressor=threshold=-20dB:ratio=2.8:attack=6:release=85:makeup=2.2,"
        "loudnorm=I=-15:TP=-1.5:LRA=7"
    )
    subprocess.check_call(
        ["ffmpeg", "-y", "-i", str(in_audio), "-af", af, "-ar", "48000", "-ac", "2", str(out_wav)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )


def _one_shot_gemini_human_tts(spoken_lines: list[str], out_raw: Path) -> bool:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key or TTS_ENGINE == "edge":
        return False
    voice_name = os.environ.get("GEMINI_TTS_VOICE", "Charon" if VOICE_GENDER == "male" else "Aoede")
    style_dir = (
        "High-energy, super excited, urgent and charismatic Indian male commercial ad narrator, punchy enthusiastic hooks, magnetic fast-paced sales closer energy, crisp natural Indian Hindi accent, close-mic studio clarity that makes viewers call immediately"
        if VOICE_GENDER == "male"
        else "High-energy, super excited, vibrant and captivating Indian female commercial ad narrator, enthusiastic scroll-stopping hook delivery, bright charismatic urgency, silky close-mic studio clarity, crisp natural Indian Hindi accent that drives instant inquiries"
    )
    full_transcript = " <short pause> ".join(spoken_lines)
    for model in [os.environ.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-tts"), "gemini-3.8-flash-lite-tts"]:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
            payload = {
                "contents": [{"role": "user", "parts": [{"text": full_transcript, "speech_metadata": {"style": style_dir}}]}],
                "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice_name}}}},
            }
            resp = requests.post(url, json=payload, timeout=120)
            if resp.status_code != 200:
                print(f"[HumanTTS] {model} HTTP {resp.status_code}: {resp.text[:160]}")
                continue
            part = resp.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
            audio_bytes = base64.b64decode(part["data"])
            mime = (part.get("mimeType") or "").lower()
            tmp = out_raw.with_suffix(".wav" if "wav" in mime else ".pcm")
            tmp.write_bytes(audio_bytes)
            if "wav" in mime:
                tmp.replace(out_raw)
            else:
                subprocess.check_call(["ffmpeg", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(tmp), str(out_raw)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                tmp.unlink(missing_ok=True)
            print(f"[HumanTTS] Luxury voice ready via {model} ({voice_name}, {VOICE_GENDER})")
            return True
        except Exception as e:
            print(f"[HumanTTS] {model} error ({e}), trying next...")
    return False


def _detect_pauses(wav_path: Path) -> list[float]:
    proc = subprocess.run(["ffmpeg", "-i", str(wav_path), "-af", "silencedetect=noise=-32dB:d=0.22", "-f", "null", "-"], capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", proc.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", proc.stderr)]
    return [(s + e) / 2.0 for s, e in zip(starts, ends)]


def generate_voiceover_and_timing(plan: dict, proj: Path) -> dict:
    clips_dir = proj / "clips"
    clips_dir.mkdir(parents=True, exist_ok=True)
    spoken_lines = [_normalize_hindi_for_tts(sc["voiceover_hindi"]) for sc in plan["scenes"]]
    raw_one_shot = clips_dir / "oneshot.wav"

    if _one_shot_gemini_human_tts(spoken_lines, raw_one_shot):
        padded = clips_dir / "oneshot_pad.wav"
        subprocess.check_call(["ffmpeg", "-y", "-i", str(raw_one_shot), "-af", "apad=pad_dur=0.85", str(padded)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        _studio_master_voice(padded, proj / "vo.wav")
        speech_dur, total_dur = _probe_duration(raw_one_shot), _probe_duration(proj / "vo.wav")
        n = len(plan["scenes"])
        char_weights = [max(10, len(line)) for line in spoken_lines]
        tot_w, pauses, bounds, acc = sum(char_weights), _detect_pauses(raw_one_shot), [0.0], 0
        for i in range(n - 1):
            acc += char_weights[i]
            expected = speech_dur * (acc / tot_w)
            best_p = min(pauses, key=lambda pt: abs(pt - expected)) if pauses else expected
            bounds.append(round(best_p, 3) if (abs(best_p - expected) < 1.6 and best_p > bounds[-1] + 1.5) else round(expected, 3))
        bounds.append(round(total_dur, 3))
        scenes_timing, sent_bounds, sfx_events = [], [], []
        for i, sc in enumerate(plan["scenes"]):
            start_s, end_s = bounds[i], bounds[i + 1]
            dur = max(0.5, end_s - start_s)
            raw_chunks = sc.get("subtitle_chunks") or [sc["voiceover_hindi"]]
            cw = [max(4, len(c.replace("*", ""))) for c in raw_chunks]
            ctot, chunks_timed, c_cur = sum(cw), [], start_s
            for ch_txt, w in zip(raw_chunks, cw):
                ch_dur = dur * (w / ctot)
                chunks_timed.append({"text": ch_txt, "start_s": round(c_cur, 3), "end_s": round(c_cur + ch_dur, 3)})
                c_cur += ch_dur
            scenes_timing.append({"index": i, "start_s": round(start_s, 3), "end_s": round(end_s, 3), "duration_s": round(dur, 3), "chunks": chunks_timed})
            sent_bounds.append([round(start_s, 3), round(end_s, 3)])
            if i > 0:
                sfx_events.append({"t": round(max(0.0, start_s - 0.08), 3), "type": "whoosh", "gain": 0.06})
            sfx_events.append({"t": round(start_s + 0.14, 3), "type": "pop" if i < n - 1 else "ding", "gain": 0.075})
        timing = {"fps": 30, "duration_s": round(total_dur, 3), "n_frames": int(round(total_dur * 30)), "sent": sent_bounds, "scenes": scenes_timing}
        (proj / "timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2), encoding="utf-8")
        (proj / "sfx.json").write_text(json.dumps({"events": sfx_events}, indent=2), encoding="utf-8")
        return timing

    pause_s = 0.14
    pause_wav = clips_dir / "pause.wav"
    subprocess.check_call(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(pause_s), str(pause_wav)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    concat_list, scenes_timing, sent_bounds, sfx_events, cursor = [], [], [], [], 0.0
    for i, sc in enumerate(plan["scenes"]):
        mp3, wav = clips_dir / f"s{i}.mp3", clips_dir / f"s{i}.wav"
        _tts_single_clip(sc["voiceover_hindi"], mp3)
        subprocess.check_call(["ffmpeg", "-y", "-i", str(mp3), "-af", "silenceremove=start_periods=1:start_silence=0.03:start_threshold=-42dB", "-ar", "48000", "-ac", "2", str(wav)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        dur = _probe_duration(wav)
        start_s, end_s = cursor, cursor + dur
        raw_chunks = sc.get("subtitle_chunks") or [sc["voiceover_hindi"]]
        cw = [max(4, len(c.replace("*", ""))) for c in raw_chunks]
        ctot, chunks_timed, c_cur = sum(cw), [], start_s
        for ch_txt, w in zip(raw_chunks, cw):
            ch_dur = dur * (w / ctot)
            chunks_timed.append({"text": ch_txt, "start_s": round(c_cur, 3), "end_s": round(c_cur + ch_dur, 3)})
            c_cur += ch_dur
        scenes_timing.append({"index": i, "start_s": round(start_s, 3), "end_s": round(end_s + pause_s, 3), "duration_s": round(dur + pause_s, 3), "chunks": chunks_timed})
        sent_bounds.append([round(start_s, 3), round(end_s, 3)])
        if i > 0:
            sfx_events.append({"t": round(max(0.0, start_s - 0.08), 3), "type": "whoosh", "gain": 0.06})
        sfx_events.append({"t": round(start_s + 0.14, 3), "type": "pop" if i < len(plan["scenes"]) - 1 else "ding", "gain": 0.075})
        concat_list.extend([f"file '{wav.resolve()}'", f"file '{pause_wav.resolve()}'"])
        cursor = end_s + pause_s
    tail_wav = clips_dir / "tail.wav"
    subprocess.check_call(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.9", str(tail_wav)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    concat_list.append(f"file '{tail_wav.resolve()}'")
    total_dur = cursor + 0.9
    scenes_timing[-1]["end_s"] = round(total_dur, 3)
    list_file = clips_dir / "concat.txt"
    list_file.write_text("\n".join(concat_list) + "\n", encoding="utf-8")
    raw_join = clips_dir / "raw_join.wav"
    subprocess.check_call(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file), "-ar", "48000", "-ac", "2", str(raw_join)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    _studio_master_voice(raw_join, proj / "vo.wav")
    timing = {"fps": 30, "duration_s": round(total_dur, 3), "n_frames": int(round(total_dur * 30)), "sent": sent_bounds, "scenes": scenes_timing}
    (proj / "timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2), encoding="utf-8")
    (proj / "sfx.json").write_text(json.dumps({"events": sfx_events}, indent=2), encoding="utf-8")
    return timing


def upload_to_hostinger_ftp(local_mp4: Path, filename: str) -> str:
    host = os.environ["FTP_HOST"]
    port = int(os.environ.get("FTP_PORT") or "21")
    user = os.environ["FTP_USER"]
    passwd = os.environ["FTP_PASS"]
    remote_dir = (os.environ.get("FTP_REMOTE_DIR") or "/public_html/reels").strip("/")
    public_base = os.environ["PUBLIC_REELS_URL"].rstrip("/")

    ftp = ftplib.FTP()
    ftp.connect(host, port, timeout=60)
    ftp.login(user, passwd)
    ftp.set_pasv(True)
    for part in remote_dir.split("/"):
        if not part:
            continue
        try:
            ftp.cwd(part)
        except ftplib.error_perm:
            ftp.mkd(part)
            ftp.cwd(part)
    with open(local_mp4, "rb") as f:
        ftp.storbinary(f"STOR {filename}", f)
    ftp.quit()
    return f"{public_base}/{filename}"


def delete_from_hostinger_ftp(filenames: list[str]) -> None:
    """Auto-deletes published MP4 & cover JPG from Hostinger FTP so storage stays 0 MB."""
    try:
        host = os.environ["FTP_HOST"]
        port = int(os.environ.get("FTP_PORT") or "21")
        user = os.environ["FTP_USER"]
        passwd = os.environ["FTP_PASS"]
        remote_dir = (os.environ.get("FTP_REMOTE_DIR") or "/public_html/reels").strip("/")
        ftp = ftplib.FTP()
        ftp.connect(host, port, timeout=45)
        ftp.login(user, passwd)
        ftp.set_pasv(True)
        for part in remote_dir.split("/"):
            if part:
                ftp.cwd(part)
        for fn in set(filenames) | {f for f in ftp.nlst() if f.startswith(("reel_", "cover_")) and f.endswith((".mp4", ".jpg"))}:
            try:
                ftp.delete(fn)
                print(f"[FTP Cleanup] Deleted {fn} from Hostinger (storage stays 0 MB!)")
            except Exception as e:
                print(f"[FTP Cleanup] Could not delete {fn}: {e}")
        ftp.quit()
    except Exception as e:
        print(f"[FTP Cleanup] Skipped ({e})")


def run_once(dry_run: bool = False, audit_notes: str = "", audit_report: dict | None = None) -> dict:
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S_") + uuid.uuid4().hex[:6]
    proj = BASE_DIR / "runs" / run_id
    proj.mkdir(parents=True, exist_ok=True)

    used_topics = _load_list(TOPICS_FILE)
    used_themes = _load_list(THEMES_FILE)

    if REFERENCE_REEL_URL:
        print(f"[{run_id}] 1/7 Reference Reel Cloner active -> extracting audio & matching style...")
        _, ref_mp3 = download_and_extract_reference(REFERENCE_REEL_URL, proj)
        plan = analyze_reference_reel_to_plan(ref_mp3, BRAND_NAME, BRAND_PHONE, BRAND_HANDLE)
        (proj / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
        theme_name = plan.get("recommended_world", "pastel_viral_mesh")
        calendar_slot = None
        if CLONE_AUDIO_MODE == "keep_reference_audio":
            print(f"[{run_id}] 3/7 Using extracted reference audio track directly with Saddu.com branding...")
            timing = build_timing_from_reference_audio(ref_mp3, plan, proj)
        else:
            print(f"[{run_id}] 3/7 Generating rebranded Saddu.com excited voiceover ({VOICE_GENDER})...")
            timing = generate_voiceover_and_timing(plan, proj)
    else:
        print(f"[{run_id}] 1/7 Checking 30-Day Marketing Brain Calendar & live viral trends...")
        calendar_slot = None if (CUSTOM_TOPIC or CUSTOM_SCRIPT) else pop_next_calendar_slot(CALENDAR_FILE, NICHE, BRAND_NAME, audit_notes)
        trend_notes = fetch_viral_trend_angles(NICHE, used_topics)

        print(f"[{run_id}] 2/7 AI Creative Director designing fresh topic, theme & sales script...")
        plan = generate_creative_brief(used_topics, used_themes, trend_notes, audit_notes, calendar_slot=calendar_slot)
        (proj / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
        theme_name = plan.get("visual_direction", {}).get("theme_name", "Custom AI Theme")
        print(f"[{run_id}] Topic: {plan['topic']} | Theme: {theme_name} | CTA: {plan['cta_keyword']}")

        print(f"[{run_id}] 3/7 Generating locked single-voice Hindi voiceover ({VOICE_GENDER})...")
        timing = generate_voiceover_and_timing(plan, proj)
    print(f"[{run_id}] Audio ready: {timing['duration_s']:.2f}s ({timing['n_frames']} frames @ 30fps)")

    print(f"[{run_id}] 4/7 Mixing upbeat 118-BPM sidechain-ducked BGM + synced SFX...")
    subprocess.check_call([sys.executable, str(BASE_DIR / "make_music_mix.py"), str(proj)])

    html_path = proj / "reel.html"
    avatar_uri = _load_avatar_uri()
    import random
    ENGINES = {
        "google_search_radar": build_google_search_radar_html,
        "dark_neon_saas": build_dark_neon_saas_html,
        "blueprint_whatsapp": build_blueprint_whatsapp_html,
        "pastel_viral_mesh": build_pastel_viral_mesh_html,
        "isometric_invoice": build_pastel_viral_mesh_html,
        "infinite_canvas": build_infinite_canvas_html,
    }
    DYNAMIC_THEME_POOL = [
        "pearl_royal_blue", "mint_saas_light", "lavender_creator", "warm_editorial_sand",
        "sky_blueprint_clean", "rose_pastel_studio",
    ]
    fresh_themes = [th for th in DYNAMIC_THEME_POOL if th not in used_themes[-4:]] or DYNAMIC_THEME_POOL
    chosen_theme_id = random.choice(fresh_themes)
    _append_list(THEMES_FILE, chosen_theme_id)

    ALL_ANIMATED_WORLDS = [
        "dynamic_storyboard",
        "pastel_viral_mesh",
        "blueprint_whatsapp",
        "google_search_radar",
        "isometric_invoice",
        "workflow_radar_matrix",
        "editorial_grid_3d",
        "infinite_canvas",
    ]
    if RENDER_STYLE == "ai_from_scratch":
        chosen_engine = "ai_from_scratch"
    elif RENDER_STYLE == "auto_dynamic":
        if REFERENCE_REEL_URL and plan.get("recommended_world") in ALL_ANIMATED_WORLDS:
            chosen_engine = plan["recommended_world"]
        elif CUSTOM_SCRIPT:
            chosen_engine = "dynamic_storyboard"
        else:
            topic_blob = " ".join([
                plan.get("topic", ""),
                plan.get("service_category", ""),
                " ".join(sc.get("voiceover_hindi", "") for sc in plan.get("scenes", [])[:2]),
            ]).lower()
            recent_w = set(used_themes[-2:])
            if any(k in topic_blob for k in ("seo", "google", "गूगल", "search", "not found", "ranking", "chatgpt")) and "google_search_radar" not in recent_w:
                chosen_engine = "google_search_radar"
            elif any(k in topic_blob for k in ("whatsapp", "व्हाट्सऐप", "chatbot", "चैटबॉट", "auto-reply", "reply")) and "blueprint_whatsapp" not in recent_w:
                chosen_engine = "blueprint_whatsapp"
            elif any(k in topic_blob for k in ("salary", "सैलरी", "invoice", "commission", "कमीशन", "₹", "खर्च", "cost", "65,000")) and "isometric_invoice" not in recent_w:
                chosen_engine = "isometric_invoice"
            elif any(k in topic_blob for k in ("agent", "workflow", "radar", "competitor", "b2b", "funnel", "automation")) and "workflow_radar_matrix" not in recent_w:
                chosen_engine = "workflow_radar_matrix"
            elif any(k in topic_blob for k in ("app", "android", "ios", "crm", "सीआरएम", "pipeline", "factory", "export")) and "dynamic_storyboard" not in recent_w:
                chosen_engine = "dynamic_storyboard"
            else:
                fresh_worlds = [w for w in ALL_ANIMATED_WORLDS if w not in used_themes[-4:]] or ALL_ANIMATED_WORLDS
                chosen_engine = random.choice(fresh_worlds)
            _append_list(THEMES_FILE, chosen_engine)
    elif RENDER_STYLE == "dynamic_storyboard":
        chosen_engine = "dynamic_storyboard"
    elif RENDER_STYLE in ALL_ANIMATED_WORLDS or RENDER_STYLE == "ai_from_scratch":
        chosen_engine = RENDER_STYLE
    elif RENDER_STYLE in ENGINES:
        chosen_engine = RENDER_STYLE
    else:
        chosen_engine = "dynamic_storyboard"

    out_dir = proj / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    final_mp4 = out_dir / "final.mp4"
    cover_jpg = out_dir / "cover.jpg"
    remotion_dir = BASE_DIR / "remotion_studio"

    if chosen_engine == "ai_from_scratch":
        print(f"[{run_id}] 5/7 AI Motion Director building 100% BESPOKE Zero-Template visuals from scratch...")
        rendered_custom = False
        try:
            html_code = generate_html_reel(plan, timing, BRAND_NAME, BRAND_PHONE, BRAND_HANDLE, avatar_uri=avatar_uri)
            html_path.write_text(html_code, encoding="utf-8")
            ok, msg = verify_html_reel(html_path, timing)
            print(f"[{run_id}] Bespoke HTML Verify #1: ok={ok} ({msg})")
            for rep in range(2):
                if ok:
                    break
                print(f"[{run_id}] Repairing bespoke HTML (attempt {rep + 1})...")
                html_code = repair_html_reel(html_code, msg, avatar_uri=avatar_uri)
                html_path.write_text(html_code, encoding="utf-8")
                ok, msg = verify_html_reel(html_path, timing)
                print(f"[{run_id}] Bespoke HTML Verify after repair #{rep + 1}: ok={ok} ({msg})")
            if ok:
                print(f"[{run_id}] 6/7 Rendering bespoke 30fps Zero-Template MP4 via Playwright...")
                render_html_to_mp4(html_path, proj / "mix.wav", final_mp4, timing["n_frames"], fps=30)
                rendered_custom = True
            else:
                print(f"[{run_id}] Bespoke HTML verify did not pass ({msg}) -> falling back to Remotion dynamic_storyboard...")
        except Exception as e:
            print(f"[{run_id}] Bespoke AI director error ({e}) -> falling back to Remotion dynamic_storyboard...")

        if not rendered_custom:
            render_with_remotion(
                remotion_dir=remotion_dir,
                plan=plan,
                timing=timing,
                mix_wav=proj / "mix.wav",
                out_mp4=final_mp4,
                style_mode="dynamic_storyboard",
                brand_name=BRAND_NAME,
                brand_phone=BRAND_PHONE,
                brand_handle=BRAND_HANDLE,
                theme_id=chosen_theme_id,
            )
    elif USE_REMOTION and chosen_engine != "infinite_canvas" and (remotion_dir / "package.json").exists():
        print(f"[{run_id}] 5/7 Rendering with Remotion Studio ({chosen_engine} | theme={chosen_theme_id})...")
        try:
            render_with_remotion(
                remotion_dir=remotion_dir,
                plan=plan,
                timing=timing,
                mix_wav=proj / "mix.wav",
                out_mp4=final_mp4,
                style_mode=chosen_engine,
                brand_name=BRAND_NAME,
                brand_phone=BRAND_PHONE,
                brand_handle=BRAND_HANDLE,
                theme_id=chosen_theme_id,
            )
        except Exception as e:
            print(f"[{run_id}] Remotion render fallback ({e}) -> using Playwright Luxury Engine...")
            builder = ENGINES.get(chosen_engine, build_pastel_viral_mesh_html)
            html_path.write_text(builder(plan, timing, BRAND_NAME, BRAND_PHONE, BRAND_HANDLE, avatar_uri), encoding="utf-8")
            render_html_to_mp4(html_path, proj / "mix.wav", final_mp4, timing["n_frames"], fps=30)
    else:
        builder = ENGINES.get(chosen_engine, build_infinite_canvas_html)
        html_path.write_text(builder(plan, timing, BRAND_NAME, BRAND_PHONE, BRAND_HANDLE, avatar_uri), encoding="utf-8")
        render_html_to_mp4(html_path, proj / "mix.wav", final_mp4, timing["n_frames"], fps=30)
    generate_reel_cover(plan, cover_jpg, BRAND_NAME, BRAND_PHONE, avatar_uri=avatar_uri)

    if dry_run:
        _append_list(TOPICS_FILE, plan["topic"])
        _append_list(THEMES_FILE, theme_name)
        if calendar_slot:
            mark_calendar_slot_done(CALENDAR_FILE, calendar_slot.get("topic", ""))
        print(f"[{run_id}] DRY RUN complete! Saved topic & engine ({theme_name}). MP4 + Cover ready.")
        return {"run_id": run_id, "topic": plan["topic"], "theme": theme_name, "local_mp4": str(final_mp4)}

    print(f"[{run_id}] 7/7 Uploading MP4 & Branded Cover to Hostinger FTP...")
    mp4_name, cov_name = f"reel_{run_id}.mp4", f"cover_{run_id}.jpg"
    video_url = upload_to_hostinger_ftp(final_mp4, mp4_name)
    cover_url = upload_to_hostinger_ftp(cover_jpg, cov_name)
    print(f"[{run_id}] Public URLs ready -> MP4: {video_url} | Cover: {cover_url}")

    try:
        pub = InstagramReelsPublisher()
        result = pub.publish_reel(video_url=video_url, caption=plan["caption"], cover_url=cover_url)
        print(f"[{run_id}] LIVE ON INSTAGRAM! Media ID: {result['media_id']}")

        # Cross-post same MP4 to Facebook Reels + YouTube Shorts (gracefully skips if optional secrets unset)
        publish_facebook_reel(video_url=video_url, caption=plan["caption"], local_mp4=final_mp4)
        publish_youtube_short(local_mp4=final_mp4, title=f"{plan['topic']} | {BRAND_NAME}", description=plan["caption"])
    finally:
        # ALWAYS auto-delete MP4 & Cover from Hostinger FTP (even on error) so hosting stays 0 MB!
        delete_from_hostinger_ftp([mp4_name, cov_name])

    # Record performance metadata for 7-day self-tuning
    _append_list(TOPICS_FILE, plan["topic"])
    _append_list(THEMES_FILE, theme_name)
    if calendar_slot:
        mark_calendar_slot_done(CALENDAR_FILE, calendar_slot.get("topic", ""))
    perf_entries = _load_list(PERF_LOG_FILE)
    perf_entries.append({
        "media_id": str(result["media_id"]),
        "topic": plan["topic"],
        "engine": theme_name,
        "voice_gender": VOICE_GENDER,
        "cta_keyword": plan.get("cta_keyword", "AUTO"),
        "published_at": datetime.now().isoformat(),
    })
    PERF_LOG_FILE.write_text(json.dumps(perf_entries[-300:], ensure_ascii=False, indent=2), encoding="utf-8")
    return {"run_id": run_id, "topic": plan["topic"], "theme": theme_name, "video_url": video_url, **result}


if __name__ == "__main__":
    dry = "--dry-run" in sys.argv
    batch = max(1, min(5, int(os.environ.get("BATCH_COUNT", "1"))))
    report = run_instagram_audit(AUDIT_FILE, PERF_LOG_FILE)
    if _vg == 'auto' and report.get('winning_voice') in ('male', 'female'):
        import random
        if random.random() < 0.65:
            VOICE_GENDER = report['winning_voice']
            print(f'[7-Day Tuner] Boosted winning voice -> {VOICE_GENDER}')
    audit_notes = summarize_audit_for_prompt(report)
    import time
    for b in range(batch):
        print(f"\n=== Batch Reel {b + 1}/{batch} ===")
        for retry in range(1, 4):
            try:
                run_once(dry_run=dry, audit_notes=audit_notes, audit_report=report)
                break
            except Exception as e:
                print(f"[Auto-Recovery] Attempt {retry}/3 failed: {e}")
                if retry == 3:
                    raise
                print("[Auto-Recovery] Waiting 12s and recreating Reel automatically...")
                time.sleep(12)
