"""Multi-Platform Cross-Poster (Facebook Reels + YouTube Shorts):
Reuses the exact same rendered 1080x1920 MP4 for 3x organic reach with zero extra render time.
Gracefully skips any platform whose optional GitHub Secrets are not yet configured."""
import os
import json
from pathlib import Path
import requests

GRAPH_BASE = "https://graph.facebook.com/v22.0"


def validate_fb_token() -> tuple[bool, str, bool]:
    """Fast pre-flight check for FB_PAGE_ID / FB_PAGE_ACCESS_TOKEN.
    Returns (ok, message, is_auth_error)."""
    page_id = os.environ.get("FB_PAGE_ID", "").strip()
    token = os.environ.get("FB_PAGE_ACCESS_TOKEN", "").strip()
    if not page_id or not token:
        return False, "FB_PAGE_ID / FB_PAGE_ACCESS_TOKEN not set", False
    try:
        r = requests.get(
            f"{GRAPH_BASE}/{page_id}",
            params={"fields": "id,name", "access_token": token},
            timeout=20,
        )
        if r.status_code == 200:
            return True, f"Valid FB Page token ({r.json().get('name') or page_id})", False
        body = r.text[:350]
        is_auth = r.status_code in (400, 401) and (
            '"code":190' in body or "OAuthException" in body or "access token" in body.lower()
        )
        return False, f"HTTP {r.status_code}: {body}", is_auth
    except Exception as e:
        return False, f"Network check error: {e}", False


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
        if r1.status_code != 200:
            raise RuntimeError(f"FB start error HTTP {r1.status_code}: {r1.text[:350]}")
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
        if r2.status_code != 200:
            raise RuntimeError(f"FB upload error HTTP {r2.status_code}: {r2.text[:350]}")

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
        if r3.status_code != 200:
            raise RuntimeError(f"FB finish error HTTP {r3.status_code}: {r3.text[:350]}")
        print(f"[CrossPost] LIVE ON FACEBOOK REELS! Video ID: {video_id}")
        return {"platform": "facebook_reels", "video_id": video_id}
    except Exception as e:
        print(f"[CrossPost] Facebook Reels failed (non-blocking): {e}")
        return None


def validate_yt_token() -> tuple[bool, str, bool]:
    """Fast pre-flight check for YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN.
    Returns (ok, message, is_auth_error)."""
    cid = os.environ.get("YT_CLIENT_ID", "").strip()
    csec = os.environ.get("YT_CLIENT_SECRET", "").strip()
    rtok = os.environ.get("YT_REFRESH_TOKEN", "").strip()
    if not (cid and csec and rtok):
        return False, "YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN not set", False
    try:
        tr = requests.post(
            "https://oauth2.googleapis.com/token",
            data={
                "client_id": cid,
                "client_secret": csec,
                "refresh_token": rtok,
                "grant_type": "refresh_token",
            },
            timeout=20,
        )
        if tr.status_code == 200 and tr.json().get("access_token"):
            return True, "Valid YouTube OAuth refresh token", False
        body = tr.text[:300]
        is_auth = tr.status_code in (400, 401) and (
            "invalid_grant" in body or "invalid_client" in body or "unauthorized_client" in body
        )
        return False, f"HTTP {tr.status_code}: {body}", is_auth
    except Exception as e:
        return False, f"Network check error: {e}", False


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
        if tr.status_code != 200:
            raise RuntimeError(f"YT OAuth refresh HTTP {tr.status_code}: {tr.text[:300]}")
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
        if init.status_code not in (200, 201):
            raise RuntimeError(f"YT init upload HTTP {init.status_code}: {init.text[:300]}")
        upload_url = init.headers["Location"]

        # Step 3: Upload MP4 bytes
        up = requests.put(
            upload_url,
            headers={"Content-Type": "video/mp4", "Content-Length": str(len(mp4_bytes))},
            data=mp4_bytes,
            timeout=240,
        )
        if up.status_code not in (200, 201):
            raise RuntimeError(f"YT upload HTTP {up.status_code}: {up.text[:300]}")
        vid = up.json().get("id")
        print(f"[CrossPost] LIVE ON YOUTUBE SHORTS! Video ID: {vid} (https://youtube.com/shorts/{vid})")
        return {"platform": "youtube_shorts", "video_id": vid}
    except Exception as e:
        print(f"[CrossPost] YouTube Shorts failed (non-blocking): {e}")
        return None
