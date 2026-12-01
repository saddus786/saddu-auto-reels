"""Live Seasonal, Festival & Viral Trend Hunter (100% free via Gemini Google Search Grounding):
Automatically injects the current Month, Indian Festivals, B2B Business Seasons & Live Web Trends
for Manufacturers, Exporters, Traders, Suppliers, and Indian Businesses."""
import os
from datetime import datetime
import requests

INDIAN_SEASON_MAP = {
    1: "January: New Year 2027 B2B growth targets, Makar Sankranti / Pongal / Lohri, Republic Day sale rush, Q4 export & factory order push",
    2: "February: Trade expos & exhibitions, Valentine/spring retail rush, pre-March FY-end B2B inventory & dealer collection push",
    3: "March: Financial Year-End (FY Closing) bulk B2B orders, Holi festival campaigns, tax-saving business tech & CRM upgrades",
    4: "April: New Financial Year (FY) fresh budgets, Baisakhi/Gudi Padwa/Ugadi, summer product manufacturing & dealer expansion",
    5: "May: Peak summer demand, school/college admission season, pre-monsoon export shipments & B2B catalog refresh",
    6: "June: Mid-year sales review, monsoon prep, Q2 export inquiries & B2B lead pipeline automation",
    7: "July: Monsoon slow-footfall recovery via online/WhatsApp sales, pre-Rakhi & Independence Day B2B wholesale stocking",
    8: "August: Raksha Bandhan, Independence Day, Janmashtami — peak wholesale & manufacturer bulk order booking for festive quarter",
    9: "September: Ganesh Chaturthi, Navratri prep — factories, exporters & traders scaling up for India's biggest festive quarter",
    10: "October: Navratri, Dussehra, Karwa Chauth & Diwali peak rush — maximum WhatsApp/Call/CRM inquiry flood across India",
    11: "November: Post-Diwali wedding season boom, winter manufacturing & global Christmas/New Year export shipments",
    12: "December: Year-End clearance, Christmas & New Year B2B planning, peak wedding season, winter export orders & 2027 automation setup",
}


def get_current_seasonal_context() -> str:
    now = datetime.now()
    cur = INDIAN_SEASON_MAP.get(now.month, "")
    nxt = INDIAN_SEASON_MAP.get((now.month % 12) + 1, "")
    return f"Current Date: {now.strftime('%B %Y')} | Active Indian Season & Festivals: {cur} | Upcoming Next Month: {nxt}"


def fetch_viral_trend_angles(niche: str, used_topics: list[str]) -> str:
    """Returns live seasonal, festival & viral B2B Reel hooks in India right now."""
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return get_current_seasonal_context()

    model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash")
    avoid = ", ".join(used_topics[-15:]) or "None"
    season_ctx = get_current_seasonal_context()
    prompt = (
        f"{season_ctx}\n"
        f"Search the web for the hottest, most viral Instagram Reel topics, seasonal/festival business demands, "
        f"and high-converting B2B sales hooks in India RIGHT NOW for: {niche}. "
        f"Prioritize #1 Product Manufacturers & Factory Owners, #2 Exporters, #3 Traders/Wholesalers/Suppliers, and #4 Service Providers. "
        f"Tie angles directly to this month's active Indian season/festivals/year-end/new-year/Q4 B2B demand! "
        f"Avoid repeating: {avoid}. "
        f"Return 3 punchy bullet points: (1) Current month seasonal/festival B2B angle, (2) Scroll-stopping hook idea, (3) Urgent revenue-leak pain point."
    )
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    try:
        resp = requests.post(
            url,
            json={
                "contents": [{"parts": [{"text": prompt}]}],
                "tools": [{"google_search": {}}],
                "generationConfig": {"temperature": 0.9},
            },
            timeout=45,
        )
        if resp.status_code != 200:
            print(f"[TrendHunter] Search grounding HTTP {resp.status_code}, using seasonal context.")
            return season_ctx
        parts = resp.json()["candidates"][0]["content"].get("parts", [])
        text = " ".join(p.get("text", "") for p in parts if p.get("text")).strip()
        print(f"[TrendHunter] Fetched live seasonal + viral trend insights ({len(text)} chars).")
        return f"{season_ctx}\n{text[:1300]}"
    except Exception as e:
        print(f"[TrendHunter] Skipped ({e}), using seasonal context.")
        return season_ctx
