"""Saddu.com 30-Day Autonomous Marketing Brain & Viral Content Calendar (100% Free on GEMINI_API_KEY):
- Uses Gemini + Google Search Grounding to analyze Indian B2B competitor content gaps & viral hooks
- Generates a structured 30-slot strategic calendar (content_calendar_30d.json) mixing all 8 Saddu.com services,
  proven viral hook formulas, and all 6 Remotion Viral Worlds so the feed looks like a cohesive agency strategy
- Pops the next planned slot on each run and auto-replenishes when empty (zero paid Apify / scrapers needed)."""
import os
import json
import time
from pathlib import Path
from datetime import datetime
import requests

HOOK_FORMULAS = [
    "Shock Stat / Revenue Leak (e.g. '70% leads slow reply se competitor le jata hai')",
    "Direct Challenge / Pattern Interrupt (e.g. 'Apna business Google par search karke dekha?')",
    "3 Costly Mistakes (e.g. 'Ye 3 galtiyan aapki website sales kill kar rahi hain')",
    "Before vs After Transformation (Manual Excel chaos vs 24/7 AI CRM)",
    "Hidden Cost / Invoice Shock (₹65,000/mo manual staff vs 24/7 AI automation)",
    "Live Product Demo Hook (2-second WhatsApp / AI Voice Assistant live booking)",
    "Contrarian Myth-Buster (Sirf website banana kaafi nahi, AI Search & SEO chahiye)",
]

def get_indian_season_context() -> str:
    now = datetime.now()
    m = now.month
    seasons = {
        12: "December — Year-End Mega Sales, Peak Indian Wedding Season, Christmas & New Year 2027 Business Planning",
        1: "January — New Year Business Launch, Fresh Annual Targets & Winter Travel/Fitness Boom",
        2: "February — Wedding Season, Valentine Offers & Coaching/School Admission Prep",
        3: "March — Financial Year-End Closing, Tax/B2B Deals & Summer Season Prep",
        4: "April — New Financial Year Launches, Summer Offers & Coaching Admissions",
        5: "May — Peak Summer E-Commerce, Travel Bookings & Home Services Demand",
        6: "June — Monsoon Prep, Mid-Year Sales & EdTech Admissions",
        7: "July — Monsoon Offers, Clinic/Healthcare Demand & B2B Lead Gen",
        8: "August — Independence Day & Rakhi Festive Sales Kickoff",
        9: "September — Navratri & Pre-Diwali E-Commerce/Retail Prep",
        10: "October — Peak Diwali & Navratri Festive Buying Rush",
        11: "November — Post-Diwali & Peak Indian Wedding Season",
    }
    return f"Today: {now.strftime('%B %d, %Y')} | Active Indian Season: {seasons.get(m, 'Peak Business Growth Season')}"

INDUSTRIES = [
    "Dental & Medical Clinics", "Real Estate & Property Dealers", "Cafes & Restaurants",
    "Salons, Spas & Bridal Studios", "Coaching & EdTech Institutes", "E-Commerce & D2C Clothing Brands",
    "B2B Manufacturers & Wholesalers", "Jewellery & Wedding Showrooms", "Gyms & Fitness Studios",
    "Travel & Hotel Agencies", "Interior Designers & Architects", "Local Retail & Service Shops",
]

WORLDS = [
    "pastel_viral_mesh",
    "dark_neon_saas",
    "blueprint_whatsapp",
    "google_search_radar",
    "isometric_invoice",
    "infinite_canvas",
]


