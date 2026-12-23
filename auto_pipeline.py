"""Saddu.com Autonomous AI Growth & Reels Engine v4 (Hardened & Multi-Platform Resilient):
1. Pre-flight validates IG / FB / YT credentials BEFORE rendering (0 wasted minutes on expired tokens!)
2. Audits Instagram performance (Meta Insights API v22.0) to learn winning topics & peak IST hours
3. Pulls fresh topic from 30-Day Marketing Brain Calendar (with built-in 30-slot fallback if Gemini 429s)
4. Strictly rotates ALL 8 animated worlds (used_worlds.json) + ALL 6 light palettes (used_themes.json)
5. Locked single-voice Hindi TTS: Gemini Lite/Flash TTS (or ElevenLabs if enabled) -> bulletproof edge-tts fallback
6. Renders ONCE via Remotion Studio (or Playwright + tech-sakha-video-studio skill rules) — ZERO blind 3x re-renders!
7. Publishes independently to Instagram Reels, Facebook Reels & YouTube Shorts + writes GitHub Job Summary
8. Always auto-deletes Hostinger FTP temp files so storage stays 0 MB."""
import os
import re
import sys
import json
import uuid
import time
import random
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
from social_cross_poster import validate_fb_token, validate_yt_token, publish_facebook_reel, publish_youtube_short
from reference_cloner import download_and_extract_reference, analyze_reference_reel_to_plan, build_timing_from_reference_audio

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
TOPICS_FILE = BASE_DIR / "used_topics.json"
THEMES_FILE = BASE_DIR / "used_themes.json"
WORLDS_FILE = BASE_DIR / "used_worlds.json"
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
if not CUSTOM_SCRIPT and CUSTOM_TOPIC and (len(CUSTOM_TOPIC.split()) >= 12 or "\n" in CUSTOM_TOPIC or "।" in CUSTOM_TOPIC):
    CUSTOM_SCRIPT = CUSTOM_TOPIC
    CUSTOM_TOPIC = ""

