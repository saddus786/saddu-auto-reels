"""Live Viral Trend Hunter: Uses Gemini API with Google Search Grounding (100% free with
existing GEMINI_API_KEY) to discover trending Indian business pain points & viral Reel hooks
in Website Development, WhatsApp/IG Automation, Custom CRM, SEO & Digital Marketing."""
import os
import json
import requests


def fetch_viral_trend_angles(niche: str, used_topics: list[str]) -> str:
    """Returns a concise summary of current trending topics & viral hooks in the user's niche."""
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return ""

    model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
    avoid = ", ".join(used_topics[-15:]) or "None"
    prompt = (
        f"Search the web for the hottest, most viral Instagram Reel topics, business pain points, "
        f"and high-converting sales hooks in India right now for: {niche}. "
        f"Focus on practical problems Indian shop owners, clinics, real estate, D2C brands, cafes, and service businesses "
        f"face with websites, Google/AI search visibility, WhatsApp/Instagram leads, and CRM follow-ups. "
        f"Avoid repeating these already-used topics: {avoid}. "
        f"Return 3 punchy bullet points: (1) Trending viral topic angle, (2) Scroll-stopping hook idea, (3) High-intent sales pain point."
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
            print(f"[TrendHunter] Search grounding HTTP {resp.status_code}, continuing without web trends.")
            return ""
        parts = resp.json()["candidates"][0]["content"].get("parts", [])
        text = " ".join(p.get("text", "") for p in parts if p.get("text")).strip()
        print(f"[TrendHunter] Fetched live viral trend insights ({len(text)} chars).")
        return text[:1500]
    except Exception as e:
        print(f"[TrendHunter] Skipped ({e})")
        return ""
