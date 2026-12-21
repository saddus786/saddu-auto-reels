"""Saddu.com 30-Day Autonomous Marketing Brain & Viral Content Calendar (100% Free on GEMINI_API_KEY):
- Uses Gemini to generate a structured 30-slot strategic calendar mixing all 8 Saddu.com services,
  proven viral hook formulas, and ALL 8 Remotion/Playwright Visual Worlds
- Includes a bulletproof built-in 30-slot fallback calendar so even during Gemini 429 spikes
  the feed NEVER repeats the same topic or same video style!"""
import os
import json
import time
from pathlib import Path
from datetime import datetime
import requests
from trend_hunter import get_current_seasonal_context

HOOK_FORMULAS = [
    "Shock Stat / Revenue Leak (e.g. '70% leads slow reply se competitor le jata hai')",
    "Direct Challenge / Pattern Interrupt (e.g. 'Apna business Google par search karke dekha?')",
    "3 Costly Mistakes (e.g. 'Ye 3 galtiyan aapki website sales kill kar rahi hain')",
    "Before vs After Transformation (Manual Excel chaos vs 24/7 AI CRM)",
    "Hidden Cost / Invoice Shock (₹65,000/mo manual staff vs 24/7 AI automation)",
    "Live Product Demo Hook (2-second WhatsApp / AI Voice Assistant live booking)",
    "Contrarian Myth-Buster (Sirf website banana kaafi nahi, AI Search & SEO chahiye)",
]

WORLDS = [
    "dynamic_storyboard",
    "pastel_viral_mesh",
    "blueprint_whatsapp",
    "google_search_radar",
    "isometric_invoice",
    "workflow_radar_matrix",
    "editorial_grid_3d",
    "infinite_canvas",
]

