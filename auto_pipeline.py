"""Saddu.com Autonomous AI Reel Studio v2 (Zero Fixed Template, 100% Free on GitHub Actions):
1. AI Creative Director (Gemini) picks a fresh topic + brand-new visual theme/colors + custom UI plan
2. Per-scene Hybrid TTS (Google Gemini TTS + Microsoft edge-tts fallback) with exact millisecond timing
3. Upbeat 118-BPM sidechain-ducked commercial BGM + synced SFX cues
4. AI Motion-Graphics Coder (Gemini) writes custom 1080x1920 HTML/CSS/SVG + deterministic JS animation
5. Playwright auto-verifies, auto-repairs if needed (with dynamic fallback), and renders 30fps H.264 MP4
6. Uploads MP4 to Hostinger FTP & publishes live to Instagram Reels via Meta Content Publishing API
"""
import os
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

from html_generator import generate_html_reel, repair_html_reel
from fallback_reel_builder import build_fallback_html
from render_html_reel import verify_html_reel, render_html_to_mp4
from instagram_publisher import InstagramReelsPublisher

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
TOPICS_FILE = BASE_DIR / "used_topics.json"
THEMES_FILE = BASE_DIR / "used_themes.json"
BRAND_NAME = os.environ.get("BRAND_NAME", "Saddu.com")
BRAND_PHONE = os.environ.get("BRAND_PHONE", "9953646502")
BRAND_HANDLE = os.environ.get("BRAND_HANDLE", "@saddu.com")
NICHE = os.environ.get(
    "CONTENT_NICHE",
    "Website Development, WhatsApp & Instagram Automation, Custom CRM, SEO & Google/AI Search Visibility, E-Commerce & Digital Marketing Automation for Indian Businesses",
)
CUSTOM_TOPIC = os.environ.get("CUSTOM_TOPIC", "").strip()
VOICE_GENDER = os.environ.get("VOICE_GENDER", "male").strip().lower()


def _load_list(path: Path) -> list[str]:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return []


def _append_list(path: Path, value: str, cap: int = 200) -> None:
    items = _load_list(path)
    items.append(value)
    path.write_text(json.dumps(items[-cap:], ensure_ascii=False, indent=2), encoding="utf-8")


def generate_creative_brief(used_topics: list[str], used_themes: list[str]) -> dict:
    """AI Creative Director: picks a fresh topic, distinct visual theme/palette,
    Hindi Devanagari + English mix script, custom UI concept per scene, and dual CTA."""
    api_key = os.environ["GEMINI_API_KEY"]
    model = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
    avoid_topics = ", ".join(used_topics[-25:]) or "None yet"
    avoid_themes = ", ".join(used_themes[-6:]) or "None yet"

    topic_rule = (
        f"Use this exact topic: {CUSTOM_TOPIC}."
        if CUSTOM_TOPIC
        else f"Pick a fresh, high-converting, viral Indian business topic covering one of: {NICHE}. Do NOT repeat: {avoid_topics}."
    )

    prompt = f"""You are the Creative Director for {BRAND_NAME} (Phone: {BRAND_PHONE}), an Indian Website Development, AI Automation, Custom CRM, WhatsApp/IG Bot, SEO & Digital Marketing agency.

{topic_rule}
Choose a **COMPLETELY DIFFERENT visual theme & color mood** from recent themes: {avoid_themes}.
Rotate creatively across modern viral styles (e.g., Clean Apple SaaS White + WhatsApp Green, Royal Google-Search Blue Glow, Pastel Gradient Mesh + Floating White Cards, Pitch-Black Obsidian + Neon Coral Red, Editorial Blueprint Grid + Electric Blue, Deep Indigo + Amber Gold).

Return STRICT JSON only (no markdown fences) matching this exact schema:
{{
  "topic": "Short punchy English topic title (3-5 words)",
  "service_category": "Website Dev | WhatsApp Automation | Custom CRM | SEO & AI Search | IG Automation | Digital Marketing",
  "cta_keyword": "ONE_WORD_UPPERCASE_KEYWORD (e.g. AUDIT, AUTO, CRM, WEBSITE, SEO)",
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
    "mood_notes": "Short art direction describing layout & animation energy"
  }},
  "scenes": [
    {{
      "tag": "01 // HOOK",
      "ui_archetype": "search_not_found | whatsapp_chat | checklist | metrics_graph | workflow",
      "headline": "Short punchy 3-5 word visual title (English or Hinglish)",
      "voiceover_hindi": "Scroll-stopping conversational Hindi Devanagari + English tech words sentence (10-16 words)",
      "subtitle_chunks": [
        "Chunk 1 in Devanagari + English with *highlighted* keyword",
        "Chunk 2 in Devanagari + English with *highlighted* keyword"
      ],
      "ui_concept": "Specific custom UI animation matching this exact sentence",
      "ui_items": ["Short UI label 1", "Short UI label 2", "Short UI label 3"]
    }}
  ],
  "caption": "High-converting Hinglish Instagram Reel caption with Comment CTA + {BRAND_NAME} + {BRAND_PHONE} + 7 relevant hashtags."
}}

STRICT RULES:
- Create EXACTLY 6 scenes:
  - Scene 1 (01 // HOOK): Pattern-interrupt question or shock stat relevant to Indian business owners.
  - Scene 2 (02 // PROBLEM): Concrete pain point (lost leads, invisible on Google, slow manual replies, high ad waste).
  - Scene 3 (03 // SOLUTION): How {BRAND_NAME}'s exact system solves it visually (live UI demo).
  - Scene 4 (04 // RESULTS): Concrete workflow steps, checklist, or ROI/growth comparison.
  - Scene 5 (05 // ENGAGE): Tell viewers to comment the exact `cta_keyword` (e.g. "Comment karo 'AUDIT'") to get a free audit/demo link in DM.
  - Scene 6 (06 // CONTACT): Branded CTA mentioning {BRAND_NAME} and calling/WhatsApping {BRAND_PHONE} today.
- Write `voiceover_hindi` and `subtitle_chunks` in natural **Devanagari Hindi + English tech words** (e.g. "क्या आपकी *Website* Google पर *NOT FOUND* दिखती है?").
- Keep total voiceover across all 6 scenes crisp (~38 to 48 seconds total)."""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    resp = requests.post(
        url,
        json={
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.88},
        },
        timeout=90,
    )
    resp.raise_for_status()
    raw = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
    return json.loads(raw)


