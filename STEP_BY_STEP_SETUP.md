# Saddu.com Zero-Credit-Card Auto-Reels Setup Guide (GitHub Actions + Hostinger)

Is package mein **sab kuch already included hai** (video engine + Poppins/Lora fonts + 3D luxury template + upbeat BGM mixer + GitHub Actions workflow + Hostinger FTP uploader + Instagram Reels publisher).

## Step 1: GitHub Par Private Repo Banayein (1 Minute)
1. [github.com](https://github.com) par free account banayein (koi credit card nahi lagta).
2. Top-right **+** icon → **New repository** click karein.
3. Repository name: `saddu-auto-reels`
4. Visibility: **Private** select karein → **Create repository**.

## Step 2: Is ZIP Ki Saari Files Upload Karein (1 Minute)
Is ZIP ko apne computer par unzip karein, phir repo mein upload/push karein:
```bash
cd saddu_github_actions_reels
git init
git add .
git commit -m "Initial Saddu.com auto-reels setup"
git branch -M main
git remote add origin https://github.com/<YOUR_USERNAME>/saddu-auto-reels.git
git push -u origin main
```
*(Note: `.github/workflows/auto_reels.yml` hidden folder ke andar hai—`git push` se automatically upload ho jayegi!)*

## Step 3: GitHub Secrets Add Karein (2 Minutes)
Apne repo mein jaayein: **Settings → Secrets and variables → Actions → New repository secret** aur ye 9 secrets add karein:

| Secret Name | Kahan Se Milega |
|---|---|
| `GEMINI_API_KEY` | [Google AI Studio](https://aistudio.google.com/apikey) se free/Pro API key |
| `ELEVENLABS_API_KEY` | ElevenLabs Dashboard → Profile → API Keys |
| `ELEVENLABS_VOICE_ID` | ElevenLabs → Voices → apni pasand ki voice (Anika/Aarush) ki ID copy karein |
| `FTP_HOST` | Hostinger hPanel → Files → FTP Accounts → FTP IP / Hostname |
| `FTP_PORT` | `21` |
| `FTP_USER` | Hostinger hPanel → FTP Username |
| `FTP_PASS` | Hostinger hPanel → FTP Password |
| `FTP_REMOTE_DIR` | `/public_html/reels` (ya jahan aapka `saddu.com` folder hai) |
| `PUBLIC_REELS_URL` | `https://saddu.com/reels` |
| `IG_USER_ID` | Aapke Instagram Business Account ki numeric ID ([Meta Docs](https://developers.facebook.com/documentation/instagram-platform/content-publishing)) |
| `IG_ACCESS_TOKEN` | Long-lived Meta Graph API Access Token (`instagram_business_basic` + `instagram_business_content_publish`) |

## Step 4: Pehla Test Run Karein (Dry Run — Bina Instagram Post Kiye)
1. GitHub repo mein **Actions** tab kholein → **Saddu.com Auto Reels** par click karein.
2. **Run workflow** button dabayein → `dry_run` ko **`true`** rakhein → **Run workflow** click karein.
3. ~3 minute mein run green tick ho jayega. Neeche **Artifacts → `latest-saddu-reel`** par click kar ke apna rendered MP4 download kar ke dekh lein!

## Step 5: Live Autopilot Chalu!
* Test video pasand aane ke baad **Run workflow** → `dry_run: false` karke pehli live reel Instagram par post karein.
* Uske baad `.github/workflows/auto_reels.yml` apne aap **roz 2 reels (11:00 AM & 6:00 PM IST)** generate aur Instagram par post karta rahega!
* Roz 4 reels karne ke liye `.github/workflows/auto_reels.yml` mein cron line ko `'30 3,7,11,15 * * *'` kar dein.