# Built-in 30-Reel B2B fallback calendar (rotates ALL 8 services, ALL 8 worlds, zero back-to-back repeats)
DEFAULT_30_DAY_CALENDAR = [
    {"day": 1, "topic": "Factory Leads Lost To Delay", "service_category": "Custom CRM", "hook_formula": HOOK_FORMULAS[0], "hook_angle": "70% factory inquiries slow reply se competitor le jata hai!", "recommended_world": "dynamic_storyboard", "cta_keyword": "CRM", "status": "pending"},
    {"day": 2, "topic": "Google Not Found Factory Fix", "service_category": "SEO & AI Search", "hook_formula": HOOK_FORMULAS[1], "hook_angle": "Apni factory Google aur ChatGPT par search karke dekha?", "recommended_world": "google_search_radar", "cta_keyword": "SEO", "status": "pending"},
    {"day": 3, "topic": "2-Sec Export WhatsApp Reply", "service_category": "WhatsApp Automation", "hook_formula": HOOK_FORMULAS[5], "hook_angle": "Raat 2 baje USA buyer ka WhatsApp aaye to 2 sec mein reply kaun dega?", "recommended_world": "blueprint_whatsapp", "cta_keyword": "AUTO", "status": "pending"},
    {"day": 4, "topic": "Cut 65K Manual Staff Cost", "service_category": "AI Voice Assistant", "hook_formula": HOOK_FORMULAS[4], "hook_angle": "Har mahine ₹65,000 manual staff salary vs ek 24x7 AI Voice Agent!", "recommended_world": "isometric_invoice", "cta_keyword": "VOICE", "status": "pending"},
    {"day": 5, "topic": "B2B Catalog Website Makeover", "service_category": "Website Dev", "hook_formula": HOOK_FORMULAS[2], "hook_angle": "Ye 3 galtiyan aapki B2B website ke bulk orders rok rahi hain!", "recommended_world": "editorial_grid_3d", "cta_keyword": "WEBSITE", "status": "pending"},
    {"day": 6, "topic": "IndiaMART Auto Lead Capture", "service_category": "Custom CRM", "hook_formula": HOOK_FORMULAS[3], "hook_angle": "Excel mein IndiaMART leads gum ho rahi hain? Auto CRM dekho!", "recommended_world": "workflow_radar_matrix", "cta_keyword": "CRM", "status": "pending"},
    {"day": 7, "topic": "Own Brand Dealer Mobile App", "service_category": "Mobile App", "hook_formula": HOOK_FORMULAS[6], "hook_angle": "Dealers ko marketplace se nikal kar apne branded app par laao!", "recommended_world": "pastel_viral_mesh", "cta_keyword": "APP", "status": "pending"},
    {"day": 8, "topic": "Reel Comment To WhatsApp Lead", "service_category": "IG Automation", "hook_formula": HOOK_FORMULAS[5], "hook_angle": "Har Instagram comment 3 second mein confirmed WhatsApp lead!", "recommended_world": "infinite_canvas", "cta_keyword": "DM", "status": "pending"},
    {"day": 9, "topic": "Exporter 24x7 Timezone AI Bot", "service_category": "AI Chatbot", "hook_formula": HOOK_FORMULAS[0], "hook_angle": "International buyers wait nahi karte — 24x7 AI Chatbot lagao!", "recommended_world": "blueprint_whatsapp", "cta_keyword": "EXPORT", "status": "pending"},
    {"day": 10, "topic": "ChatGPT AI Search Ranking Guide", "service_category": "SEO & AI Search", "hook_formula": HOOK_FORMULAS[6], "hook_angle": "Ab buyers sirf Google nahi, ChatGPT par supplier dhoondh rahe hain!", "recommended_world": "google_search_radar", "cta_keyword": "AISEO", "status": "pending"},
    {"day": 11, "topic": "Instant GST Quote Automation", "service_category": "WhatsApp Automation", "hook_formula": HOOK_FORMULAS[3], "hook_angle": "Manual quotation mein 4 ghante vs WhatsApp par 5 second mein PDF!", "recommended_world": "isometric_invoice", "cta_keyword": "QUOTE", "status": "pending"},
    {"day": 12, "topic": "Distributor Follow-Up Radar", "service_category": "Custom CRM", "hook_formula": HOOK_FORMULAS[0], "hook_angle": "Ek missed follow-up = ₹5 Lakh ka bulk order seedha lost!", "recommended_world": "workflow_radar_matrix", "cta_keyword": "SALES", "status": "pending"},
    {"day": 13, "topic": "High-Speed Website Conversion", "service_category": "Website Dev", "hook_formula": HOOK_FORMULAS[2], "hook_angle": "Slow website par 53% buyers 3 second mein back daba dete hain!", "recommended_world": "editorial_grid_3d", "cta_keyword": "SPEED", "status": "pending"},
    {"day": 14, "topic": "Hindi AI Receptionist Demo", "service_category": "AI Voice Assistant", "hook_formula": HOOK_FORMULAS[5], "hook_angle": "Ye AI Voice Bot natural Hindi mein call utha kar booking karta hai!", "recommended_world": "dynamic_storyboard", "cta_keyword": "CALL", "status": "pending"},
    {"day": 15, "topic": "Clinic Auto Booking Funnel", "service_category": "WhatsApp Automation", "hook_formula": HOOK_FORMULAS[3], "hook_angle": "Busy reception se patients lost? WhatsApp auto-booking set karo!", "recommended_world": "pastel_viral_mesh", "cta_keyword": "BOOK", "status": "pending"},
    {"day": 16, "topic": "Zero Commission D2C App", "service_category": "Mobile App", "hook_formula": HOOK_FORMULAS[4], "hook_angle": "Har order pe 25% marketplace commission kyun de rahe ho?", "recommended_world": "isometric_invoice", "cta_keyword": "APP", "status": "pending"},
    {"day": 17, "topic": "IG DM Auto Sales Closer", "service_category": "IG Automation", "hook_formula": HOOK_FORMULAS[1], "hook_angle": "Raat 11 baje comment aaya, subah tak buyer thanda ho gaya!", "recommended_world": "infinite_canvas", "cta_keyword": "REEL", "status": "pending"},
    {"day": 18, "topic": "Real Estate Lead Nurture AI", "service_category": "Custom CRM", "hook_formula": HOOK_FORMULAS[0], "hook_angle": "Ads pe ₹50K kharch par zero site visits? Lead nurture automation dekho!", "recommended_world": "workflow_radar_matrix", "cta_keyword": "LEADS", "status": "pending"},
    {"day": 19, "topic": "Local Maps Top-3 Ranking", "service_category": "SEO & AI Search", "hook_formula": HOOK_FORMULAS[2], "hook_angle": "Aapke city mein competitor #1 par kyun hai? 3 SEO fixes!", "recommended_world": "google_search_radar", "cta_keyword": "RANK", "status": "pending"},
    {"day": 20, "topic": "Wholesale Order Recovery Bot", "service_category": "WhatsApp Automation", "hook_formula": HOOK_FORMULAS[4], "hook_angle": "Abandoned wholesale quotes ko 24 hr auto reminder se recover karo!", "recommended_world": "blueprint_whatsapp", "cta_keyword": "RECOVER", "status": "pending"},
    {"day": 21, "topic": "Packaging & Plastics B2B Web", "service_category": "Website Dev", "hook_formula": HOOK_FORMULAS[6], "hook_angle": "Sirf brochure website nahi, lead-machine B2B catalog website banao!", "recommended_world": "editorial_grid_3d", "cta_keyword": "CATALOG", "status": "pending"},
    {"day": 22, "topic": "Coaching Admission AI Agent", "service_category": "AI Chatbot", "hook_formula": HOOK_FORMULAS[5], "hook_angle": "Student fees, batch timing aur demo link 2 sec mein WhatsApp par!", "recommended_world": "pastel_viral_mesh", "cta_keyword": "DEMO", "status": "pending"},
    {"day": 23, "topic": "Manufacturing Team Task CRM", "service_category": "Custom CRM", "hook_formula": HOOK_FORMULAS[3], "hook_angle": "Sales team ko call reminder nahi? Dashboard pe live track karo!", "recommended_world": "dynamic_storyboard", "cta_keyword": "TEAM", "status": "pending"},
    {"day": 24, "topic": "Export Buyer Follow-Up System", "service_category": "AI Voice Assistant", "hook_formula": HOOK_FORMULAS[1], "hook_angle": "Europe aur Gulf buyers se instant voice & WhatsApp connect!", "recommended_world": "workflow_radar_matrix", "cta_keyword": "GLOBAL", "status": "pending"},
    {"day": 25, "topic": "Salon Repeat Booking Machine", "service_category": "IG Automation", "hook_formula": HOOK_FORMULAS[3], "hook_angle": "Ek baar aaya customer dobara kyun nahi aata? Auto reminder lagao!", "recommended_world": "infinite_canvas", "cta_keyword": "SALON", "status": "pending"},
    {"day": 26, "topic": "Textile Mill Digital Showroom", "service_category": "Website Dev", "hook_formula": HOOK_FORMULAS[6], "hook_angle": "PDF bhejne se order nahi milte — live digital showroom dikhao!", "recommended_world": "editorial_grid_3d", "cta_keyword": "SHOWROOM", "status": "pending"},
    {"day": 27, "topic": "Zero Leakage Payment Links", "service_category": "WhatsApp Automation", "hook_formula": HOOK_FORMULAS[4], "hook_angle": "WhatsApp chat ke andar hi invoice aur payment link bhejo!", "recommended_world": "isometric_invoice", "cta_keyword": "PAY", "status": "pending"},
    {"day": 28, "topic": "Hardware Supplier AI SEO Plan", "service_category": "SEO & AI Search", "hook_formula": HOOK_FORMULAS[0], "hook_angle": "Roz 100+ B2B buyers aapka product search kar rahe hain — aap invisible ho!", "recommended_world": "google_search_radar", "cta_keyword": "AUDIT", "status": "pending"},
    {"day": 29, "topic": "AI Chatbot vs Human Support", "service_category": "AI Chatbot", "hook_formula": HOOK_FORMULAS[3], "hook_angle": "10 ghante ka repetitive reply work ab AI 10 second mein karega!", "recommended_world": "blueprint_whatsapp", "cta_keyword": "BOT", "status": "pending"},
    {"day": 30, "topic": "Complete 24x7 AI Business Suite", "service_category": "Custom CRM", "hook_formula": HOOK_FORMULAS[4], "hook_angle": "Website + CRM + WhatsApp + Voice AI = Ek automated growth engine!", "recommended_world": "dynamic_storyboard", "cta_keyword": "SCALE", "status": "pending"},
]