def _generate_30_slot_calendar(niche: str, brand_name: str, audit_notes: str = "") -> list[dict]:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return []
    model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")

    prompt = f"""You are the Chief Content Strategist for {brand_name} (Indian agency for: {niche}).
Current Season Context: {get_indian_season_context()}\nRotate across ALL 12 distinct Indian industries: {json.dumps(INDUSTRIES)}\nCreate a high-converting, SEASON-AWARE **30-Reel Strategic Content Calendar** (each Reel MUST target a DIFFERENT industry & fresh seasonal client need — NEVER repeat generic wording or the same "70% leads lost" stat!) designed to maximize inbound calls, WhatsApp inquiries, saves, and shares from Indian business owners (clinics, salons, real estate, cafes, D2C, coaching, factories, service businesses).

{audit_notes}

Rotate cleanly across ALL 8 services (Website Dev, Custom CRM, WhatsApp Automation, Instagram Automation, AI Chatbots, AI Voice Assistants, Google/AI SEO, Mobile Apps), these 7 proven hook formulas:
{json.dumps(HOOK_FORMULAS, ensure_ascii=False)}
and these 6 visual worlds:
{json.dumps(WORLDS)}

Return STRICT JSON array of EXACTLY 30 objects (no markdown fences), each with:
[
  {{
    "day": 1,
    "topic": "Short punchy unique topic (3-6 words)",
    "target_industry": "Specific Indian industry from the 12-industry list",
    "service_category": "Website Dev | Custom CRM | WhatsApp Automation | IG Automation | AI Chatbot | AI Voice Assistant | SEO & AI Search | Mobile App",
    "hook_formula": "Exact hook formula name",
    "hook_angle": "1-sentence Hindi/Hinglish scroll-stopping opening angle",
    "recommended_world": "one of the 6 visual worlds (never repeat same world back-to-back)",
    "cta_keyword": "ONE_WORD_UPPERCASE (e.g. AUTO, AUDIT, CRM, WEBSITE, VOICE, APP, SEO)",
    "status": "pending"
  }}
]"""

    for attempt in range(3):
        for m in [model, "gemini-3.6-flash", "gemini-3.5-flash"]:
            try:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
                resp = requests.post(
                    url,
                    json={
                        "contents": [{"parts": [{"text": prompt}]}],
                        "generationConfig": {"responseMimeType": "application/json", "temperature": 0.85},
                    },
                    timeout=90,
                )
                if resp.status_code in (429, 500, 503):
                    time.sleep(4 * (attempt + 1))
                    continue
                resp.raise_for_status()
                items = json.loads(resp.json()["candidates"][0]["content"]["parts"][0]["text"])
                if isinstance(items, list) and len(items) >= 5:
                    print(f"[MarketingBrain] Generated fresh {len(items)}-Reel Strategic Content Calendar!")
                    return items
            except Exception as e:
                print(f"[MarketingBrain] Calendar gen retry ({m}: {e})")
                time.sleep(3)
    return []


def pop_next_calendar_slot(calendar_path: Path, niche: str, brand_name: str, audit_notes: str = "") -> dict | None:
    """Returns the next 'pending' strategic Reel slot from content_calendar_30d.json,
    auto-generating a fresh 30-Reel calendar whenever all slots are completed."""
    calendar = []
    if calendar_path.exists():
        try:
            calendar = json.loads(calendar_path.read_text(encoding="utf-8"))
        except Exception:
            calendar = []

    pending = [slot for slot in calendar if slot.get("status", "pending") == "pending"]
    if not pending:
        print("[MarketingBrain] Building new 30-Reel Strategic Content Calendar...")
        calendar = _generate_30_slot_calendar(niche, brand_name, audit_notes)
        if calendar:
            calendar_path.write_text(json.dumps(calendar, ensure_ascii=False, indent=2), encoding="utf-8")
            pending = calendar

    if not pending:
        return None
    slot = pending[0]
    print(f"[MarketingBrain] Calendar Day {slot.get('day')}: {slot.get('topic')} ({slot.get('hook_formula')}) -> World: {slot.get('recommended_world')}")
    return slot


def mark_calendar_slot_done(calendar_path: Path, topic: str) -> None:
    if not calendar_path.exists():
        return
    try:
        calendar = json.loads(calendar_path.read_text(encoding="utf-8"))
        for slot in calendar:
            if slot.get("status", "pending") == "pending" and slot.get("topic") == topic:
                slot["status"] = "completed"
                slot["completed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                break
        calendar_path.write_text(json.dumps(calendar, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:
        pass
