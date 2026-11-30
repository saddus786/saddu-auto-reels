"""Zero-Credit-Card Saddu.com Auto-Reels Pipeline (GitHub Actions + Hostinger FTP + Instagram API):
1. Generates a unique Hindi/Hinglish topic + script + scene plan + IG caption via Gemini API
2. Generates Hindi voiceover MP3 via ElevenLabs API
3. Aligns voiceover + mixes upbeat 118-BPM ducked BGM & SFX
4. Renders 1080x1920 vertical 3D luxury MP4 using bundled tech-sakha-video-studio engine
5. Uploads MP4 directly to Hostinger via FTP (no Cloudflare R2 / AWS card needed!)
6. Publishes Reel live to Instagram via official Meta Content Publishing API
"""
import os
import sys
import json
import uuid
import shutil
import ftplib
import subprocess
from pathlib import Path
from datetime import datetime
import requests
from dotenv import load_dotenv
from instagram_publisher import InstagramReelsPublisher

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
HISTORY_FILE = BASE_DIR / "used_topics.json"
SKILL_DIR = Path(os.environ.get("SKILL_DIR", str(BASE_DIR / "tech-sakha-video-studio")))
BRAND_NAME = os.environ.get("BRAND_NAME", "Saddu.com")
BRAND_PHONE = os.environ.get("BRAND_PHONE", "9953646502")
NICHE = os.environ.get("CONTENT_NICHE", "Website Development, E-Commerce, SEO & Digital Growth for Indian Businesses")
CUSTOM_TOPIC = os.environ.get("CUSTOM_TOPIC", "").strip()


def load_used_topics() -> list[str]:
    if HISTORY_FILE.exists():
        return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    return []


def save_used_topic(topic: str) -> None:
    topics = load_used_topics()
    topics.append(topic)
    HISTORY_FILE.write_text(json.dumps(topics[-200:], ensure_ascii=False, indent=2), encoding="utf-8")


def generate_topic_and_script(used_topics: list[str]) -> dict:
    """Calls Gemini REST API to generate a fresh, non-repeating Hindi script + Hinglish subtitles + visual plan."""
    api_key = os.environ["GEMINI_API_KEY"]
    model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
    avoid = ", ".join(used_topics[-25:]) or "None yet"
    topic_instruction = (
        f"Use this exact topic: {CUSTOM_TOPIC}."
        if CUSTOM_TOPIC
        else f"Pick a fresh, high-shareable, value-first topic in this niche: {NICHE}. Avoid repeating: {avoid}."
    )

    prompt = f"""Create a high-converting 40-50 second Instagram Reel script in Hindi for {BRAND_NAME} (Phone: {BRAND_PHONE}).
{topic_instruction}

Return STRICT JSON only (no markdown fences) with this exact schema:
{{
  "topic": "Short unique topic title in English",
  "hook_badge": "2-3 WORD UPPERCASE BADGE",
  "hook_title": "Short punchy Hinglish hook (3-5 words)",
  "sentences": [
    "Sentence 1 in Devanagari Hindi (Scroll-stopping Hook)",
    "Sentence 2 in Devanagari Hindi (Pain point / Problem)",
    "Sentence 3 in Devanagari Hindi (Solution with {BRAND_NAME})",
    "Sentence 4 in Devanagari Hindi (3 Key Benefits)",
    "Sentence 5 in Devanagari Hindi (Growth / Result)",
    "Sentence 6 in Devanagari Hindi (CTA with {BRAND_NAME} and {BRAND_PHONE})"
  ],
  "subs": [
    "Clause 1 | *keyword* clause 2",
    "Clause 1 | *keyword* clause 2",
    "Clause 1 | *{BRAND_NAME}* clause 2",
    "*Benefit 1*, *Benefit 2* | aur *Benefit 3*!",
    "Clause 1 | *Growth* clause 2",
    "Visit *{BRAND_NAME}* | ya call *{BRAND_PHONE}*!"
  ],
  "card_bullets": [
    ["Short Title 1", "Short subtitle 1"],
    ["Short Title 2", "Short subtitle 2"],
    ["Short Title 3", "Short subtitle 3"]
  ],
  "caption": "Engaging Instagram Reel caption in Hinglish with CTA ({BRAND_NAME}, {BRAND_PHONE}) and 6-8 relevant hashtags."
}}
Ensure len(sentences) == 6 and len(subs) == 6. Do not use em-dashes or special unicode symbols in subs."""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    resp = requests.post(
        url,
        json={
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.85},
        },
        timeout=60,
    )
    resp.raise_for_status()
    raw = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
    return json.loads(raw)


