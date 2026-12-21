# saddu-auto-reels

Autonomous Python and Remotion pipeline for generating, rendering, and publishing vertical short-form Reels (1080x1920) on a schedule using GitHub Actions.

## Overview

`saddu-auto-reels` automates the end-to-end creation and distribution of short-form business and tech video reels:

- **Topic & Content Planning**: Uses a 30-day content calendar (`content_calendar.py`, `content_calendar_30d.json`) and trend discovery (`trend_hunter.py`), while tracking rotation state across `used_topics.json`, `used_themes.json`, and `used_worlds.json`.
- **Dynamic Visual & Motion Rendering**:
  - Generates animated 1080x1920 HTML/CSS/SVG reels (`html_generator.py`, `dynamic_scenes.py`, `infinite_canvas_builder.py`) and renders them via headless Playwright (`render_html_reel.py`).
  - Includes a Remotion rendering studio (`remotion_studio/`, `remotion_renderer.py`) and fallback builder (`fallback_reel_builder.py`) so scheduled runs recover gracefully.
- **Audio & Assets**: Generates per-scene voiceovers using hybrid TTS (Google Gemini TTS with Microsoft `edge-tts` fallback), mixes background music and SFX (`make_music_mix.py`), builds branded covers (`cover_generator.py`), and includes icon/asset helpers (`icon_library.py`, `assets/`).
- **Automated Publishing & Analytics**:
  - Uploads rendered videos via FTP and publishes to Instagram Reels using the Meta Graph API (`instagram_publisher.py`).
  - Includes cross-posting (`social_cross_poster.py`) and Instagram analytics auditing (`ig_analytics_auditor.py`, `ig_audit_report.json`).
- **GitHub Actions Autopilot**: Scheduled workflows in `.github/workflows/` support dry-run testing (with downloadable MP4 artifacts) and automated daily publishing without requiring dedicated cloud servers.

## Repository Structure

| Path | Description |
| --- | --- |
| `auto_pipeline.py` | Main orchestration script for generation, rendering, upload, and publishing |
| `content_calendar.py` / `content_calendar_30d.json` | 30-day rolling content schedule |
| `trend_hunter.py` | Topic discovery with API fallback handling |
| `html_generator.py` / `render_html_reel.py` | Dynamic HTML/CSS/SVG reel builder and Playwright renderer |
| `remotion_studio/` / `remotion_renderer.py` | Remotion project and Python rendering bridge |
| `dynamic_scenes.py` / `infinite_canvas_builder.py` | Scene composition engines |
| `fallback_reel_builder.py` | Fallback renderer when primary generation encounters errors |
| `make_music_mix.py` | Background music and sound effects mixer |
| `cover_generator.py` | Branded cover/thumbnail generator |
| `instagram_publisher.py` | Meta Graph API publisher for Instagram Reels |
| `social_cross_poster.py` | Multi-platform cross-posting module |
| `ig_analytics_auditor.py` | Instagram performance auditing utility |
| `.github/workflows/` | Scheduled GitHub Actions automation |
| `STEP_BY_STEP_SETUP.md` | Detailed setup instructions (Hindi/Hinglish) |
| `UPGRADE_GUIDE.md` | Notes on the v2 HTML/CSS/SVG + Playwright studio architecture |

## Requirements

Python dependencies (see `requirements.txt`):

- `requests>=2.31.0`
- `python-dotenv>=1.0.1`
- `numpy>=1.26.0`
- `scipy>=1.11.0`
- `Pillow>=10.2.0`
- `edge-tts>=6.1.12`
- `playwright>=1.48.0`

## Quick Start

1. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

2. **Configure GitHub Secrets** (for Actions automation)

   Add the following secrets under **Settings → Secrets and variables → Actions**:

   - `GEMINI_API_KEY` — Google AI Studio API key
   - `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID` — optional ElevenLabs voice settings
   - `FTP_HOST`, `FTP_PORT`, `FTP_USER`, `FTP_PASS`, `FTP_REMOTE_DIR` — hosting target for rendered videos
   - `PUBLIC_REELS_URL` — public base URL serving uploaded reels
   - `IG_USER_ID`, `IG_ACCESS_TOKEN` — Instagram Business Graph API credentials

3. **Run a dry-run workflow**

   Go to **Actions**, select the Reels workflow, and trigger **Run workflow** with `dry_run: true` to verify the rendered MP4 artifact before enabling live posting.

See [`STEP_BY_STEP_SETUP.md`](STEP_BY_STEP_SETUP.md) and [`UPGRADE_GUIDE.md`](UPGRADE_GUIDE.md) for additional setup details.

## Maintainer

Maintained by [@saddus786](https://github.com/saddus786).