def _generate_30_slot_calendar(niche: str, brand_name: str, audit_notes: str = "") -> list[dict]:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return [dict(item) for item in DEFAULT_30_DAY_CALENDAR]
    model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")

    prompt = f"""You are the Chief Content Strategist for {brand_name} (Indian agency for: {niche}).
Create a high-converting **30-Reel Strategic Content Calendar** designed to maximize inbound calls, WhatsApp inquiries, saves, and shares following Saddu.com's EXACT TARGET CUSTOMER PRIORITY:
- **#1 TOP PRIORITY (~35% of Reels — 10-11 Reels):** **Manufacturers** (machinery, textiles, packaging, hardware, FMCG, pharma, plastics, electronics, furniture, industrial goods).
- **#2 HIGH PRIORITY (~20% of Reels — 6 Reels):** **Exporters** (international timezone 24/7 WhatsApp & AI Voice response, global export SEO, overseas buyer CRM).
- **#3 PRIORITY (~20% of Reels — 6 Reels):** **Traders, Wholesalers & Suppliers** (bulk B2B orders, IndiaMART/TradeIndia lead leakage prevention).
- **#4 BROAD COVERAGE (~25% of Reels — 7-8 Reels):** **Service Providers & All Small-to-Large Businesses** (clinics, real estate, salons, coaching, D2C, agencies).

ACTIVE SEASON, MONTH & UPCOMING INDIAN FESTIVALS (MUST weave into at least 40% of topics & hooks!):
{get_current_seasonal_context()}

{audit_notes}

Rotate cleanly across ALL 8 services (Website Dev, Custom CRM, WhatsApp Automation, Instagram Automation, AI Chatbots, AI Voice Assistants, Google/AI SEO, Mobile Apps), these 7 proven hook formulas:
{json.dumps(HOOK_FORMULAS, ensure_ascii=False)}
and these 8 visual worlds (never repeat same world back-to-back):
{json.dumps(WORLDS)}

Return STRICT JSON array of EXACTLY 30 objects (no markdown fences), each with:
[
  {{
    "day": 1,
    "topic": "Short punchy unique topic (3-6 words)",
    "service_category": "Website Dev | Custom CRM | WhatsApp Automation | IG Automation | AI Chatbot | AI Voice Assistant | SEO & AI Search | Mobile App",
    "hook_formula": "Exact hook formula name",
    "hook_angle": "1-sentence Hindi/Hinglish scroll-stopping opening angle",
    "recommended_world": "one of the 8 visual worlds (never repeat same world back-to-back)",
    "cta_keyword": "ONE_WORD_UPPERCASE (e.g. AUTO, AUDIT, CRM, WEBSITE, VOICE, APP, SEO)",
    "status": "pending"
  }}
]"""

    models = list(dict.fromkeys([model, "gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-3.6-flash"]))
    for m in models:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
            resp = requests.post(
                url,
                json={
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"responseMimeType": "application/json", "temperature": 0.85},
                },
                timeout=60,
            )
            if resp.status_code in (429, 500, 503):
                print(f"[MarketingBrain] {m} HTTP {resp.status_code}, trying next...")
                time.sleep(2)
                continue
            resp.raise_for_status()
            items = json.loads(resp.json()["candidates"][0]["content"]["parts"][0]["text"])
            if isinstance(items, list) and len(items) >= 5:
                print(f"[MarketingBrain] Generated fresh {len(items)}-Reel Strategic Content Calendar via {m}!")
                return items
        except Exception as e:
            print(f"[MarketingBrain] Calendar gen retry ({m}: {e})")
            time.sleep(2)

    print("[MarketingBrain] Gemini unavailable/429 -> activating built-in 30-Reel B2B Strategic Calendar!")
    return [dict(item) for item in DEFAULT_30_DAY_CALENDAR]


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
