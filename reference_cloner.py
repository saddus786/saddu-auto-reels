"""Reference Reel Cloner & Brand-Swapper (100% Free on GEMINI_API_KEY + FFmpeg):
Takes any reference MP4 URL (e.g. uploaded to Hostinger /reels/ref.mp4 or direct video URL):
1. Downloads the reference MP4 & extracts its audio track via FFmpeg
2. Uses Gemini 3.5 Flash multimodal audio+video analysis to:
   - Detect the closest matching Visual World (1 of 8 Remotion Studios)
   - Transcribe the spoken script scene-by-scene and automatically swap any competitor
     brand name, handle, or phone number -> Saddu.com / @saddu.com / 9953646502
3. Supports two modes:
   - 'rebrand_saddu_voice' (Default): Speaks the rebranded script in Saddu.com's Excited Voice (Aoede)
   - 'keep_reference_audio': Uses the extracted audio directly with Saddu.com visuals, HUD & subtitles."""
import os
import re
import json
import base64
import subprocess
from pathlib import Path
import requests


def download_and_extract_reference(ref_url: str, proj: Path) -> tuple[Path, Path]:
    ref_mp4 = proj / "ref_input.mp4"
    ref_mp3 = proj / "ref_audio.mp3"
    print(f"[RefCloner] Downloading reference Reel: {ref_url}")
    r = requests.get(ref_url, stream=True, timeout=120, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status()
    with open(ref_mp4, "wb") as f:
        for chunk in r.iter_content(chunk_size=65536):
            if chunk:
                f.write(chunk)
    subprocess.check_call(
        ["ffmpeg", "-y", "-i", str(ref_mp4), "-vn", "-acodec", "libmp3lame", "-b:a", "128k", str(ref_mp3)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"[RefCloner] Extracted audio -> {ref_mp3.name} ({ref_mp3.stat().st_size // 1024} KB)")
    return ref_mp4, ref_mp3


def analyze_reference_reel_to_plan(
    ref_mp3: Path,
    brand_name: str,
    brand_phone: str,
    brand_handle: str,
) -> dict:
    api_key = os.environ["GEMINI_API_KEY"].strip()
    audio_b64 = base64.b64encode(ref_mp3.read_bytes()).decode("ascii")

    prompt = f"""Listen carefully to this reference Reel audio and reverse-engineer it into a 6-scene high-converting Reel plan **100% rebranded for {brand_name}** (Phone/WhatsApp: {brand_phone}, Handle: {brand_handle}).

CRITICAL REBRANDING RULES:
- Keep the EXACT same hook energy, pacing, structure, and viral persuasion flow as the reference audio!
- REPLACE any competitor brand name, person name, handle, or phone number (e.g. Blizmatt, Tech Sakha, SAG Media, ChatVerse, @professor.dot, @mitrajit_22, etc.) with **{brand_name}**, **{brand_handle}**, and **{brand_phone}**!
- Choose the closest matching `recommended_world` from:
  `pastel_viral_mesh | dark_neon_saas | blueprint_whatsapp | google_search_radar | isometric_invoice | workflow_radar_matrix | editorial_grid_3d | dynamic_storyboard`

Return STRICT JSON only:
{{
  "topic": "Short 3-5 word topic title",
  "service_category": "Website Dev | WhatsApp Automation | Custom CRM | SEO & AI Search | Mobile App | Digital Marketing",
  "cta_keyword": "ONE_WORD_UPPERCASE_KEYWORD",
  "recommended_world": "one of the 8 worlds above",
  "visual_direction": {{"theme_name": "Cloned Viral Style", "is_dark": false, "accent_primary": "#2563eb", "accent_secondary": "#10b981"}},
  "scenes": [
    {{
      "tag": "01",
      "headline": "Short 3-5 word punchy headline",
      "voiceover_hindi": "Exact rebranded Hindi Devanagari + English tech words sentence",
      "subtitle_chunks": ["Chunk 1 with *highlight*", "Chunk 2 with *highlight*"],
      "ui_items": ["Label 1", "Label 2", "Label 3"]
    }}
  ],
  "caption": "SEO-optimized Hinglish caption for {brand_name} ({brand_phone}) with 12 Indian B2B hashtags."
}}"""

    for m in ["gemini-3.5-flash", "gemini-3.5-flash-lite"]:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
            resp = requests.post(
                url,
                json={
                    "contents": [{
                        "parts": [
                            {"inlineData": {"mimeType": "audio/mp3", "data": audio_b64}},
                            {"text": prompt},
                        ]
                    }],
                    "generationConfig": {"responseMimeType": "application/json", "temperature": 0.4},
                },
                timeout=120,
            )
            if resp.status_code != 200:
                print(f"[RefCloner] {m} HTTP {resp.status_code}")
                continue
            raw = resp.json()["candidates"][0]["content"]["parts"][0]["text"]
            data = json.loads(raw)
            print(f"[RefCloner] Analyzed & rebranded reference Reel -> World: {data.get('recommended_world')}")
            return data
        except Exception as e:
            print(f"[RefCloner] {m} error: {e}")
    raise RuntimeError("Reference Reel analysis failed across Gemini models.")


def build_timing_from_reference_audio(ref_mp3: Path, plan: dict, proj: Path) -> dict:
    """Uses extracted reference audio directly as vo.wav and aligns scenes/chunks proportionally."""
    vo_wav = proj / "vo.wav"
    subprocess.check_call(
        ["ffmpeg", "-y", "-i", str(ref_mp3), "-ar", "48000", "-ac", "2", str(vo_wav)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    dur_s = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(vo_wav)],
        text=True,
    ).strip())

    scenes = plan.get("scenes", [])
    weights = [max(10, len(sc.get("voiceover_hindi", ""))) for sc in scenes]
    tot_w = max(1, sum(weights))
    cursor = 0.0
    scenes_timing, sent_bounds, sfx_events = [], [], []
    for i, (sc, w) in enumerate(zip(scenes, weights)):
        sdur = dur_s * (w / tot_w)
        s0, s1 = cursor, cursor + sdur
        raw_chunks = sc.get("subtitle_chunks") or [sc.get("voiceover_hindi", "")]
        cw = [max(4, len(c.replace("*", ""))) for c in raw_chunks]
        ctot = max(1, sum(cw))
        c_cur, chunks_timed = s0, []
        for ch_txt, c_w in zip(raw_chunks, cw):
            cd = sdur * (c_w / ctot)
            chunks_timed.append({"text": ch_txt, "start_s": round(c_cur, 3), "end_s": round(c_cur + cd, 3)})
            c_cur += cd
        scenes_timing.append({"index": i, "start_s": round(s0, 3), "end_s": round(s1, 3), "duration_s": round(sdur, 3), "chunks": chunks_timed})
        sent_bounds.append([round(s0, 3), round(s1, 3)])
        if i > 0:
            sfx_events.append({"t": round(max(0.0, s0 - 0.08), 3), "type": "whoosh", "gain": 0.05})
        cursor = s1

    timing = {"fps": 30, "duration_s": round(dur_s, 3), "n_frames": int(round(dur_s * 30)), "sent": sent_bounds, "scenes": scenes_timing}
    (proj / "timing.json").write_text(json.dumps(timing, ensure_ascii=False, indent=2), encoding="utf-8")
    (proj / "sfx.json").write_text(json.dumps({"events": sfx_events}, indent=2), encoding="utf-8")
    return timing
