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
from ig_analytics_auditor import run_instagram_audit, summarize_audit_for_prompt
from html_generator import generate_html_reel, repair_html_reel
from fallback_reel_builder import build_fallback_html
from infinite_canvas_builder import build_infinite_canvas_html
from render_html_reel import verify_html_reel, render_html_to_mp4
from instagram_publisher import InstagramReelsPublisher

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
TOPICS_FILE = BASE_DIR / "used_topics.json"
THEMES_FILE = BASE_DIR / "used_themes.json"
AUDIT_FILE = BASE_DIR / "ig_audit_report.json"

BRAND_NAME = os.environ.get("BRAND_NAME", "Saddu.com")
BRAND_PHONE = os.environ.get("BRAND_PHONE", "9953646502")
BRAND_HANDLE = os.environ.get("BRAND_HANDLE", "@saddu.com")
NICHE = os.environ.get(
    "CONTENT_NICHE",
    "Website Development, WhatsApp & Instagram Automation, Custom CRM, SEO & Google/AI Search Visibility, E-Commerce & Digital Marketing Automation for Indian Businesses",
)
CUSTOM_TOPIC = os.environ.get("CUSTOM_TOPIC", "").strip()
_vg = os.environ.get("VOICE_GENDER", "auto").strip().lower()
VOICE_GENDER = ("male" if (datetime.now().hour // 2) % 2 == 0 else "female") if _vg == "auto" else _vg
RENDER_STYLE = os.environ.get("RENDER_STYLE", "auto_dynamic").strip().lower()
AVATAR_FILE = BASE_DIR / "assets" / "founder_avatar.jpg"


def _load_avatar_uri() -> str:
    if AVATAR_FILE.exists():
        b64 = base64.b64encode(AVATAR_FILE.read_bytes()).decode("ascii")
        return f"data:image/jpeg;base64,{b64}"
    return ""
TTS_ENGINE = os.environ.get("TTS_ENGINE", "edge").strip().lower()


def _load_list(path: Path) -> list[str]:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return []


def _append_list(path: Path, value: str, cap: int = 250) -> None:
    items = _load_list(path)
    items.append(value)
    path.write_text(json.dumps(items[-cap:], ensure_ascii=False, indent=2), encoding="utf-8")


def _normalize_hindi_for_tts(text: str) -> str:
    """Ensures brand name, phone digits, and tech terms are pronounced cleanly in pure Indian Hindi."""
    t = text
    t = re.sub(r"saddu\.com", "सद्दू डॉट कॉम", t, flags=re.IGNORECASE)
    t = re.sub(r"saddudotcom", "सद्दू डॉट कॉम", t, flags=re.IGNORECASE)
    t = t.replace("9953646502", "99 53 64 65 02")
    t = t.replace("24/7", "24 घंटे").replace("24x7", "24 घंटे")
    t = re.sub(r"\bCRM\b", "सी आर एम", t)
    t = re.sub(r"\bSEO\b", "एस ई ओ", t)
    t = re.sub(r"\bAI\b", "ए आई", t)
    t = re.sub(r"\bDM\b", "डी एम", t)
    t = re.sub(r"\bROI\b", "आर ओ आई", t)
    return t


def generate_creative_brief(used_topics: list[str], used_themes: list[str], trend_notes: str, audit_notes: str) -> dict:
    """AI Creative Director: combines viral web trends + Instagram audit learnings to design a fresh,
    high-sales Reel with a brand-new visual theme, Devanagari+English script, and dual CTA."""
    api_key = os.environ["GEMINI_API_KEY"]
    model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
    avoid_topics = ", ".join(used_topics[-25:]) or "None yet"
    avoid_themes = ", ".join(used_themes[-6:]) or "None yet"

    import random
    pillars = [
        "Google & AI Search SEO (why Indian businesses are NOT FOUND on Google & ChatGPT)",
        "Custom CRM & Lead Pipeline Automation (stop losing leads in Excel/notebooks)",
        "High-Converting Business Website Design (mobile speed, trust & 3x inquiries)",
        "Instagram Comment-to-DM Sales Funnel Automation (turn Reel comments into calls)",
        "E-Commerce Website & Abandoned Cart Recovery Automation",
        "Google Maps Local SEO Ranking (beat nearby competitors & get direct calls)",
        "Clinic, Salon & Coaching Center Auto-Appointment Booking System",
        "Real Estate & Agency Lead Qualification Bot (filter serious buyers automatically)",
        "Meta/Google Ads + Landing Page Conversion System (stop wasting ad budget)",
        "WhatsApp Business API Auto-Catalog, Order & Payment Link System",
    ]
    chosen_pillar = pillars[len(used_topics) % len(pillars)] if not used_topics else random.choice([p for p in pillars if p.split("(")[0].strip().lower() not in avoid_topics.lower()] or pillars)
    topic_rule = (
        f"Use this exact topic: {CUSTOM_TOPIC}."
        if CUSTOM_TOPIC
        else f"MUST focus specifically on this service pillar: {chosen_pillar}. Do NOT repeat any of these previous topics: {avoid_topics}."
    )

    prompt = f"""You are the Chief Growth & Creative Director for {BRAND_NAME} (Phone/WhatsApp: {BRAND_PHONE}), an Indian Website Development, WhatsApp/Instagram Automation, Custom CRM, SEO & Digital Marketing Automation agency.
Your #1 goal: generate MAXIMUM inbound phone calls, WhatsApp messages, and comment DMs from Indian business owners.

{topic_rule}

LIVE VIRAL TRENDS IN OUR NICHE:
{trend_notes or "Focus on high-urgency Indian business lead loss, slow replies, invisible websites, or manual CRM chaos."}

{audit_notes}

Choose a **COMPLETELY DIFFERENT visual theme & color mood** from recent themes: {avoid_themes}.
Rotate boldly across distinct viral aesthetics (Royal Google-Search Blue Glow, Clean Apple SaaS White + Emerald, Pitch-Black Obsidian + Neon Coral, Soft Pastel Mesh + Crisp White Cards, Editorial Blueprint Grid + Electric Blue, Deep Indigo + Amber Gold).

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
      "ui_archetype": "search_not_found | whatsapp_chat | checklist | metrics_graph | workflow",
      "headline": "Short punchy 3-5 word visual headline",
      "voiceover_hindi": "Punchy conversational Hindi Devanagari + English tech words sentence (10-16 words)",
      "subtitle_chunks": [
        "Chunk 1 in Devanagari + English with *highlighted* keyword",
        "Chunk 2 in Devanagari + English with *highlighted* keyword"
      ],
      "ui_concept": "Specific rich UI animation matching this exact sentence (fill screen boldly, no empty gaps)",
      "ui_items": ["Short UI label 1", "Short UI label 2", "Short UI label 3"]
    }}
  ],
  "caption": "High-converting Hinglish Instagram Reel caption with strong hook, bulleted value, Comment CTA ('Comment [KEYWORD]'), direct WhatsApp/Call CTA ({BRAND_NAME}, {BRAND_PHONE}), and 10 targeted Indian business hashtags."
}}

STRICT RULES:
- Create EXACTLY 6 scenes:
  - Scene 1 (01 // HOOK): Pattern-interrupt question or shock stat that stops Indian business owners mid-scroll.
  - Scene 2 (02 // PROBLEM): Real revenue leak (customers going to competitors, missed inquiries, zero Google visibility).
  - Scene 3 (03 // SOLUTION): How {BRAND_NAME}'s exact system fixes it visually (live UI demo).
  - Scene 4 (04 // RESULTS): Concrete proof / 3x growth / 24/7 automation checklist or ROI bars.
  - Scene 5 (05 // ENGAGE): Ask viewers to comment the exact `cta_keyword` to receive a free demo/audit link in DM.
  - Scene 6 (06 // CONTACT): Strong direct-response sales CTA mentioning {BRAND_NAME} and calling or WhatsApping {BRAND_PHONE} today!
- Write `voiceover_hindi` and `subtitle_chunks` in natural **Devanagari Hindi + English tech words** (e.g. "क्या आपकी *Website* Google पर *NOT FOUND* दिखती है?").
- Keep total voiceover across all 6 scenes crisp (~36 to 45 seconds total)."""

    import time
    models = [model, "gemini-3.6-flash", "gemini-3.5-flash"]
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
                    time.sleep(5 * (attempt + 1))
                    continue
                resp.raise_for_status()
                raw = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
                return json.loads(raw)
            except Exception as e:
                last_err = f"{m} error: {e}"
                time.sleep(4)
    raise RuntimeError(f"Creative brief failed after retries: {last_err}")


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


def generate_voiceover_and_timing(plan: dict, proj: Path) -> dict:
    clips_dir = proj / "clips"
    clips_dir.mkdir(parents=True, exist_ok=True)
    pause_s = 0.14
    pause_wav = clips_dir / "pause.wav"
    subprocess.check_call(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(pause_s), str(pause_wav)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    concat_list = []
    scenes_timing = []
    sent_bounds = []
    sfx_events = []
    cursor = 0.0

    for i, sc in enumerate(plan["scenes"]):
        mp3 = clips_dir / f"s{i}.mp3"
        wav = clips_dir / f"s{i}.wav"
        _tts_single_clip(sc["voiceover_hindi"], mp3)
        subprocess.check_call(
            [
                "ffmpeg", "-y", "-i", str(mp3),
                "-af", "silenceremove=start_periods=1:start_silence=0.03:start_threshold=-42dB",
                "-ar", "48000", "-ac", "2", str(wav),
            ],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        dur = _probe_duration(wav)
        start_s = cursor
        end_s = cursor + dur

        raw_chunks = sc.get("subtitle_chunks") or [sc["voiceover_hindi"]]
        weights = [max(4, len(c.replace("*", ""))) for c in raw_chunks]
        total_w = sum(weights)
        chunks_timed = []
        c_cur = start_s
        for ch_txt, w in zip(raw_chunks, weights):
            ch_dur = dur * (w / total_w)
            chunks_timed.append({"text": ch_txt, "start_s": round(c_cur, 3), "end_s": round(c_cur + ch_dur, 3)})
            c_cur += ch_dur

        scenes_timing.append({
            "index": i,
            "start_s": round(start_s, 3),
            "end_s": round(end_s + pause_s, 3),
            "duration_s": round(dur + pause_s, 3),
            "chunks": chunks_timed,
        })
        sent_bounds.append([round(start_s, 3), round(end_s, 3)])
        if i > 0:
            sfx_events.append({"t": round(max(0.0, start_s - 0.08), 3), "type": "whoosh", "gain": 0.06})
        sfx_events.append({"t": round(start_s + 0.14, 3), "type": "pop" if i < len(plan["scenes"]) - 1 else "ding", "gain": 0.075})

        concat_list.append(f"file '{wav.resolve()}'")
        concat_list.append(f"file '{pause_wav.resolve()}'")
        cursor = end_s + pause_s

    tail_wav = clips_dir / "tail.wav"
    subprocess.check_call(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.9", str(tail_wav)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    concat_list.append(f"file '{tail_wav.resolve()}'")
    total_dur = cursor + 0.9
    scenes_timing[-1]["end_s"] = round(total_dur, 3)

    list_file = clips_dir / "concat.txt"
    list_file.write_text("\n".join(concat_list) + "\n", encoding="utf-8")
    subprocess.check_call(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file), "-ar", "48000", "-ac", "2", str(proj / "vo.wav")],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    timing = {
        "fps": 30,
        "duration_s": round(total_dur, 3),
        "n_frames": int(round(total_dur * 30)),
        "sent": sent_bounds,
        "scenes": scenes_timing,
    }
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


def run_once(dry_run: bool = False, audit_notes: str = "") -> dict:
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S_") + uuid.uuid4().hex[:6]
    proj = BASE_DIR / "runs" / run_id
    proj.mkdir(parents=True, exist_ok=True)

    used_topics = _load_list(TOPICS_FILE)
    used_themes = _load_list(THEMES_FILE)

    print(f"[{run_id}] 1/7 Hunting live viral trends for {BRAND_NAME}...")
    trend_notes = fetch_viral_trend_angles(NICHE, used_topics)

    print(f"[{run_id}] 2/7 AI Creative Director designing fresh topic, theme & sales script...")
    plan = generate_creative_brief(used_topics, used_themes, trend_notes, audit_notes)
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
    # Dynamic autonomous mix: rotates freely between AI self-coded kinetic Reels & Infinite Canvas Camera Pan/Zoom
    import random
    use_infinite = (RENDER_STYLE == "infinite_canvas") or (RENDER_STYLE in ("auto_mix", "auto_dynamic") and (random.random() < 0.30))
    if use_infinite:
        print(f"[{run_id}] 5/7 Building Infinite Architectural Canvas + Camera Pan & Zoom HTML...")
        html_code = build_infinite_canvas_html(plan, timing, BRAND_NAME, BRAND_PHONE, BRAND_HANDLE, avatar_uri=avatar_uri)
        html_path.write_text(html_code, encoding="utf-8")
    else:
        print(f"[{run_id}] 5/7 AI Motion-Graphics Coder writing custom 1080x1920 HTML/CSS/SVG...")
        use_fallback = False
        try:
            html_code = generate_html_reel(plan, timing, BRAND_NAME, BRAND_PHONE, BRAND_HANDLE, avatar_uri=avatar_uri)
            html_path.write_text(html_code, encoding="utf-8")
            ok, msg = verify_html_reel(html_path, timing)
            if not ok:
                print(f"[{run_id}] Visual check caught issue ({msg}) -> AI auto-repairing...")
                repaired = repair_html_reel(html_code, msg, avatar_uri=avatar_uri)
                html_path.write_text(repaired, encoding="utf-8")
                ok2, msg2 = verify_html_reel(html_path, timing)
                if not ok2:
                    print(f"[{run_id}] Repair failed ({msg2}) -> upgrading to Infinite Canvas Engine...")
                    use_fallback = True
                else:
                    print(f"[{run_id}] AI self-repaired HTML passed visual verification ({msg2})!")
            else:
                print(f"[{run_id}] AI custom HTML passed visual verification ({msg})!")
        except Exception as e:
            print(f"[{run_id}] AI HTML generation error ({e}) -> upgrading to Infinite Canvas Engine...")
            use_fallback = True
        if use_fallback:
            html_path.write_text(build_infinite_canvas_html(plan, timing, BRAND_NAME, BRAND_PHONE, BRAND_HANDLE, avatar_uri=avatar_uri), encoding="utf-8")

    print(f"[{run_id}] 6/7 Rendering 1080x1920 30fps MP4 via Playwright Chromium + FFmpeg...")
    final_mp4 = proj / "out" / "final.mp4"
    render_html_to_mp4(html_path, proj / "mix.wav", final_mp4, timing["n_frames"], fps=30)

    if dry_run:
        _append_list(TOPICS_FILE, plan["topic"])
        _append_list(THEMES_FILE, theme_name)
        print(f"[{run_id}] DRY RUN complete! Saved topic & theme history. Preview MP4: {final_mp4}")
        return {"run_id": run_id, "topic": plan["topic"], "theme": theme_name, "local_mp4": str(final_mp4)}

    print(f"[{run_id}] 7/7 Uploading MP4 to Hostinger FTP & publishing live to Instagram...")
    video_url = upload_to_hostinger_ftp(final_mp4, f"reel_{run_id}.mp4")
    print(f"[{run_id}] Public MP4 URL: {video_url}")
    pub = InstagramReelsPublisher()
    result = pub.publish_reel(video_url=video_url, caption=plan["caption"])
    _append_list(TOPICS_FILE, plan["topic"])
    _append_list(THEMES_FILE, theme_name)
    print(f"[{run_id}] LIVE ON INSTAGRAM! Media ID: {result['media_id']}")
    return {"run_id": run_id, "topic": plan["topic"], "theme": theme_name, "video_url": video_url, **result}


if __name__ == "__main__":
    dry = "--dry-run" in sys.argv
    batch = max(1, min(5, int(os.environ.get("BATCH_COUNT", "1"))))
    report = run_instagram_audit(AUDIT_FILE)
    audit_notes = summarize_audit_for_prompt(report)
    import time
    for b in range(batch):
        print(f"\n=== Batch Reel {b + 1}/{batch} ===")
        for retry in range(1, 4):
            try:
                run_once(dry_run=dry, audit_notes=audit_notes)
                break
            except Exception as e:
                print(f"[Auto-Recovery] Attempt {retry}/3 failed: {e}")
                if retry == 3:
                    raise
                print("[Auto-Recovery] Waiting 12s and recreating Reel automatically...")
                time.sleep(12)
