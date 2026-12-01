"""Remotion Studio Bridge v14: Maps EVERY spoken scene to a unique, script-matched visual module
(CRM Kanban, WhatsApp Chat, Missed Leads Alert, Unified Hub, Call Reminders, Before/After, Google Flip,
AI Voice Waveform, Revenue Scanner, Cost Slash) + rotates across 8 distinct light/dark themes."""
import json
import shutil
import subprocess
from pathlib import Path
from icon_library import detect_scene_icons

VALID_MODULES = {
    "missed_leads_inbox",
    "crm_kanban_pipeline",
    "whatsapp_live_chat",
    "unified_hub_orbit",
    "call_reminder_board",
    "before_after_battle",
    "google_search_flip",
    "ai_voice_call",
    "cost_slash_invoice",
    "revenue_surge_scanner",
    "comment_dm_funnel",
    "brand_outro_card",
}


def pick_scene_module(idx: int, total: int, sc: dict, used: set[str]) -> str:
    """Matches each scene's EXACT Hindi+English script to the best non-repeating animated visual module."""
    if idx == total - 1:
        return "brand_outro_card"

    text = " ".join([
        sc.get("voiceover_hindi", ""),
        sc.get("headline", ""),
        " ".join(sc.get("ui_items", [])),
    ]).lower()

    # If user explicitly asked viewers to comment a keyword in Scene 5
    if idx == total - 2 and any(k in text for k in ("comment", "कमेंट", "dm", "डी एम", "टाइप करें")):
        return "comment_dm_funnel"

    # Prefer AI-chosen module if valid and not already used in this Reel
    ai_mod = (sc.get("visual_module") or "").strip()
    if ai_mod in VALID_MODULES and ai_mod not in used and ai_mod not in ("brand_outro_card", "comment_dm_funnel"):
        used.add(ai_mod)
        return ai_mod

    # Smart Hindi + English script-to-visual rules (ordered by specificity)
    rules = [
        ("missed_leads_inbox", ("मिस", "भूल", "miss", "leak", "lost", "delay", "slow", "परेशान", "नुकसान", "problem")),
        ("crm_kanban_pipeline", ("पाइपलाइन", "pipeline", "ट्रैकिंग", "tracking", "kanban", "crm", "सी आर एम")),
        ("whatsapp_live_chat", ("whatsapp", "व्हाट्सऐप", "फॉलोअप", "follow-up", "followup", "chat", "मैसेज", "reply")),
        ("call_reminder_board", ("रिमाइंडर", "reminder", "टास्क", "task", "टीम", "team", "मैनेज", "schedule")),
        ("unified_hub_orbit", ("एक ही प्लेटफॉर्म", "all-in-one", "कस्टमर्स", "customers", "एक्टिविटीज", "hub", "solution", "पेश है")),
        ("google_search_flip", ("google", "गूगल", "seo", "website", "वेबसाइट", "search", "not found", "rank")),
        ("ai_voice_call", ("voice", "वॉइस", "call", "कॉल", "receptionist", "फोन")),
        ("cost_slash_invoice", ("salary", "सैलरी", "खर्च", "cost", "save", "बचा", "₹", "rupee", "invoice")),
        ("before_after_battle", ("अब कोई", "अलविदा", "स्मार्ट तरीके", "आसान", "तेज", "autopilot", "auto-pilot", "before", "after")),
        ("revenue_surge_scanner", ("growth", "ग्रोथ", "accelerate", "3x", "roi", "sales", "सेल्स", "revenue", "बढ़ा")),
    ]
    for mod, keys in rules:
        if mod not in used and any(k in text for k in keys):
            used.add(mod)
            return mod

    # Fallback rotation ensuring zero duplicates inside the same Reel
    fallback_order = [
        "missed_leads_inbox", "unified_hub_orbit", "crm_kanban_pipeline",
        "whatsapp_live_chat", "call_reminder_board", "before_after_battle",
        "revenue_surge_scanner", "ai_voice_call",
    ]
    for mod in fallback_order:
        if mod not in used:
            used.add(mod)
            return mod
    return "revenue_surge_scanner"


def render_with_remotion(
    remotion_dir: Path,
    plan: dict,
    timing: dict,
    mix_wav: Path,
    out_mp4: Path,
    style_mode: str,
    brand_name: str,
    brand_phone: str,
    brand_handle: str,
    theme_id: str = "pearl_royal_blue",
) -> None:
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    pub_dir = remotion_dir / "public"
    pub_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(mix_wav, pub_dir / "mix.wav")

    used_mods: set[str] = set()
    total = len(plan["scenes"])
    scenes_payload = []
    for idx, sc in enumerate(plan["scenes"]):
        st = timing["scenes"][idx]
        vo_text = " ".join([sc.get("voiceover_hindi", ""), sc.get("headline", ""), " ".join(sc.get("ui_items", []))])
        chosen_mod = pick_scene_module(idx, total, sc, used_mods)
        scenes_payload.append({
            "index": idx,
            "headline": sc.get("headline", plan["topic"]),
            "ui_items": sc.get("ui_items", ["24/7 AI Automation", "Zero Missed Leads", "3x Growth"]),
            "visual_module": chosen_mod,
            "icons": detect_scene_icons(vo_text, max_icons=3),
            "start_s": round(st["start_s"], 3),
            "end_s": round(st["end_s"], 3),
            "chunks": st["chunks"],
        })

    vd = plan.get("visual_direction", {})
    props = {
        "brandName": brand_name,
        "brandPhone": brand_phone,
        "brandHandle": brand_handle,
        "topic": plan.get("topic", "AI Business Automation"),
        "service": plan.get("service_category", "Digital Automation"),
        "ctaKeyword": plan.get("cta_keyword", "AUTO"),
        "styleMode": style_mode,
        "themeId": theme_id,
        "accentPrimary": vd.get("accent_primary", "#2563eb"),
        "accentSecondary": vd.get("accent_secondary", "#10b981"),
        "durationInFrames": int(timing["n_frames"]),
        "scenes": scenes_payload,
    }
    props_file = out_mp4.parent / "remotion_props.json"
    props_file.write_text(json.dumps(props, ensure_ascii=False), encoding="utf-8")
    mod_summary = " -> ".join(s["visual_module"] for s in scenes_payload)
    print(f"[Remotion] Theme={theme_id} | Modules: {mod_summary}")

    cmd = [
        "npx", "remotion", "render",
        "src/index.ts", "SadduMasterReel", str(out_mp4.resolve()),
        f"--props={props_file.resolve()}",
        "--codec=h264",
        "--audio-codec=aac",
        "--jpeg-quality=92",
    ]
    print(f"[Remotion] Rendering {timing['n_frames']} frames ({style_mode}) with spring physics...")
    subprocess.check_call(cmd, cwd=str(remotion_dir))
    print(f"[Remotion] Render complete -> {out_mp4}")
