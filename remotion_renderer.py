"""Remotion Studio Bridge (FINAL — Fast-Cut 3.5s-4.5s Storyboard Engine):
- Automatically sub-cuts any long scene (> 4.8s) into 2 snappy visual beats (~3.5-4.5s each)
  so NO UI card ever stays static on screen for 8-10 seconds!
- Maps EVERY beat to a unique, script-matched interactive visual module + rotates 6 bright light themes."""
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
    "mobile_app_storefront",
    "equation_cards",
    "process_flow_nodes",
    "revenue_surge_scanner",
    "comment_dm_funnel",
    "brand_outro_card",
}


def pick_scene_module(idx: int, total: int, sc: dict, used: set[str], last_mod: str = "") -> str:
    """Matches each visual beat to the best non-repeating animated module."""
    if idx == total - 1:
        return "brand_outro_card"

    text = " ".join([
        sc.get("voiceover_hindi", ""),
        sc.get("headline", ""),
        " ".join(sc.get("ui_items", [])),
    ]).lower()

    if idx >= total - 3 and any(k in text for k in ("9953646502", "विजिट करें", "visit", "सद्दू")) and not any(k in text for k in ("comment", "कमेंट", "पेश है")):
        return "brand_outro_card"
    if any(k in text for k in ("comment", "कमेंट", "टाइप करें")) and "comment_dm_funnel" not in used:
        used.add("comment_dm_funnel")
        return "comment_dm_funnel"

    ai_mod = (sc.get("visual_module") or "").strip()
    if ai_mod in VALID_MODULES and ai_mod not in used and ai_mod != last_mod and ai_mod not in ("brand_outro_card", "comment_dm_funnel"):
        used.add(ai_mod)
        return ai_mod

    rules = [
        ("missed_leads_inbox", ("मिस", "भूल", "miss", "leak", "lost", "delay", "slow", "परेशान", "नुकसान", "problem")),
        ("mobile_app_storefront", ("android", "ios", "mobile app", "ऐप", "app ", "एप्लिकेशन", "direct order", "commission", "कमीशन", "brand value", "repeat")),
        ("crm_kanban_pipeline", ("पाइपलाइन", "pipeline", "ट्रैकिंग", "tracking", "kanban", "crm", "सी आर एम")),
        ("whatsapp_live_chat", ("whatsapp", "व्हाट्सऐप", "फॉलोअप", "follow-up", "followup", "chat", "मैसेज", "reply")),
        ("call_reminder_board", ("रिमाइंडर", "reminder", "टास्क", "task", "टीम", "team", "मैनेज", "schedule")),
        ("process_flow_nodes", ("step", "स्टेप", "process", "प्रोसेस", "workflow", "वर्कफ्लो", "system", "सिस्टम")),
        ("equation_cards", ("solution", "सॉल्यूशन", "पेश है", "aasan", "आसान", "combine")),
        ("unified_hub_orbit", ("एक ही प्लेटफॉर्म", "all-in-one", "कस्टमर्स", "customers", "एक्टिविटीज", "hub", "solution", "पेश है")),
        ("google_search_flip", ("google", "गूगल", "seo", "search", "not found", "rank")),
        ("unified_hub_orbit", ("e-commerce", "ई-कॉमर्स", "erp", "mobile", "एप्लीकेशन", "app", "website", "वेबसाइट", "टेक्नोलॉजी", "सद्दू", "saddu")),
        ("ai_voice_call", ("voice", "वॉइस", "receptionist", "calling bot", "auto call")),
        ("cost_slash_invoice", ("salary", "सैलरी", "खर्च", "cost", "save", "बचा", "₹", "rupee", "invoice")),
        ("before_after_battle", ("अब कोई", "अलविदा", "स्मार्ट तरीके", "आसान", "तेज", "autopilot", "auto-pilot", "before", "after")),
        ("revenue_surge_scanner", ("growth", "ग्रोथ", "accelerate", "3x", "roi", "sales", "सेल्स", "revenue", "बढ़ा")),
    ]
    for mod, keys in rules:
        if mod not in used and mod != last_mod and any(k in text for k in keys):
            used.add(mod)
            return mod

    fallback_order = [
        "missed_leads_inbox", "cost_slash_invoice", "crm_kanban_pipeline",
        "whatsapp_live_chat", "unified_hub_orbit", "call_reminder_board",
        "mobile_app_storefront", "equation_cards", "process_flow_nodes", "before_after_battle", "ai_voice_call", "google_search_flip",
        "revenue_surge_scanner",
    ]
    for mod in fallback_order:
        if mod not in used and mod != last_mod:
            used.add(mod)
            return mod
    # If >10 beats, allow fresh reuse as long as it's never identical to the previous beat
    for mod in fallback_order:
        if mod != last_mod:
            return mod
    return "revenue_surge_scanner"


