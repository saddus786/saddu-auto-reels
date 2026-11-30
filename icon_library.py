"""Voiceover-Synced Brand & Concept SVG Icon Library (Zero External CDN, 100% Crisp at 1080x1920).
Automatically scans each scene's Hindi Devanagari + English voiceover & headline and returns the
exact matching multi-color SVG icons (Excel, WhatsApp, Instagram, Google, CRM, Website, Mobile App,
AI Chatbot, Voice Assistant, Payment/Sales, Calendar, Growth, Alert, Comment/DM)."""

ICONS = {
    "excel": (
        "Excel / Sheets",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#1D6F42"/>'
        '<rect x="28" y="14" width="24" height="36" rx="4" fill="#33C481" opacity="0.9"/>'
        '<line x1="28" y1="26" x2="52" y2="26" stroke="#1D6F42" stroke-width="2.5"/>'
        '<line x1="28" y1="38" x2="52" y2="38" stroke="#1D6F42" stroke-width="2.5"/>'
        '<line x1="40" y1="14" x2="40" y2="50" stroke="#1D6F42" stroke-width="2.5"/>'
        '<rect x="10" y="18" width="26" height="28" rx="6" fill="#107C41" stroke="#fff" stroke-width="2"/>'
        '<path d="M17 25 L29 39 M29 25 L17 39" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg>',
    ),
    "whatsapp": (
        "WhatsApp",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#25D366"/>'
        '<path d="M32 13 C21.5 13 13 21.1 13 31.1 C13 34.7 14.1 38 16 40.9 L13.5 50.5 L23.5 48 C26.1 49.4 29 50.2 32 50.2 C42.5 50.2 51 42.1 51 32.1 C51 21.1 42.5 13 32 13 Z" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>'
        '<path d="M25.5 24.5 C24.8 24.5 23.5 25.2 23.5 27.3 C23.5 29.4 25.1 32.8 27.9 35.6 C30.7 38.4 34.3 39.8 36.4 39.8 C38.5 39.8 39.5 38.3 39.8 37.3 L37.3 35.5 L35.6 36.8 C34.5 36.5 31.6 34.9 30.1 33.4 C28.6 31.9 27.3 29.3 27 28.2 L28.4 26.6 L26.6 24.5 Z" fill="#fff"/></svg>',
    ),
    "instagram": (
        "Instagram",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><defs><linearGradient id="igG" x1="0" y1="1" x2="1" y2="0"><stop offset="0%" stop-color="#feda75"/><stop offset="45%" stop-color="#d62976"/><stop offset="100%" stop-color="#4f5bd5"/></linearGradient></defs>'
        '<rect width="64" height="64" rx="16" fill="url(#igG)"/>'
        '<rect x="15" y="15" width="34" height="34" rx="10" fill="none" stroke="#fff" stroke-width="4"/>'
        '<circle cx="32" cy="32" r="8" fill="none" stroke="#fff" stroke-width="4"/>'
        '<circle cx="42.5" cy="21.5" r="2.6" fill="#fff"/></svg>',
    ),
    "google": (
        "Google SEO",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#ffffff" stroke="#e2e8f0" stroke-width="2"/>'
        '<path d="M47 32.5 C47 31.2 46.9 30 46.7 28.9 H32 V35.8 H40.5 C40.1 38 38.8 39.9 36.8 41.2 V45.8 H42.6 C45.8 42.8 47 38.2 47 32.5 Z" fill="#4285F4"/>'
        '<path d="M32 48 C36.2 48 39.8 46.6 42.6 44.1 L36.8 39.5 C35.3 40.5 33.8 41.1 32 41.1 C28.1 41.1 24.8 38.5 23.6 34.9 H17.6 V39.6 C20.4 45.1 25.8 48 32 48 Z" fill="#34A853"/>'
        '<path d="M23.6 34.9 C23.3 33.9 23.1 32.9 23.1 32 C23.1 31.1 23.3 30.1 23.6 29.1 V24.4 H17.6 C16.3 26.8 15.6 29.3 15.6 32 C15.6 34.7 16.3 37.2 17.6 39.6 L23.6 34.9 Z" fill="#FBBC05"/>'
        '<path d="M32 22.9 C34.3 22.9 36.3 23.7 37.9 25.2 L42.8 20.3 C39.8 17.5 36.2 16 32 16 C25.8 16 20.4 18.9 17.6 24.4 L23.6 29.1 C24.8 25.5 28.1 22.9 32 22.9 Z" fill="#EA4335"/></svg>',
    ),
    "crm": (
        "Custom CRM",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#7c3aed"/>'
        '<circle cx="32" cy="21" r="7" fill="#fff"/><circle cx="17" cy="41" r="6" fill="#c4b5fd"/><circle cx="47" cy="41" r="6" fill="#c4b5fd"/>'
        '<path d="M27 27 L20 35 M37 27 L44 35 M23 41 H41" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/></svg>',
    ),
    "website": (
        "Website Dev",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#2563eb"/>'
        '<rect x="11" y="15" width="42" height="34" rx="6" fill="none" stroke="#fff" stroke-width="3.5"/>'
        '<line x1="11" y1="24" x2="53" y2="24" stroke="#fff" stroke-width="3"/>'
        '<path d="M25 32 L19 37 L25 42 M39 32 L45 37 L39 42 M34 30 L30 44" stroke="#93c5fd" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>',
    ),
    "app": (
        "Mobile App",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#0ea5e9"/>'
        '<rect x="20" y="10" width="24" height="44" rx="6" fill="#0f172a" stroke="#fff" stroke-width="3.5"/>'
        '<rect x="25" y="19" width="6" height="6" rx="1.5" fill="#38bdf8"/><rect x="33" y="19" width="6" height="6" rx="1.5" fill="#4ade80"/>'
        '<rect x="25" y="28" width="6" height="6" rx="1.5" fill="#fbbf24"/><rect x="33" y="28" width="6" height="6" rx="1.5" fill="#f472b6"/>'
        '<line x1="28" y1="47" x2="36" y2="47" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>',
    ),
    "chatbot": (
        "AI Chatbot",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#4f46e5"/>'
        '<rect x="14" y="21" width="36" height="26" rx="10" fill="#fff"/>'
        '<circle cx="25" cy="34" r="4" fill="#4f46e5"/><circle cx="39" cy="34" r="4" fill="#4f46e5"/>'
        '<line x1="32" y1="12" x2="32" y2="21" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
        '<circle cx="32" cy="11" r="4" fill="#38bdf8"/></svg>',
    ),
    "voice_ai": (
        "AI Voice Bot",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#f97316"/>'
        '<rect x="26" y="14" width="12" height="22" rx="6" fill="#fff"/>'
        '<path d="M19 31 C19 39 25 44 32 44 C39 44 45 39 45 31" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
        '<line x1="32" y1="44" x2="32" y2="52" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
        '<line x1="12" y1="24" x2="12" y2="36" stroke="#fed7aa" stroke-width="3.5" stroke-linecap="round"/>'
        '<line x1="52" y1="24" x2="52" y2="36" stroke="#fed7aa" stroke-width="3.5" stroke-linecap="round"/></svg>',
    ),
    "sales": (
        "Sales & ROI",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#16a34a"/>'
        '<circle cx="32" cy="32" r="20" fill="none" stroke="#bbf7d0" stroke-width="3.5"/>'
        '<text x="32" y="42" text-anchor="middle" fill="#fff" font-size="30" font-weight="900">₹</text></svg>',
    ),
    "calendar": (
        "Auto Booking",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#0284c7"/>'
        '<rect x="13" y="17" width="38" height="34" rx="7" fill="#fff"/>'
        '<rect x="13" y="17" width="38" height="11" rx="4" fill="#38bdf8"/>'
        '<path d="M23 39 L29 45 L42 33" fill="none" stroke="#16a34a" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    ),
    "alert": (
        "Lead Leak",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#dc2626"/>'
        '<path d="M32 13 L52 48 H12 Z" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>'
        '<line x1="32" y1="25" x2="32" y2="36" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/>'
        '<circle cx="32" cy="43" r="2.8" fill="#fff"/></svg>',
    ),
    "growth": (
        "3x Growth",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#059669"/>'
        '<polyline points="14,45 26,33 36,38 50,18" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        '<polyline points="39,18 50,18 50,29" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    ),
    "dm": (
        "Instant DM",
        '<svg viewBox="0 0 64 64" width="100%" height="100%"><rect width="64" height="64" rx="16" fill="#ec4899"/>'
        '<path d="M13 31 L50 15 L39 50 L30 36 Z" fill="#fff"/>'
        '<line x1="50" y1="15" x2="30" y2="36" stroke="#ec4899" stroke-width="3"/></svg>',
    ),
}

KEYWORD_MAP = [
    ("excel", ["excel", "एक्सेल", "sheet", "शीट", "notebook", "रजिस्टर", "manual"]),
    ("whatsapp", ["whatsapp", "व्हाट्सएप", "व्हाट्सऐप", "message", "मैसेज", "chat"]),
    ("instagram", ["instagram", "इंस्टाग्राम", "insta", "reel", "रील", "comment", "कमेंट"]),
    ("google", ["google", "गूगल", "seo", "एसईओ", "search", "सर्च", "maps", "rank", "रैंक"]),
    ("crm", ["crm", "सीआरएम", "lead", "लीड", "pipeline", "follow", "फॉलो"]),
    ("website", ["website", "वेबसाइट", "web", "landing", "e-commerce", "store", "ऑनलाइन"]),
    ("app", ["app", "ऐप", "application", "एप्लीकेशन", "mobile", "मोबाइल", "android", "ios"]),
    ("voice_ai", ["voice", "वॉइस", "call", "कॉल", "calling", "phone", "फ़ोन", "असिस्टेंट"]),
    ("chatbot", ["bot", "बॉट", "chatbot", "चैटबॉट", "ai", "एआई", "automation", "ऑटोमेशन", "agent"]),
    ("calendar", ["book", "booking", "बुकिंग", "appointment", "अपॉइंटमेंट", "clinic", "salon", "calendar"]),
    ("sales", ["sales", "सेल्स", "revenue", "पैसा", "payment", "पेमेंट", "₹", "rupee", "profit", "कमाई", "invoice"]),
    ("alert", ["miss", "मिस", "lost", "lose", "खो", "delay", "late", "लेट", "slow", "problem", "नहीं"]),
    ("growth", ["grow", "growth", "ग्रो", "3x", "double", "डबल", "fast", "तेज", "viral"]),
    ("dm", ["dm", "डीएम", "inbox", "link", "लिंक"]),
]


import re

def detect_scene_icons(text: str, max_icons: int = 3) -> list[dict]:
    """Matches exact spoken Hindi/English concepts to crisp multi-color SVG icons."""
    low = (text or "").lower()
    found = []
    for key, words in KEYWORD_MAP:
        matched = False
        for w in words:
            if w.isascii() and len(w) <= 4:
                if re.search(rf"\b{re.escape(w)}\b", low):
                    matched = True
                    break
            elif w in low:
                matched = True
                break
        if matched:
            label, svg = ICONS[key]
            found.append({"key": key, "label": label, "svg": svg})
            if len(found) >= max_icons:
                break
    if not found:
        for fallback_key in ("chatbot", "whatsapp", "growth"):
            label, svg = ICONS[fallback_key]
            found.append({"key": fallback_key, "label": label, "svg": svg})
            if len(found) >= max_icons:
                break
    return found
