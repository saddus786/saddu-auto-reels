"""Multi-Platform Cross-Poster (Facebook Reels + YouTube Shorts):
Reuses the exact same rendered 1080x1920 MP4 for 3x organic reach with zero extra render time.
Gracefully skips any platform whose optional GitHub Secrets are not yet configured."""
import os
import json
from pathlib import Path
import requests

GRAPH_BASE = "https://graph.facebook.com/v22.0"


def publish_facebook_reel(video_url: str, caption: str, local_mp4: Path | None = None) -> dict | None:
    """Publishes Reel to a Facebook Page via Meta Page Reels API (optional secrets: FB_PAGE_ID, FB_PAGE_ACCESS_TOKEN)."""
    page_id = os.environ.get("FB_PAGE_ID", "").strip()
    token = os.environ.get("FB_PAGE_ACCESS_TOKEN", "").strip()
    if not page_id or not token:
        print("[CrossPost] FB_PAGE_ID / FB_PAGE_ACCESS_TOKEN not set — skipping Facebook Reels.")
        return None
    try:
        # Step 1: Initialize upload session
        r1 = requests.post(
            f"{GRAPH_BASE}/{page_id}/video_reels",
            data={"upload_phase": "start", "access_token": token},
            timeout=45,
        )
        r1.raise_for_status()
        d1 = r1.json()
        video_id = d1["video_id"]
        upload_url = d1.get("upload_url", f"https://rupload.facebook.com/video-upload/v22.0/{video_id}")

        if local_mp4 and local_mp4.exists():
            mp4_bytes = local_mp4.read_bytes()
            r2 = requests.post(
                upload_url,
                headers={"Authorization": f"OAuth {token}", "offset": "0", "file_size": str(len(mp4_bytes))},
                data=mp4_bytes,
                timeout=180,
            )
        else:
            r2 = requests.post(upload_url, headers={"Authorization": f"OAuth {token}", "file_url": video_url}, timeout=120)
        r2.raise_for_status()

        # Step 3: Publish Reel
        r3 = requests.post(
            f"{GRAPH_BASE}/{page_id}/video_reels",
            data={
                "upload_phase": "finish",
                "video_id": video_id,
                "video_state": "PUBLISHED",
                "description": caption,
                "access_token": token,
            },
            timeout=60,
        )
        r3.raise_for_status()
        print(f"[CrossPost] LIVE ON FACEBOOK REELS! Video ID: {video_id}")
        return {"platform": "facebook_reels", "video_id": video_id}
    except Exception as e:
        print(f"[CrossPost] Facebook Reels failed (non-blocking): {e}")
        return None


def publish_youtube_short(local_mp4: Path, title: str, description: str) -> dict | None:
    """Uploads vertical MP4 to YouTube Shorts via YouTube Data API v3 OAuth refresh token
    (optional secrets: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN)."""
    cid = os.environ.get("YT_CLIENT_ID", "").strip()
    csec = os.environ.get("YT_CLIENT_SECRET", "").strip()
    rtok = os.environ.get("YT_REFRESH_TOKEN", "").strip()
    if not (cid and csec and rtok):
        print("[CrossPost] YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN not set — skipping YouTube Shorts.")
        return None
    try:
        # Step 1: Refresh OAuth2 access token
        tr = requests.post(
            "https://oauth2.googleapis.com/token",
            data={
                "client_id": cid,
                "client_secret": csec,
                "refresh_token": rtok,
                "grant_type": "refresh_token",
            },
            timeout=30,
        )
        tr.raise_for_status()
        access_token = tr.json()["access_token"]

        # Step 2: Start resumable upload
        short_title = (title[:88] + " #Shorts") if "#shorts" not in title.lower() else title[:98]
        meta = {
            "snippet": {
                "title": short_title,
                "description": description + "\n\n#Shorts #SadduCom #BusinessAutomation",
                "tags": ["Shorts", "Saddu.com", "Manufacturers India", "Exporters India", "B2B CRM", "WhatsApp Automation", "Website Development India", "AI Voice Bot", "Business Automation", "SEO India"],
                "categoryId": "28",
            },
            "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False},
        }
        mp4_bytes = local_mp4.read_bytes()
        init = requests.post(
            "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
            headers={
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json; charset=UTF-8",
                "X-Upload-Content-Length": str(len(mp4_bytes)),
                "X-Upload-Content-Type": "video/mp4",
            },
            data=json.dumps(meta),
            timeout=45,
        )
        init.raise_for_status()
        upload_url = init.headers["Location"]

        # Step 3: Upload MP4 bytes
        up = requests.put(
            upload_url,
            headers={"Content-Type": "video/mp4", "Content-Length": str(len(mp4_bytes))},
            data=mp4_bytes,
            timeout=240,
        )
        up.raise_for_status()
        vid = up.json().get("id")
        print(f"[CrossPost] LIVE ON YOUTUBE SHORTS! Video ID: {vid} (https://youtube.com/shorts/{vid})")
        return {"platform": "youtube_shorts", "video_id": vid}
    except Exception as e:
        print(f"[CrossPost] YouTube Shorts failed (non-blocking): {e}")
        return None