def _expand_into_fast_visual_beats(plan: dict, timing: dict, max_beat_s: float = 4.8) -> list[dict]:
    """Splits any scene longer than max_beat_s (4.8s) into 2 snappy visual beats at chunk boundaries
    so the UI transitions to a brand-new animated graphic every ~3.5-4.5 seconds!"""
    raw_beats = []
    scenes = plan["scenes"]
    last_idx = len(scenes) - 1
    for idx, sc in enumerate(scenes):
        st = timing["scenes"][idx]
        s0, s1 = round(st["start_s"], 3), round(st["end_s"], 3)
        dur = s1 - s0
        chunks = st.get("chunks") or []
        vo_text = " ".join([sc.get("voiceover_hindi", ""), sc.get("headline", ""), " ".join(sc.get("ui_items", []))])
        icons = detect_scene_icons(vo_text, max_icons=3)

        # Keep final brand outro card intact (unless > 8.5s); split all middle long scenes cleanly!
        is_comment_scene = any(k in vo_text.lower() for k in ("comment", "कमेंट", "टाइप करें"))
        if idx < last_idx and not is_comment_scene and dur > max_beat_s and len(chunks) >= 2:
            mid = len(chunks) // 2
            c_left = chunks[:mid]
            c_right = chunks[mid:]
            split_t = round(c_right[0]["start_s"], 3)
            if split_t - s0 >= 2.0 and s1 - split_t >= 2.0:
                raw_beats.append({
                    "headline": sc.get("headline", plan["topic"]),
                    "ui_items": sc.get("ui_items", ["24/7 AI Automation", "Zero Missed Leads", "3x Growth"]),
                    "voiceover_hindi": " ".join(c["text"] for c in c_left),
                    "visual_module": sc.get("visual_module", ""),
                    "icons": icons,
                    "start_s": s0,
                    "end_s": split_t,
                    "chunks": c_left,
                })
                raw_beats.append({
                    "headline": sc.get("headline", plan["topic"]),
                    "ui_items": sc.get("ui_items", ["24/7 AI Automation", "Zero Missed Leads", "3x Growth"]),
                    "voiceover_hindi": " ".join(c["text"] for c in c_right),
                    "visual_module": "",  # Force a BRAND-NEW visual module for beat 2!
                    "icons": icons,
                    "start_s": split_t,
                    "end_s": s1,
                    "chunks": c_right,
                })
                continue

        raw_beats.append({
            "headline": sc.get("headline", plan["topic"]),
            "ui_items": sc.get("ui_items", ["24/7 AI Automation", "Zero Missed Leads", "3x Growth"]),
            "voiceover_hindi": sc.get("voiceover_hindi", ""),
            "visual_module": sc.get("visual_module", ""),
            "icons": icons,
            "start_s": s0,
            "end_s": s1,
            "chunks": chunks,
        })

    # Assign unique non-repeating visual modules across ALL expanded beats
    used_mods: set[str] = set()
    total = len(raw_beats)
    final_beats = []
    last_mod = ""
    for b_idx, b in enumerate(raw_beats):
        mod = pick_scene_module(b_idx, total, b, used_mods, last_mod=last_mod)
        last_mod = mod
        final_beats.append({
            "index": b_idx,
            "headline": b["headline"],
            "ui_items": b["ui_items"],
            "visual_module": mod,
            "icons": b["icons"],
            "start_s": b["start_s"],
            "end_s": b["end_s"],
            "chunks": b["chunks"],
        })
    return final_beats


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

    scenes_payload = _expand_into_fast_visual_beats(plan, timing, max_beat_s=4.8)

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
    mod_summary = " -> ".join(f"{s['visual_module']}({s['end_s']-s['start_s']:.1f}s)" for s in scenes_payload)
    print(f"[Remotion] Theme={theme_id} | {len(scenes_payload)} Fast Cuts: {mod_summary}")

    cmd = [
        "npx", "remotion", "render",
        "src/index.ts", "SadduMasterReel", str(out_mp4.resolve()),
        f"--props={props_file.resolve()}",
        "--codec=h264",
        "--audio-codec=aac",
        "--jpeg-quality=85",
        "--x264-preset=veryfast",
        "--concurrency=100%",
    ]
    print(f"[Remotion] Rendering {timing['n_frames']} frames ({style_mode}) with spring physics...")
    subprocess.check_call(cmd, cwd=str(remotion_dir))
    print(f"[Remotion] Render complete -> {out_mp4}")