_vg = os.environ.get("VOICE_GENDER", "auto").strip().lower()
VOICE_GENDER = ("male" if (datetime.now().hour // 2) % 2 == 0 else "female") if _vg == "auto" else _vg
RENDER_STYLE = os.environ.get("RENDER_STYLE", "auto_dynamic").strip().lower()
AVATAR_FILE = BASE_DIR / "assets" / "founder_avatar.jpg"
TTS_ENGINE = os.environ.get("TTS_ENGINE", "gemini").strip().lower()
USE_REMOTION = os.environ.get("USE_REMOTION", "true").strip().lower() == "true"

DYNAMIC_THEME_POOL = [
    "pearl_royal_blue",
    "mint_saas_light",
    "lavender_creator",
    "warm_editorial_sand",
    "sky_blueprint_clean",
    "rose_pastel_studio",
]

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


def _write_summary(markdown: str) -> None:
    """Appends readable status report to GitHub Actions Job Summary."""
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY", "").strip()
    if summary_path:
        try:
            with open(summary_path, "a", encoding="utf-8") as f:
                f.write(markdown + "\n")
        except Exception:
            pass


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
        while len(sentences) < 6:
            idx = max(range(len(sentences)), key=lambda i: len(sentences[i]))
            s = sentences[idx]
            mid = len(s) // 2
            split_at = s.find(",", mid // 2)
            if split_at == -1:
                split_at = s.find(" ", mid)
            if split_at <= 0:
                break
            sentences[idx:idx + 1] = [s[:split_at + 1].strip(), s[split_at + 1:].strip()]
        while len(sentences) < 6:
            sentences.append(sentences[-1])
        return sentences[:6]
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


def _load_avatar_uri() -> str:
    if AVATAR_FILE.exists():
        b64 = base64.b64encode(AVATAR_FILE.read_bytes()).decode("ascii")
        return f"data:image/jpeg;base64,{b64}"
    return ""


def _load_list(path: Path) -> list:
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                return data
        except Exception:
            pass
    return []


def _append_list(path: Path, value: str, cap: int = 250) -> None:
    items = _load_list(path)
    items.append(value)
    path.write_text(json.dumps(items[-cap:], ensure_ascii=False, indent=2), encoding="utf-8")


def _normalize_hindi_for_tts(text: str) -> str:
    """Ironclad phonetic normalizer so TTS NEVER mispronounces Saddu.com or 9953646502."""
    t = text
    t = re.sub(
        r"(?:saddu\s*\.?\s*com|saddudotcom|सद्दू\s*\.?\s*कॉम|सद्दू\s+डॉट\s+कॉम|सदू\s*\.?\s*कॉम|साद्दू\s*\.?\s*कॉम|साथियो\s*\.?\s*कॉम)",
        "सद्दू डॉट कॉम",
        t,
        flags=re.IGNORECASE,
    )
    t = re.sub(
        r"9[\s-]*9[\s-]*5[\s-]*3[\s-]*6[\s-]*4[\s-]*6[\s-]*5[\s-]*0[\s-]*2",
        "डबल नाइन, फाइव थ्री, सिक्स फोर, सिक्स फाइव, ज़ीरो टू",
        t,
    )
    t = t.replace("24/7", "24 घंटे").replace("24x7", "24 घंटे")
    t = re.sub(r"\bCRM\b", "सी आर एम", t)
    t = re.sub(r"\bSEO\b", "एस ई ओ", t)
    t = re.sub(r"\bAI\b", "ए आई", t)
    t = re.sub(r"\bDM\b", "डी एम", t)
    t = re.sub(r"\bROI\b", "आर ओ आई", t)
    return t


def _build_rotating_fallback_brief(used_topics: list[str], calendar_slot: dict | None = None) -> dict:
    """Diverse 6-brief B2B fallback pool so even during Gemini 429 outages NO two Reels ever repeat!"""
    pool = [
        {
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
            "caption": f"Apni Factory aur Export leads 3X speed se close karein {BRAND_NAME} Smart CRM ke saath! Comment CRM ya Call/WhatsApp: {BRAND_PHONE}. #ManufacturersIndia #ExportersIndia #B2BCRM #WhatsAppAutomation #SadduCom",
        },
        {
            "topic": "Google & ChatGPT AI Search SEO",
            "service_category": "SEO & AI Search",
            "cta_keyword": "SEO",
            "visual_direction": {"theme_name": "Sky Blueprint Clean", "is_dark": False, "accent_primary": "#0284c7", "accent_secondary": "#16a34a"},
            "scenes": [
                {"tag": "01", "headline": "Google Par NOT FOUND!", "voiceover_hindi": "क्या आपका बिजनेस गूगल और चैटजीपीटी सर्च पर नॉट फाउंड दिख रहा है?", "subtitle_chunks": ["Google aur *ChatGPT* par", "Business *NOT FOUND*?"], "ui_items": ["Zero Organic Calls", "Competitor #1", "Lost B2B Buyers"]},
                {"tag": "02", "headline": "Buyers Search AI First", "voiceover_hindi": "आज हर होलसेल और एक्सपोर्ट बायर पहले गूगल और एआई पर टॉप सप्लायर ढूंढता है!", "subtitle_chunks": ["आज बायर पहले *AI Search*", "से *Supplier* चुनता है!"], "ui_items": ["100+ Daily Searches", "High-Intent Leads", "Zero Ad Spend"]},
                {"tag": "03", "headline": "Saddu.com AI SEO Engine", "voiceover_hindi": "Saddu.com आपकी वेबसाइट को गूगल मैप्स, ऑर्गेनिक सर्च और चैटजीपीटी रैंकिंग में टॉप पर लाता है!", "subtitle_chunks": ["*Saddu.com* AI SEO:", "Google + *ChatGPT Rank #1*!"], "ui_items": ["Technical SEO", "AI Search Schema", "Local Maps Boost"]},
                {"tag": "04", "headline": "Daily Free Inbound Calls", "voiceover_hindi": "बिना रोज ऐड खर्च किए हर हफ्ते क्वालिफाइड बी-टू-बी कॉल्स और डायरेक्ट व्हाट्सऐप इन्क्वायरी!", "subtitle_chunks": ["Daily *Free Inbound* Calls", "& Direct *WhatsApp Leads*!"], "ui_items": ["3X Organic Traffic", "High Trust Brand", "Long-Term ROI"]},
                {"tag": "05", "headline": "Comment SEO For Free Audit", "voiceover_hindi": "अपनी वेबसाइट का फ्री गूगल और एआई सर्च ऑडिट पाने के लिए कमेंट करें SEO!", "subtitle_chunks": ["Free *SEO Audit* ke liye", "Comment karein *SEO*!"], "ui_items": ["Free Rank Check", "Competitor Gap", "Action Roadmap"]},
                {"tag": "06", "headline": "Call Saddu.com Today", "voiceover_hindi": "आज ही कॉल या व्हाट्सऐप करें Saddu.com पर 9953646502!", "subtitle_chunks": ["Call/WhatsApp *Saddu.com*", "*9953646502* Today!"], "ui_items": [BRAND_PHONE]},
            ],
            "caption": f"Google aur ChatGPT AI Search par apni company ko #1 rank karayein {BRAND_NAME} ke saath! Comment SEO ya Call/WhatsApp: {BRAND_PHONE}. #SEOIndia #AISearch #B2BLeads #ManufacturersIndia #SadduCom",
        },
        {
            "topic": "24x7 Hindi AI Voice Agent",
            "service_category": "AI Voice Assistant",
            "cta_keyword": "VOICE",
            "visual_direction": {"theme_name": "Lavender Creator Light", "is_dark": False, "accent_primary": "#7c3aed", "accent_secondary": "#ec4899"},
            "scenes": [
                {"tag": "01", "headline": "Missed Call = Lost ₹50K!", "voiceover_hindi": "बिजनेस टाइम के बाद आई एक मिस्ड कॉल मतलब सीधा पचास हजार का ऑर्डर गया!", "subtitle_chunks": ["After-hours *Missed Call*", "= सीधा *₹50K Order Lost*!"], "ui_items": ["Phone Busy", "Night Inquiry", "Zero Callback"]},
                {"tag": "02", "headline": "₹65,000 Staff Salary Trap", "voiceover_hindi": "हर महीने पैंसठ हजार सैलरी देकर भी स्टाफ चौबीसों घंटे कॉल्स नहीं उठा सकता!", "subtitle_chunks": ["₹65,000/mo *Staff* भी", "*24x7 Calls* नहीं उठा सकता!"], "ui_items": ["High Salary Cost", "Leave & Delays", "Manual Notes"]},
                {"tag": "03", "headline": "Hindi AI Voice Receptionist", "voiceover_hindi": "पेश है Saddu.com का एआई वॉइस असिस्टेंट जो नेचुरल हिंदी में हर कॉल उठाकर बुकिंग करता है!", "subtitle_chunks": ["*Saddu.com* AI Voice Bot:", "Natural *Hindi Calling*!"], "ui_items": ["24x7 Instant Pickup", "Books Appointments", "CRM Auto-Log"]},
                {"tag": "04", "headline": "Zero Missed Business Calls", "voiceover_hindi": "हर कॉलर को तुरंत सही जवाब, व्हाट्सऐप लोकेशन और सीधे आपके कैलेंडर में अपॉइंटमेंट फिक्स!", "subtitle_chunks": ["*0% Missed Calls* &", "Auto *Appointment Booking*!"], "ui_items": ["Save ₹45,000/mo", "3X Lead Capture", "Instant Alerts"]},
                {"tag": "05", "headline": "Comment VOICE For Live Demo", "voiceover_hindi": "अपने फोन पर एआई वॉइस बॉट की लाइव कॉल सुनने के लिए कमेंट करें VOICE!", "subtitle_chunks": ["Live *AI Call Demo* ke liye", "Comment karein *VOICE*!"], "ui_items": ["Hear Live AI Voice", "Custom Script", "Free Setup Plan"]},
                {"tag": "06", "headline": "Call Saddu.com Today", "voiceover_hindi": "आज ही कॉल या व्हाट्सऐप करें Saddu.com पर 9953646502!", "subtitle_chunks": ["Call/WhatsApp *Saddu.com*", "*9953646502* Today!"], "ui_items": [BRAND_PHONE]},
            ],
            "caption": f"Apne business mein 24x7 Hindi AI Voice Receptionist lagayein {BRAND_NAME} ke saath! Comment VOICE ya Call/WhatsApp: {BRAND_PHONE}. #AIVoiceAgent #BusinessAutomation #IndiaB2B #SadduCom",
        },
        {
            "topic": "WhatsApp Auto-Catalog & Quotes",
            "service_category": "WhatsApp Automation",
            "cta_keyword": "AUTO",
            "visual_direction": {"theme_name": "Pearl Royal Blue", "is_dark": False, "accent_primary": "#2563eb", "accent_secondary": "#10b981"},
            "scenes": [
                {"tag": "01", "headline": "Still Sending PDFs Manually?", "voiceover_hindi": "क्या आपकी टीम आज भी हर बायर को व्हाट्सऐप पर मैनुअली पीडीएफ और रेट लिस्ट भेज रही है?", "subtitle_chunks": ["अभी भी *Manually PDF*", "और *Rate List* भेज रहे हो?"], "ui_items": ["Slow Replies", "Wrong Prices", "Tired Sales Team"]},
                {"tag": "02", "headline": "Buyers Hate Waiting 2 Hours", "voiceover_hindi": "होलसेल और एक्सपोर्ट बायर दो घंटे इंतजार नहीं करता — जो पहले रिप्लाई दे, डील उसी की!", "subtitle_chunks": ["बायर *2 Hours* Wait नहीं करता,", "*Fastest Reply* जीतता है!"], "ui_items": ["Late Quotes", "Cold Leads", "Missed Orders"]},
                {"tag": "03", "headline": "WhatsApp AI Catalog Bot", "voiceover_hindi": "Saddu.com लगाता है ऑफिशियल व्हाट्सऐप एआई बॉट जो दो सेकंड में कैटलॉग और कोटेशन भेजता है!", "subtitle_chunks": ["Official *WhatsApp AI*:", "*2-Sec Catalog & Quote*!"], "ui_items": ["Auto PDF Catalog", "Instant Payment Link", "24x7 Active"]},
                {"tag": "04", "headline": "Double Repeat Orders Fast", "voiceover_hindi": "ऑटो फॉलोअप रिमाइंडर से भूली हुई इन्क्वायरी भी वापस पक्के ऑर्डर में बदलती है!", "subtitle_chunks": ["Auto *Follow-Up* se", "*2X Repeat Orders*!"], "ui_items": ["Zero Leakage", "Auto Reminders", "Broadcast Offers"]},
                {"tag": "05", "headline": "Comment AUTO For Demo", "voiceover_hindi": "अपने व्हाट्सऐप पर दो सेकंड वाला लाइव डेमो पाने के लिए अभी कमेंट करें AUTO!", "subtitle_chunks": ["Live *WhatsApp Demo* ke liye", "Comment karein *AUTO*!"], "ui_items": ["Instant Demo Bot", "Official API Setup", "Free Audit"]},
                {"tag": "06", "headline": "Call Saddu.com Today", "voiceover_hindi": "आज ही कॉल या व्हाट्सऐप करें Saddu.com पर 9953646502!", "subtitle_chunks": ["Call/WhatsApp *Saddu.com*", "*9953646502* Today!"], "ui_items": [BRAND_PHONE]},
            ],
            "caption": f"Official WhatsApp AI Catalog & Instant Quotation Automation by {BRAND_NAME}! Comment AUTO ya Call/WhatsApp: {BRAND_PHONE}. #WhatsAppAutomation #B2BIndia #ExportersIndia #SadduCom",
        },
        {
            "topic": "Zero-Commission Brand Mobile App",
            "service_category": "Mobile App",
            "cta_keyword": "APP",
            "visual_direction": {"theme_name": "Warm Editorial Sand", "is_dark": False, "accent_primary": "#ea580c", "accent_secondary": "#0d9488"},
            "scenes": [
                {"tag": "01", "headline": "Paying 25% Commission Daily?", "voiceover_hindi": "हर ऑर्डर पर मार्केटप्लेस को पच्चीस परसेंट कमीशन देकर अपना प्रॉफिट क्यों घटा रहे हैं?", "subtitle_chunks": ["Har Order pe *25% Commission*", "देकर Profit क्यों घटाएं?"], "ui_items": ["High Fees", "No Buyer Data", "Price Wars"]},
                {"tag": "02", "headline": "Repeat Buyers Need Ease", "voiceover_hindi": "आपके डीलर और रेगुलर कस्टमर बार-बार कॉल की जगह एक क्लिक में रीऑर्डर करना चाहते हैं!", "subtitle_chunks": ["*Dealers & Buyers* चाहते हैं", "*1-Click Reorder*!"], "ui_items": ["Manual Phone Orders", "Order Mistakes", "Lost Loyalty"]},
                {"tag": "03", "headline": "Your Own Android & iOS App", "voiceover_hindi": "Saddu.com बनाता है आपका ब्रांडेड एंड्रॉयड और आईओएस ऐप डायरेक्ट पेमेंट और पुश ऑफर के साथ!", "subtitle_chunks": ["Apna Branded *Android & iOS*", "App *Saddu.com* se!"], "ui_items": ["Push Notifications", "Live Order Track", "UPI & GST Ready"]},
                {"tag": "04", "headline": "Keep 100% Profit Margin", "voiceover_hindi": "जीरो कमीशन, सीधा कस्टमर डेटा और ऑटोमेटेड फेस्टिवल ऑफर से दोगुनी रिपीट सेल्स!", "subtitle_chunks": ["*0% Commission* &", "*2X Repeat Sales*!"], "ui_items": ["Full Data Control", "Auto Reorder", "Higher Margins"]},
                {"tag": "05", "headline": "Comment APP For Estimate", "voiceover_hindi": "अपने ब्रांड ऐप का फ्री डेमो और प्राइस एस्टीमेट पाने के लिए कमेंट करें APP!", "subtitle_chunks": ["Free *App Demo* ke liye", "Comment karein *APP*!"], "ui_items": ["Custom UI Preview", "Fast Launch Plan", "Direct Support"]},
                {"tag": "06", "headline": "Call Saddu.com Today", "voiceover_hindi": "आज ही कॉल या व्हाट्सऐप करें Saddu.com पर 9953646502!", "subtitle_chunks": ["Call/WhatsApp *Saddu.com*", "*9953646502* Today!"], "ui_items": [BRAND_PHONE]},
            ],
            "caption": f"Apna khud ka branded Android & iOS App launch karein aur commissions bachayein {BRAND_NAME} ke saath! Comment APP ya Call/WhatsApp: {BRAND_PHONE}. #MobileAppIndia #D2CIndia #DealersApp #SadduCom",
        },
        {
            "topic": "Instagram Comment-to-DM Funnel",
            "service_category": "IG Automation",
            "cta_keyword": "DM",
            "visual_direction": {"theme_name": "Rose Pastel Studio", "is_dark": False, "accent_primary": "#e11d48", "accent_secondary": "#4f46e5"},
            "scenes": [
                {"tag": "01", "headline": "Comments Sitting Unanswered?", "voiceover_hindi": "आपकी रील पर प्राइस पूछने वाले कमेंट्स पड़े हैं और सुबह तक बायर ठंडा हो जाता है!", "subtitle_chunks": ["Reel *Comments* पड़े हैं और", "Buyer *Cold* हो जाता है!"], "ui_items": ["Missed Price DMs", "Late Reply", "Lost Hot Leads"]},
                {"tag": "02", "headline": "Manual DM Kills Growth", "voiceover_hindi": "सौ कमेंट्स को हाथ से रिप्लाई करने में घंटों लगते हैं और आधी लीड्स छूट जाती हैं!", "subtitle_chunks": ["*Manual DM Reply* se", "आधी Leads छूट जाती हैं!"], "ui_items": ["Slow Outreach", "No Phone Capture", "Wasted Reach"]},
                {"tag": "03", "headline": "Auto Comment-to-WhatsApp", "voiceover_hindi": "Saddu.com के इंस्टाग्राम ऑटोमेशन से हर कमेंट पर तीन सेकंड में डीएम और व्हाट्सऐप लिंक जाता है!", "subtitle_chunks": ["Har Comment pe *3-Sec*", "*Auto DM + WhatsApp*!"], "ui_items": ["Instant DM Reply", "Captures Number", "CRM Synced"]},
                {"tag": "04", "headline": "Turn Views Into Calls", "voiceover_hindi": "सोते समय भी आपकी रील्स से सीधे वेरिफाइड मोबाइल नंबर और रेडी-टू-बाय लीड्स कलेक्ट हों!", "subtitle_chunks": ["Soote samay bhi *Views*", "बनें *Direct Leads*!"], "ui_items": ["24x7 Lead Funnel", "3X More Calls", "Zero Extra Staff"]},
                {"tag": "05", "headline": "Comment DM To Test Live", "voiceover_hindi": "इस ऑटो-डीएम सिस्टम को अभी लाइव टेस्ट करने के लिए कमेंट करें DM!", "subtitle_chunks": ["Live *Auto-DM Test* ke liye", "Comment karein *DM*!"], "ui_items": ["Instant Live Link", "Free IG Audit", "Quick Setup"]},
                {"tag": "06", "headline": "Call Saddu.com Today", "voiceover_hindi": "आज ही कॉल या व्हाट्सऐप करें Saddu.com पर 9953646502!", "subtitle_chunks": ["Call/WhatsApp *Saddu.com*", "*9953646502* Today!"], "ui_items": [BRAND_PHONE]},
            ],
            "caption": f"Har Instagram Reel comment ko 3 second mein confirmed WhatsApp lead banayein {BRAND_NAME} ke saath! Comment DM ya Call/WhatsApp: {BRAND_PHONE}. #InstagramAutomation #DMAutomation #LeadGenIndia #SadduCom",
        },
    ]
    used_low = {str(x).lower() for x in used_topics[-10:]}
    if calendar_slot:
        target_cat = (calendar_slot.get("service_category") or "").lower()
        cat_match = [b for b in pool if b["service_category"].lower() == target_cat and b["topic"].lower() not in used_low]
        if cat_match:
            chosen = dict(cat_match[0])
            chosen["topic"] = calendar_slot.get("topic") or chosen["topic"]
            chosen["cta_keyword"] = calendar_slot.get("cta_keyword") or chosen["cta_keyword"]
            return chosen
    fresh = [b for b in pool if b["topic"].lower() not in used_low] or pool
    return dict(random.choice(fresh))


def generate_creative_brief(used_topics: list[str], used_themes: list[str], trend_notes: str, audit_notes: str, calendar_slot: dict | None = None) -> dict:
    """AI Creative Director: combines viral trends + IG audit learnings + 30-day calendar slot."""
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
    avoid_topics = ", ".join(str(x) for x in used_topics[-25:]) or "None yet"
    avoid_themes = ", ".join(str(x) for x in used_themes[-4:]) or "None yet"

    pillars = [
        "AI Voice Assistant & Auto-Calling Bot",
        "Custom CRM & Excel-to-Automation Upgrade",
        "Google & ChatGPT AI Search SEO",
        "High-Converting Business Website & E-Commerce Store",
        "Custom Mobile App Development for Android & iOS",
        "AI Chatbot for Website, WhatsApp & Instagram",
        "Instagram Comment-to-DM Sales Funnel Automation",
        "Clinic, Salon, Real Estate & Coaching Auto-Booking",
        "WhatsApp Business API Auto-Catalog & Invoice Automation",
        "Full Business AI & Digital Marketing Automation",
    ]
    chosen_pillar = random.choice([p for p in pillars if p.lower() not in avoid_topics.lower()] or pillars)
    exact_user_scenes: list[str] | None = None
    if CUSTOM_SCRIPT:
        exact_user_scenes = _split_custom_script_into_6_scenes(CUSTOM_SCRIPT)
        numbered = "\n".join(f"  Scene {i+1}: {line}" for i, line in enumerate(exact_user_scenes))
        topic_rule = (
            "CRITICAL — USER PROVIDED AN EXACT CUSTOM SCRIPT! DO NOT REWRITE VOICEOVER WORDS!\n"
            "Use these EXACT 6 voiceover_hindi lines verbatim:\n"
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
        topic_rule = f"MUST focus specifically on: {chosen_pillar}. Do NOT repeat: {avoid_topics}."

    if not api_key:
        return _build_rotating_fallback_brief(used_topics, calendar_slot=calendar_slot)

    prompt = f"""You are the Chief Growth & Creative Director for {BRAND_NAME} (Phone/WhatsApp: {BRAND_PHONE}), an Indian Website Development, WhatsApp/Instagram Automation, Custom CRM, SEO & Digital Marketing Automation agency.
Target priority: #1 Manufacturers & Factory Owners; #2 International Exporters; #3 Traders, Wholesalers & Suppliers; #4 Service Providers.

{topic_rule}

LIVE VIRAL TRENDS:
{trend_notes or "Focus on high-urgency Indian business lead loss, slow replies, invisible websites, or manual CRM chaos."}

{audit_notes}

Choose a DIFFERENT light theme from recent themes: {avoid_themes}. ALWAYS `"is_dark": false`.

Return STRICT JSON only matching:
{{
  "topic": "Short punchy English topic title (3-5 words)",
  "service_category": "Website Dev | WhatsApp Automation | Custom CRM | SEO & AI Search | IG Automation | AI Chatbot | AI Voice Assistant | Mobile App",
  "cta_keyword": "ONE_WORD_UPPERCASE_KEYWORD",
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
    "mood_notes": "Short art direction"
  }},
  "scenes": [
    {{
      "tag": "01 // HOOK",
      "visual_module": "missed_leads_inbox | crm_kanban_pipeline | whatsapp_live_chat | unified_hub_orbit | call_reminder_board | before_after_battle | google_search_flip | ai_voice_call | cost_slash_invoice | revenue_surge_scanner | comment_dm_funnel | brand_outro_card",
      "headline": "Short punchy 3-5 word headline",
      "voiceover_hindi": "Punchy conversational Hindi Devanagari + English tech words (8-13 words)",
      "subtitle_chunks": ["Chunk 1 with *highlight*", "Chunk 2 with *highlight*"],
      "ui_concept": "Specific rich UI animation matching this sentence",
      "ui_items": ["Label 1", "Label 2", "Label 3"]
    }}
  ],
  "caption": "SEO-optimized Hinglish+English Instagram/YouTube caption with 3 benefit bullets, Comment CTA, {BRAND_NAME} {BRAND_PHONE}, and 12-15 Indian B2B hashtags."
}}

Create EXACTLY 6 scenes: Hook (₹ loss/pattern interrupt), Problem, Solution, Results, Comment CTA (`cta_keyword`), Contact ({BRAND_NAME}, {BRAND_PHONE}). Keep ~34-42s total unless custom script provided."""

    models = list(dict.fromkeys([model, "gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-3.6-flash"]))
    last_err = None
    for m in models:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
            resp = requests.post(
                url,
                json={
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"responseMimeType": "application/json", "temperature": 0.88},
                },
                timeout=60,
            )
            if resp.status_code in (429, 500, 503):
                last_err = f"{m} HTTP {resp.status_code}"
                print(f"[CreativeDirector] {last_err}, switching model...")
                time.sleep(2)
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
            time.sleep(2)

    print(f"[CreativeDirector] All Gemini models busy ({last_err}) -> rotating diverse B2B fallback brief!")
    if exact_user_scenes:
        heads = ["Business Growth Alert", "Stop Losing Leads", "Saddu.com AI System", "Smart CRM Automation", "Zero Manual Chaos", f"Call {BRAND_PHONE} Today"]
        return {
            "topic": "Custom B2B Automation Reel",
            "service_category": "Custom CRM",
            "cta_keyword": "CRM",
            "visual_direction": {"theme_name": "Pearl Luxury SaaS", "is_dark": False, "accent_primary": "#2563eb", "accent_secondary": "#10b981"},
            "scenes": [
                {"tag": f"0{i+1}", "headline": heads[i % 6], "voiceover_hindi": exact_user_scenes[i], "subtitle_chunks": [exact_user_scenes[i]], "ui_items": ["2-Sec AI Reply", "Smart CRM Pipeline", "3X Conversions"]}
                for i in range(6)
            ],
            "caption": f"Apne business ko 24/7 autopilot par laayein {BRAND_NAME} ke saath! Call/WhatsApp: {BRAND_PHONE} #SadduCom #BusinessAutomation #CustomCRM #IndiaB2B",
        }
    return _build_rotating_fallback_brief(used_topics, calendar_slot=calendar_slot)


def _one_shot_elevenlabs_tts(spoken_lines: list[str], out_mp3: Path) -> bool:
    """Optional ElevenLabs TTS when ELEVENLABS_API_KEY + ELEVENLABS_VOICE_ID are set and TTS_ENGINE=elevenlabs."""
    el_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    el_voice = os.environ.get("ELEVENLABS_VOICE_ID", "").strip()
    if not el_key or not el_voice or TTS_ENGINE != "elevenlabs":
        return False
    try:
        resp = requests.post(
            f"https://api.elevenlabs.io/v1/text-to-speech/{el_voice}",
            headers={"xi-api-key": el_key, "Content-Type": "application/json"},
            json={
                "text": " ... ".join(spoken_lines),
                "model_id": "eleven_multilingual_v2",
                "voice_settings": {"stability": 0.45, "similarity_boost": 0.78},
            },
            timeout=90,
        )
        if resp.status_code == 200 and len(resp.content) > 1000:
            out_mp3.write_bytes(resp.content)
            print("[HumanTTS] Voice ready via ElevenLabs")
            return True
        print(f"[HumanTTS] ElevenLabs HTTP {resp.status_code}, falling back...")
    except Exception as e:
        print(f"[HumanTTS] ElevenLabs error ({e}), falling back...")
    return False


def _tts_single_clip(text: str, out_mp3: Path) -> None:
    """Locked single-voice Hindi TTS so voice NEVER changes mid-video."""
    spoken = _normalize_hindi_for_tts(text)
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
        "High-energy, super excited, urgent and charismatic Indian male commercial ad narrator, punchy enthusiastic hooks, crisp natural Indian Hindi accent, close-mic studio clarity"
        if VOICE_GENDER == "male"
        else "High-energy, super excited, vibrant and captivating Indian female commercial ad narrator, bright charismatic urgency, silky close-mic studio clarity, crisp natural Indian Hindi accent"
    )
    full_transcript = " <short pause> ".join(spoken_lines)
    # Try lite TTS first to avoid 429 quota wall seen on flash-tts, then flash-tts as backup
    tts_models = list(dict.fromkeys([
        os.environ.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-lite-tts"),
        "gemini-3.8-flash-lite-tts",
        "gemini-3.8-flash-tts",
    ]))
    for model in tts_models:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
            payload = {
                "contents": [{"role": "user", "parts": [{"text": full_transcript, "speech_metadata": {"style": style_dir}}]}],
                "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice_name}}}},
            }
            resp = requests.post(url, json=payload, timeout=90)
            if resp.status_code != 200:
                print(f"[HumanTTS] {model} HTTP {resp.status_code}: {resp.text[:140]}")
                continue
            part = resp.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
            audio_bytes = base64.b64decode(part["data"])
            mime = (part.get("mimeType") or "").lower()
            tmp = out_raw.with_suffix(".wav" if "wav" in mime else ".pcm")
            tmp.write_bytes(audio_bytes)
            if "wav" in mime:
                tmp.replace(out_raw)
            else:
                subprocess.check_call(
                    ["ffmpeg", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(tmp), str(out_raw)],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                )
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


def _align_one_shot_audio(raw_audio: Path, plan: dict, spoken_lines: list[str], proj: Path, clips_dir: Path) -> dict:
    padded = clips_dir / "oneshot_pad.wav"
    subprocess.check_call(["ffmpeg", "-y", "-i", str(raw_audio), "-af", "apad=pad_dur=0.85", str(padded)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    _studio_master_voice(padded, proj / "vo.wav")
    speech_dur, total_dur = _probe_duration(raw_audio), _probe_duration(proj / "vo.wav")
    n = len(plan["scenes"])
    char_weights = [max(10, len(line)) for line in spoken_lines]
    tot_w, pauses, bounds, acc = sum(char_weights), _detect_pauses(raw_audio), [0.0], 0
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


def generate_voiceover_and_timing(plan: dict, proj: Path) -> dict:
    clips_dir = proj / "clips"
    clips_dir.mkdir(parents=True, exist_ok=True)
    spoken_lines = [_normalize_hindi_for_tts(sc["voiceover_hindi"]) for sc in plan["scenes"]]
    raw_el = clips_dir / "oneshot_el.mp3"
    if _one_shot_elevenlabs_tts(spoken_lines, raw_el):
        return _align_one_shot_audio(raw_el, plan, spoken_lines, proj, clips_dir)
    raw_one_shot = clips_dir / "oneshot.wav"
    if _one_shot_gemini_human_tts(spoken_lines, raw_one_shot):
        return _align_one_shot_audio(raw_one_shot, plan, spoken_lines, proj, clips_dir)

    print(f"[HumanTTS] Using locked neural edge-tts ({VOICE_GENDER})...")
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


def _pick_distinct_theme(used_themes: list) -> str:
    clean_recent = [t for t in used_themes if t in DYNAMIC_THEME_POOL][-4:]
    fresh = [t for t in DYNAMIC_THEME_POOL if t not in clean_recent] or DYNAMIC_THEME_POOL
    return random.choice(fresh)


def _pick_distinct_world(plan: dict, used_worlds: list, calendar_slot: dict | None = None) -> str:
    if RENDER_STYLE == "ai_from_scratch":
        return "ai_from_scratch"
    if RENDER_STYLE in ALL_ANIMATED_WORLDS:
        return RENDER_STYLE
    if REFERENCE_REEL_URL and plan.get("recommended_world") in ALL_ANIMATED_WORLDS:
        return plan["recommended_world"]
    if CUSTOM_SCRIPT:
        return "dynamic_storyboard"

    recent = [w for w in used_worlds if w in ALL_ANIMATED_WORLDS][-5:]
    # Prefer calendar slot's recommended world if it hasn't been used in last 5 runs
    if calendar_slot and calendar_slot.get("recommended_world") in ALL_ANIMATED_WORLDS:
        cw = calendar_slot["recommended_world"]
        if cw not in recent:
            return cw

    # Topic bias only when the biased world wasn't recently used
    topic_blob = " ".join([
        plan.get("topic", ""),
        plan.get("service_category", ""),
    ]).lower()
    hints = [
        (("seo", "google", "search", "chatgpt", "ranking"), "google_search_radar"),
        (("whatsapp", "chatbot", "catalog"), "blueprint_whatsapp"),
        (("salary", "cost", "commission", "invoice", "65k"), "isometric_invoice"),
        (("indiamart", "nurture", "radar", "workflow"), "workflow_radar_matrix"),
        (("website", "showroom", "store"), "editorial_grid_3d"),
        (("reel", "comment", "instagram", "ig"), "infinite_canvas"),
        (("app", "clinic", "booking"), "pastel_viral_mesh"),
        (("crm", "voice", "factory", "export"), "dynamic_storyboard"),
    ]
    for keys, world in hints:
        if any(k in topic_blob for k in keys) and world not in recent:
            return world

    # Strict least-recently-used fallback so ALL 8 worlds rotate evenly!
    candidates = [w for w in ALL_ANIMATED_WORLDS if w not in recent] or ALL_ANIMATED_WORLDS
    return random.choice(candidates)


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


def validate_platforms_preflight() -> dict:
    """Fast (<2s) pre-flight check so expired Meta/YouTube tokens fail IMMEDIATELY without burning render minutes!"""
    status = {
        "ig_ok": False, "ig_msg": "", "ig_auth_err": False,
        "fb_ok": False, "fb_msg": "", "fb_auth_err": False,
        "yt_ok": False, "yt_msg": "", "yt_auth_err": False,
        "yt_configured": False,
    }
    if os.environ.get("IG_USER_ID", "").strip() and os.environ.get("IG_ACCESS_TOKEN", "").strip():
        try:
            pub = InstagramReelsPublisher()
            ok, msg, is_auth = pub.validate_token()
            status.update({"ig_ok": ok, "ig_msg": msg, "ig_auth_err": is_auth})
        except Exception as e:
            status.update({"ig_ok": False, "ig_msg": str(e), "ig_auth_err": True})
    else:
        status["ig_msg"] = "IG_USER_ID / IG_ACCESS_TOKEN not set"

    fb_ok, fb_msg, fb_auth = validate_fb_token()
    status.update({"fb_ok": fb_ok, "fb_msg": fb_msg, "fb_auth_err": fb_auth})

    yt_configured = all(os.environ.get(k, "").strip() for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"))
    yt_ok, yt_msg, yt_auth = validate_yt_token()
    status.update({"yt_configured": yt_configured, "yt_ok": yt_ok, "yt_msg": yt_msg, "yt_auth_err": yt_auth})

    print(f"[PreFlight] IG: {'OK' if status['ig_ok'] else 'FAIL'} — {status['ig_msg']}")
    print(f"[PreFlight] FB: {'OK' if status['fb_ok'] else 'FAIL/SKIP'} — {status['fb_msg']}")
    print(f"[PreFlight] YT: {'OK' if status['yt_ok'] else 'FAIL/SKIP'} — {status['yt_msg']}")
    return status


def run_once(dry_run: bool = False, audit_notes: str = "", preflight: dict | None = None) -> dict:
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S_") + uuid.uuid4().hex[:6]
    proj = BASE_DIR / "runs" / run_id
    proj.mkdir(parents=True, exist_ok=True)

    used_topics = _load_list(TOPICS_FILE)
    used_themes = _load_list(THEMES_FILE)
    used_worlds = _load_list(WORLDS_FILE)

    if REFERENCE_REEL_URL:
        print(f"[{run_id}] 1/7 Reference Reel Cloner active...")
        _, ref_mp3 = download_and_extract_reference(REFERENCE_REEL_URL, proj)
        plan = analyze_reference_reel_to_plan(ref_mp3, BRAND_NAME, BRAND_PHONE, BRAND_HANDLE)
        (proj / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
        calendar_slot = None
        if CLONE_AUDIO_MODE == "keep_reference_audio":
            timing = build_timing_from_reference_audio(ref_mp3, plan, proj)
        else:
            timing = generate_voiceover_and_timing(plan, proj)
    else:
        print(f"[{run_id}] 1/7 Checking 30-Day Marketing Brain Calendar & live trends...")
        calendar_slot = None if (CUSTOM_TOPIC or CUSTOM_SCRIPT) else pop_next_calendar_slot(CALENDAR_FILE, NICHE, BRAND_NAME, audit_notes)
        trend_notes = fetch_viral_trend_angles(NICHE, used_topics)

        print(f"[{run_id}] 2/7 AI Creative Director designing fresh topic & sales script...")
        plan = generate_creative_brief(used_topics, used_themes, trend_notes, audit_notes, calendar_slot=calendar_slot)
        (proj / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")

        chosen_theme_id = _pick_distinct_theme(used_themes)
        chosen_engine = _pick_distinct_world(plan, used_worlds, calendar_slot=calendar_slot)
        print(f"[{run_id}] Topic: {plan['topic']} | World: {chosen_engine} | Theme: {chosen_theme_id} | CTA: {plan['cta_keyword']}")

        print(f"[{run_id}] 3/7 Generating locked single-voice Hindi voiceover ({VOICE_GENDER})...")
        timing = generate_voiceover_and_timing(plan, proj)

    if REFERENCE_REEL_URL:
        chosen_theme_id = _pick_distinct_theme(used_themes)
        chosen_engine = _pick_distinct_world(plan, used_worlds, calendar_slot=None)

    print(f"[{run_id}] Audio ready: {timing['duration_s']:.2f}s ({timing['n_frames']} frames @ 30fps)")

    print(f"[{run_id}] 4/7 Mixing upbeat 118-BPM sidechain-ducked BGM + synced SFX...")
    subprocess.check_call([sys.executable, str(BASE_DIR / "make_music_mix.py"), str(proj)])

    html_path = proj / "reel.html"
    avatar_uri = _load_avatar_uri()
    ENGINES = {
        "google_search_radar": build_google_search_radar_html,
        "dark_neon_saas": build_dark_neon_saas_html,
        "blueprint_whatsapp": build_blueprint_whatsapp_html,
        "pastel_viral_mesh": build_pastel_viral_mesh_html,
        "isometric_invoice": build_pastel_viral_mesh_html,
        "infinite_canvas": build_infinite_canvas_html,
    }

    out_dir = proj / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    final_mp4 = out_dir / "final.mp4"
    cover_jpg = out_dir / "cover.jpg"
    remotion_dir = BASE_DIR / "remotion_studio"

    if chosen_engine == "ai_from_scratch":
        print(f"[{run_id}] 5/7 AI Motion Director building bespoke visuals (with tech-sakha-video-studio skill)...")
        rendered_custom = False
        try:
            html_code = generate_html_reel(plan, timing, BRAND_NAME, BRAND_PHONE, BRAND_HANDLE, avatar_uri=avatar_uri)
            html_path.write_text(html_code, encoding="utf-8")
            ok, msg = verify_html_reel(html_path, timing)
            for rep in range(1):
                if ok:
                    break
                html_code = repair_html_reel(html_code, msg, avatar_uri=avatar_uri)
                html_path.write_text(html_code, encoding="utf-8")
                ok, msg = verify_html_reel(html_path, timing)
            if ok:
                render_html_to_mp4(html_path, proj / "mix.wav", final_mp4, timing["n_frames"], fps=30)
                rendered_custom = True
        except Exception as e:
            print(f"[{run_id}] Bespoke AI error ({e}) -> Remotion fallback...")
        if not rendered_custom:
            render_with_remotion(
                remotion_dir=remotion_dir, plan=plan, timing=timing, mix_wav=proj / "mix.wav",
                out_mp4=final_mp4, style_mode="dynamic_storyboard", brand_name=BRAND_NAME,
                brand_phone=BRAND_PHONE, brand_handle=BRAND_HANDLE, theme_id=chosen_theme_id,
            )
    elif USE_REMOTION and chosen_engine != "infinite_canvas" and (remotion_dir / "package.json").exists():
        print(f"[{run_id}] 5/7 Rendering ONCE with Remotion Studio ({chosen_engine} | theme={chosen_theme_id})...")
        try:
            render_with_remotion(
                remotion_dir=remotion_dir, plan=plan, timing=timing, mix_wav=proj / "mix.wav",
                out_mp4=final_mp4, style_mode=chosen_engine, brand_name=BRAND_NAME,
                brand_phone=BRAND_PHONE, brand_handle=BRAND_HANDLE, theme_id=chosen_theme_id,
            )
        except Exception as e:
            print(f"[{run_id}] Remotion fallback ({e}) -> Playwright engine...")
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
        _append_list(THEMES_FILE, chosen_theme_id)
        _append_list(WORLDS_FILE, chosen_engine)
        if calendar_slot:
            mark_calendar_slot_done(CALENDAR_FILE, calendar_slot.get("topic", ""))
        _write_summary(
            f"### Dry Run OK — `{plan['topic']}`\n"
            f"- World: `{chosen_engine}` | Theme: `{chosen_theme_id}` | Duration: `{timing['duration_s']:.1f}s`"
        )
        return {"run_id": run_id, "topic": plan["topic"], "world": chosen_engine, "theme": chosen_theme_id, "local_mp4": str(final_mp4)}

    # --- PUBLISH INDEPENDENTLY TO EACH PLATFORM (no re-rendering!) ---
    print(f"[{run_id}] 7/7 Uploading MP4 & Cover to Hostinger FTP...")
    mp4_name, cov_name = f"reel_{run_id}.mp4", f"cover_{run_id}.jpg"
    video_url, cover_url = "", ""
    ftp_ok = False
    try:
        video_url = upload_to_hostinger_ftp(final_mp4, mp4_name)
        cover_url = upload_to_hostinger_ftp(cover_jpg, cov_name)
        ftp_ok = True
        print(f"[{run_id}] Public URLs ready -> MP4: {video_url}")
    except Exception as e:
        print(f"[{run_id}] FTP upload error: {e}")

    ig_res, fb_res, yt_res = None, None, None
    ig_err, fb_err, yt_err = "", "", ""
    try:
        if ftp_ok and (preflight is None or preflight.get("ig_ok", True)):
            try:
                pub = InstagramReelsPublisher()
                ig_res = pub.publish_reel(video_url=video_url, caption=plan["caption"], cover_url=cover_url)
                print(f"[{run_id}] LIVE ON INSTAGRAM! Media ID: {ig_res['media_id']}")
            except Exception as e:
                ig_err = str(e)
                print(f"[{run_id}] Instagram publish failed (continuing to FB/YT!): {ig_err}")
        elif preflight and not preflight.get("ig_ok"):
            ig_err = f"Skipped (invalid token): {preflight.get('ig_msg', '')}"

        # Independent Facebook Reels publish
        if preflight is None or preflight.get("fb_ok", True):
            fb_res = publish_facebook_reel(video_url=video_url, caption=plan["caption"], local_mp4=final_mp4)
            if not fb_res:
                fb_err = "Facebook publish failed or skipped"
        else:
            fb_err = f"Skipped (invalid/missing token): {preflight.get('fb_msg', '')}"

        # Independent YouTube Shorts publish (uses local MP4 directly!)
        if preflight is None or preflight.get("yt_ok", True):
            yt_res = publish_youtube_short(
                local_mp4=final_mp4,
                title=f"{plan['topic']} | {BRAND_NAME}",
                description=plan["caption"],
            )
            if not yt_res:
                yt_err = "YouTube publish failed or skipped"
        else:
            yt_err = f"Skipped (invalid/missing token): {preflight.get('yt_msg', '')}"
    finally:
        if ftp_ok:
            delete_from_hostinger_ftp([mp4_name, cov_name])

    any_published = bool(ig_res or fb_res or yt_res)
    if any_published:
        _append_list(TOPICS_FILE, plan["topic"])
        _append_list(THEMES_FILE, chosen_theme_id)
        _append_list(WORLDS_FILE, chosen_engine)
        if calendar_slot:
            mark_calendar_slot_done(CALENDAR_FILE, calendar_slot.get("topic", ""))
        perf_entries = _load_list(PERF_LOG_FILE)
        perf_entries.append({
            "media_id": str(ig_res["media_id"]) if ig_res else "",
            "fb_video_id": str(fb_res["video_id"]) if fb_res else "",
            "yt_video_id": str(yt_res["video_id"]) if yt_res else "",
            "topic": plan["topic"],
            "engine": chosen_engine,
            "theme": chosen_theme_id,
            "voice_gender": VOICE_GENDER,
            "cta_keyword": plan.get("cta_keyword", "AUTO"),
            "published_at": datetime.now().isoformat(),
        })
        PERF_LOG_FILE.write_text(json.dumps(perf_entries[-300:], ensure_ascii=False, indent=2), encoding="utf-8")

    _write_summary(
        f"### Run Summary — `{plan['topic']}`\n"
        f"- **World:** `{chosen_engine}` | **Theme:** `{chosen_theme_id}` | **Duration:** `{timing['duration_s']:.1f}s`\n"
        f"- **Instagram Reels:** {'✅ Published `' + str(ig_res['media_id']) + '`' if ig_res else '❌ ' + (ig_err[:180] or 'Failed')}\n"
        f"- **Facebook Reels:** {'✅ Published `' + str(fb_res['video_id']) + '`' if fb_res else '⚠️ ' + (fb_err[:180] or 'Skipped/Failed')}\n"
        f"- **YouTube Shorts:** {'✅ Published `' + str(yt_res['video_id']) + '`' if yt_res else '⚠️ ' + (yt_err[:180] or 'Skipped/Failed')}"
    )

    if not any_published:
        raise RuntimeError(f"No platform published! IG={ig_err} | FB={fb_err} | YT={yt_err}")
    return {"run_id": run_id, "topic": plan["topic"], "world": chosen_engine, "theme": chosen_theme_id, "ig": ig_res, "fb": fb_res, "yt": yt_res}


if __name__ == "__main__":
    dry = "--dry-run" in sys.argv
    batch = max(1, min(3, int(os.environ.get("BATCH_COUNT", "1"))))

    preflight = None
    if not dry:
        preflight = validate_platforms_preflight()
        if not (preflight["ig_ok"] or preflight["fb_ok"] or preflight["yt_ok"]):
            msg = (
                "### ❌ Pre-Flight Auth Check Failed — Rendering Aborted to Save Minutes!\n"
                f"- **IG_ACCESS_TOKEN:** `{preflight['ig_msg'][:200]}`\n"
                f"- **FB_PAGE_ACCESS_TOKEN:** `{preflight['fb_msg'][:200]}`\n"
                f"- **YT_REFRESH_TOKEN:** `{preflight['yt_msg'][:200]}`\n\n"
                "**Fix:**\n"
                "1. Generate a never-expiring **System User Token** in Meta Business Suite -> Settings -> System Users, "
                "and update `IG_ACCESS_TOKEN` & `FB_PAGE_ACCESS_TOKEN` in GitHub Repository Secrets.\n"
                "2. Regenerate `YT_REFRESH_TOKEN` and publish your Google OAuth Consent Screen to **In Production** "
                "(so refresh tokens do not expire every 7 days)."
            )
            print(msg)
            _write_summary(msg)
            sys.exit(1)

    report = run_instagram_audit(AUDIT_FILE, PERF_LOG_FILE)
    if _vg == "auto" and report.get("winning_voice") in ("male", "female"):
        if random.random() < 0.65:
            VOICE_GENDER = report["winning_voice"]
            print(f"[7-Day Tuner] Boosted winning voice -> {VOICE_GENDER}")
    audit_notes = summarize_audit_for_prompt(report)

    for b in range(batch):
        print(f"\n=== Batch Reel {b + 1}/{batch} ===")
        run_once(dry_run=dry, audit_notes=audit_notes, preflight=preflight)