def generate_voiceover(script_text: str, out_mp3: Path) -> None:
    """Generates punchy Hindi voiceover MP3 via ElevenLabs API."""
    api_key = os.environ["ELEVENLABS_API_KEY"]
    voice_id = os.environ["ELEVENLABS_VOICE_ID"]
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    resp = requests.post(
        url,
        headers={"xi-api-key": api_key, "Content-Type": "application/json", "Accept": "audio/mpeg"},
        json={
            "text": script_text,
            "model_id": os.environ.get("ELEVENLABS_MODEL_ID", "eleven_v3"),
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.75},
        },
        timeout=120,
    )
    resp.raise_for_status()
    out_mp3.write_bytes(resp.content)


def upload_to_hostinger_ftp(local_mp4: Path, filename: str) -> str:
    """Uploads rendered MP4 directly to your existing Hostinger account via FTP and returns its public HTTPS URL."""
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

    # Ensure remote directory exists (e.g. public_html/reels)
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

    print(f"[{run_id}] 1/6 Generating fresh topic & script...")
    used = load_used_topics()
    plan = generate_topic_and_script(used)
    (proj / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    (proj / "script.txt").write_text("\n".join(plan["sentences"]) + "\n", encoding="utf-8")
    (proj / "subs.txt").write_text("\n".join(plan["subs"]) + "\n", encoding="utf-8")
    (proj / "config.json").write_text(
        json.dumps({"format": "vertical", "fps": 30, "recordings": {}, "palette": "palette.json", "pip": []}, indent=2),
        encoding="utf-8",
    )
    (proj / "brand.json").write_text(
        json.dumps({"name": BRAND_NAME, "phone": BRAND_PHONE, "cta": "Aaj hi sampark karein"}, indent=2),
        encoding="utf-8",
    )
    shutil.copy(BASE_DIR / "palette_3d_luxury.json", proj / "palette.json")
    shutil.copy(BASE_DIR / "dynamic_scenes.py", proj / "scenes.py")

    print(f"[{run_id}] 2/6 Generating voiceover for topic: {plan['topic']}...")
    generate_voiceover("\n\n".join(plan["sentences"]), proj / "vo.mp3")

    print(f"[{run_id}] 3/6 Aligning voiceover & mixing upbeat 118-BPM BGM + SFX...")
    subprocess.check_call([
        sys.executable, str(SKILL_DIR / "scripts" / "align_vo.py"),
        "--audio", str(proj / "vo.mp3"),
        "--script", str(proj / "script.txt"),
        "--subs", str(proj / "subs.txt"),
        "--project", str(proj),
    ])
    subprocess.check_call([sys.executable, str(BASE_DIR / "make_music_mix.py"), str(proj)])

    print(f"[{run_id}] 4/6 Rendering 1080x1920 3D Luxury MP4...")
    subprocess.check_call([sys.executable, str(SKILL_DIR / "scripts" / "render.py"), str(proj), "render"])
    subprocess.check_call([sys.executable, str(SKILL_DIR / "scripts" / "render.py"), str(proj), "mux"])
    final_mp4 = proj / "out" / "final.mp4"

    if dry_run:
        print(f"[{run_id}] DRY RUN complete! Preview MP4 saved at: {final_mp4}")
        return {"run_id": run_id, "topic": plan["topic"], "local_mp4": str(final_mp4)}

    print(f"[{run_id}] 5/6 Uploading MP4 to Hostinger via FTP...")
    video_url = upload_to_hostinger_ftp(final_mp4, f"reel_{run_id}.mp4")
    print(f"[{run_id}] Public MP4 URL: {video_url}")

    print(f"[{run_id}] 6/6 Publishing Reel live to Instagram...")
    pub = InstagramReelsPublisher()
    result = pub.publish_reel(video_url=video_url, caption=plan["caption"])
    save_used_topic(plan["topic"])
    print(f"[{run_id}] LIVE ON INSTAGRAM! Media ID: {result['media_id']}")
    return {"run_id": run_id, "topic": plan["topic"], "video_url": video_url, **result}


if __name__ == "__main__":
    dry = "--dry-run" in sys.argv
    run_once(dry_run=dry)
