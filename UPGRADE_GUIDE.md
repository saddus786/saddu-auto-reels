# Saddu.com Autonomous AI Reel Studio v2 — Upgrade Guide

## What's New in v2 (Zero Fixed Template!)
- **AI Creative Director**: Every run picks a fresh business topic (Websites, WhatsApp/IG Automation, Custom CRM, SEO & AI Search, Digital Marketing) AND a **brand-new color theme & visual style** (tracks `used_topics.json` + `used_themes.json`).
- **AI Self-Coding Motion Engine**: Gemini writes a **100% custom 1080x1920 HTML/CSS/SVG animated Reel** tailored specifically to that voiceover (Live Google Search UI, WhatsApp Chat Simulation, CRM Pipelines, Checklists, Growth Charts, Comment-to-DM Box, Saddu.com Contact Card).
- **Auto-Verify + Auto-Repair**: Playwright tests `reel.html` before rendering — if there's any JS error, Gemini auto-repairs it (with a dynamic multi-theme fallback engine so GitHub Actions never fails).
- **Exact Per-Scene Audio Sync**: Hybrid free TTS (Google Gemini TTS + Microsoft `edge-tts` backup) generates each scene's clip cleanly for millisecond-exact visual & Devanagari+English subtitle sync.
- **Dual High-Converting CTA**: Comment keyword trigger (e.g. `"Comment 'AUDIT'"`) + branded **Saddu.com & 9953646502** end card.

## How to Upgrade Your Existing `saddus786/saddu-auto-reels` Repo (macOS Terminal)
1. Unzip `saddu_autonomous_reels_v2.zip` and copy all files into your local repo folder (replacing old files).
2. Run:
```bash
cd ~/Downloads/saddu_github_actions_reels
git add -A
git commit -m "feat: upgrade to Autonomous AI Reel Studio v2 (HTML/CSS/SVG + Playwright)"
git push origin main
```
3. Open **Actions → Saddu.com Autonomous AI Reels v2 → Run workflow (`dry_run: true`)**.
4. Your existing GitHub Secrets (`GEMINI_API_KEY`, `FTP_*`, `PUBLIC_REELS_URL`) work automatically — **no new secrets or credit cards needed!**