def _tts_single_clip(text: str, out_mp3: Path) -> None:
    """Generates a single Hindi+English voiceover clip via Gemini TTS with edge-tts fallback."""
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    gemini_voice = os.environ.get("GEMINI_TTS_VOICE", "Puck" if VOICE_GENDER == "male" else "Kore")
    tts_models = [
        os.environ.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-tts"),
        "gemini-3.8-flash-lite-tts",
    ]

    if api_key and os.environ.get("USE_EDGE_ONLY", "").lower() != "true":
        for model in tts_models:
            try:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
                payload = {
                    "contents": [{"parts": [{"text": text}]}],
                    "generationConfig": {
                        "responseModalities": ["AUDIO"],
                        "speechConfig": {
                            "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": gemini_voice}}
                        },
                    },
                }
                resp = requests.post(url, json=payload, timeout=90)
                if resp.status_code != 200:
                    continue
                part = resp.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
                audio_bytes = base64.b64decode(part["data"])
                mime = (part.get("mimeType") or "").lower()
                raw_path = out_mp3.with_suffix(".wav" if "wav" in mime else ".pcm")
                raw_path.write_bytes(audio_bytes)
                if "wav" in mime:
                    cmd = ["ffmpeg", "-y", "-i", str(raw_path), "-codec:a", "libmp3lame", "-b:a", "192k", str(out_mp3)]
                else:
                    cmd = ["ffmpeg", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(raw_path), "-codec:a", "libmp3lame", "-b:a", "192k", str(out_mp3)]
                subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                raw_path.unlink(missing_ok=True)
                return
            except Exception:
                continue

    edge_voice = os.environ.get(
        "EDGE_TTS_VOICE",
        "hi-IN-MadhurNeural" if VOICE_GENDER == "male" else "hi-IN-SwaraNeural",
    )
    subprocess.check_call(
        ["edge-tts", "--voice", edge_voice, "--rate=+6%", "--text", text, "--write-media", str(out_mp3)],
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
    """Generates per-scene audio clips, stitches them with crisp 0.16s pauses into vo.wav (48kHz stereo),
    and produces mathematically exact timing.json & sfx.json."""
    clips_dir = proj / "clips"
    clips_dir.mkdir(parents=True, exist_ok=True)
    pause_s = 0.16
    pause_wav = clips_dir / "pause.wav"
    subprocess.check_call(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo", "-t", str(pause_s), str(pause_wav)],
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
        # Convert to 48kHz stereo WAV & trim leading/trailing dead silence
        subprocess.check_call(
            [
                "ffmpeg", "-y", "-i", str(mp3),
                "-af", "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-42dB",
                "-ar", "48000", "-ac", "2", str(wav),
            ],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        dur = _probe_duration(wav)
        start_s = cursor
        end_s = cursor + dur

        # Distribute subtitle chunks proportionally by character count within this scene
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
        sfx_events.append({"t": round(start_s + 0.15, 3), "type": "pop" if i < len(plan["scenes"]) - 1 else "ding", "gain": 0.075})

        concat_list.append(f"file '{wav.resolve()}'")
        concat_list.append(f"file '{pause_wav.resolve()}'")
        cursor = end_s + pause_s

    # Add 0.8s breathing tail on brand outro
    tail_wav = clips_dir / "tail.wav"
    subprocess.check_call(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "0.8", str(tail_wav)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    concat_list.append(f"file '{tail_wav.resolve()}'")
    total_dur = cursor + 0.8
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


def run_once(dry_run: bool = False) -> dict:
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S_") + uuid.uuid4().hex[:6]
    proj = BASE_DIR / "runs" / run_id
    proj.mkdir(parents=True, exist_ok=True)

    print(f"[{run_id}] 1/6 AI Creative Director designing fresh topic, theme & script...")
    used_topics = _load_list(TOPICS_FILE)
    used_themes = _load_list(THEMES_FILE)
    plan = generate_creative_brief(used_topics, used_themes)
    (proj / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    theme_name = plan.get("visual_direction", {}).get("theme_name", "Custom AI Theme")
    print(f"[{run_id}] Topic: {plan['topic']} | Theme: {theme_name} | CTA Keyword: {plan['cta_keyword']}")

    print(f"[{run_id}] 2/6 Generating per-scene voiceover & exact millisecond timing...")
    timing = generate_voiceover_and_timing(plan, proj)
    print(f"[{run_id}] Audio ready: {timing['duration_s']:.2f}s ({timing['n_frames']} frames @ 30fps)")

    print(f"[{run_id}] 3/6 Mixing upbeat 118-BPM sidechain-ducked BGM + synced SFX...")
    subprocess.check_call([sys.executable, str(BASE_DIR / "make_music_mix.py"), str(proj)])

    print(f"[{run_id}] 4/6 AI Motion-Graphics Coder writing custom 1080x1920 HTML/CSS/SVG...")
    html_path = proj / "reel.html"
    use_fallback = False
    try:
        html_code = generate_html_reel(plan, timing, BRAND_NAME, BRAND_PHONE, BRAND_HANDLE)
        html_path.write_text(html_code, encoding="utf-8")
        ok, msg = verify_html_reel(html_path, timing["duration_s"])
        if not ok:
            print(f"[{run_id}] Smoke test caught issue ({msg}) -> asking AI to auto-repair...")
            repaired = repair_html_reel(html_code, msg)
            html_path.write_text(repaired, encoding="utf-8")
            ok2, msg2 = verify_html_reel(html_path, timing["duration_s"])
            if not ok2:
                print(f"[{run_id}] Repair still failed ({msg2}) -> switching to Dynamic Multi-Theme Engine...")
                use_fallback = True
            else:
                print(f"[{run_id}] AI self-repaired HTML passed verification!")
        else:
            print(f"[{run_id}] AI custom HTML passed verification!")
    except Exception as e:
        print(f"[{run_id}] AI HTML generation error ({e}) -> switching to Dynamic Multi-Theme Engine...")
        use_fallback = True

    if use_fallback:
        fb_html = build_fallback_html(plan, timing, BRAND_NAME, BRAND_PHONE, BRAND_HANDLE)
        html_path.write_text(fb_html, encoding="utf-8")

    print(f"[{run_id}] 5/6 Rendering 1080x1920 30fps MP4 via Playwright Chromium + FFmpeg...")
    final_mp4 = proj / "out" / "final.mp4"
    render_html_to_mp4(html_path, proj / "mix.wav", final_mp4, timing["n_frames"], fps=30)

    if dry_run:
        print(f"[{run_id}] DRY RUN complete! Preview MP4 saved at: {final_mp4}")
        return {"run_id": run_id, "topic": plan["topic"], "theme": theme_name, "local_mp4": str(final_mp4)}

    print(f"[{run_id}] 6/6 Uploading MP4 to Hostinger FTP & publishing live to Instagram...")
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
    run_once(dry_run=dry)
