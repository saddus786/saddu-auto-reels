"""Instagram Reels Official Content Publishing API Client (Meta Graph API).
Docs: https://developers.facebook.com/documentation/instagram-platform/content-publishing
"""
import os
import time
import requests

GRAPH_BASE = "https://graph.facebook.com/v22.0"


class InstagramReelsPublisher:
    def __init__(self, ig_user_id: str | None = None, access_token: str | None = None):
        self.ig_user_id = (ig_user_id or os.environ.get("IG_USER_ID", "")).strip()
        self.access_token = (access_token or os.environ.get("IG_ACCESS_TOKEN", "")).strip()
        if not self.ig_user_id or not self.access_token:
            raise RuntimeError("Missing IG_USER_ID or IG_ACCESS_TOKEN")

    def validate_token(self) -> tuple[bool, str, bool]:
        """Fast pre-flight token check (<1s) so expired Meta tokens fail immediately without wasting render minutes.
        Returns (ok, message, is_auth_error)."""
        url = f"{GRAPH_BASE}/{self.ig_user_id}"
        try:
            resp = requests.get(
                url,
                params={"fields": "id,username", "access_token": self.access_token},
                timeout=20,
            )
            if resp.status_code == 200:
                uname = resp.json().get("username") or self.ig_user_id
                return True, f"Valid IG token (@{uname})", False
            body = resp.text[:350]
            is_auth = resp.status_code in (400, 401) and (
                '"code":190' in body or "OAuthException" in body or "access token" in body.lower()
            )
            return False, f"HTTP {resp.status_code}: {body}", is_auth
        except Exception as e:
            return False, f"Network check error: {e}", False

    def check_daily_quota(self) -> dict:
        url = f"{GRAPH_BASE}/{self.ig_user_id}/content_publishing_limit"
        try:
            resp = requests.get(url, params={"fields": "config,quota_usage", "access_token": self.access_token}, timeout=30)
            if resp.status_code != 200:
                print(f"[IG Quota] Non-fatal HTTP {resp.status_code}: {resp.text[:250]}")
                return {"used": 0, "total": 50}
            data = resp.json().get("data", [{}])[0]
            return {"used": data.get("quota_usage", 0), "total": data.get("config", {}).get("quota_total", 50)}
        except Exception as e:
            print(f"[IG Quota] Skipped ({e})")
            return {"used": 0, "total": 50}

    def create_reel_container(self, video_url: str, caption: str, share_to_feed: bool = True, cover_url: str | None = None) -> str:
        """Step 1: Create an IG Media Container for a Reel from a public HTTPS video_url."""
        url = f"{GRAPH_BASE}/{self.ig_user_id}/media"
        payload = {
            "media_type": "REELS",
            "video_url": video_url,
            "caption": caption,
            "share_to_feed": str(share_to_feed).lower(),
            "access_token": self.access_token,
        }
        if cover_url:
            payload["cover_url"] = cover_url
        resp = requests.post(url, data=payload, timeout=60)
        if resp.status_code != 200:
            raise RuntimeError(f"IG /media error {resp.status_code}: {resp.text}")
        container_id = resp.json().get("id")
        if not container_id:
            raise RuntimeError(f"Failed to create IG container: {resp.text}")
        return container_id

    def wait_for_processing(self, container_id: str, max_wait_s: int = 300, poll_s: int = 10) -> str:
        """Step 2: Poll container status until Meta finishes video transcoding."""
        url = f"{GRAPH_BASE}/{container_id}"
        deadline = time.time() + max_wait_s
        while time.time() < deadline:
            resp = requests.get(
                url,
                params={"fields": "status_code,status", "access_token": self.access_token},
                timeout=30,
            )
            resp.raise_for_status()
            body = resp.json()
            status = body.get("status_code", "UNKNOWN")
            if status == "FINISHED":
                return status
            if status in ("ERROR", "EXPIRED"):
                raise RuntimeError(f"IG container processing failed ({status}): {body}")
            time.sleep(poll_s)
        raise TimeoutError(f"IG container {container_id} did not finish within {max_wait_s}s")

    def publish_container(self, container_id: str) -> str:
        """Step 3: Publish the processed container live to Instagram Reels."""
        url = f"{GRAPH_BASE}/{self.ig_user_id}/media_publish"
        resp = requests.post(
            url,
            data={"creation_id": container_id, "access_token": self.access_token},
            timeout=60,
        )
        if resp.status_code != 200:
            raise RuntimeError(f"IG /media_publish error {resp.status_code}: {resp.text}")
        media_id = resp.json().get("id")
        if not media_id:
            raise RuntimeError(f"Failed to publish IG container: {resp.text}")
        return media_id

    def publish_reel(self, video_url: str, caption: str, share_to_feed: bool = True, cover_url: str | None = None) -> dict:
        """Full 3-step Reel publish flow with quota check."""
        quota = self.check_daily_quota()
        if quota["used"] >= quota["total"]:
            raise RuntimeError(f"Daily Instagram API quota reached ({quota['used']}/{quota['total']})")

        container_id = self.create_reel_container(video_url, caption, share_to_feed=share_to_feed, cover_url=cover_url)
        self.wait_for_processing(container_id)
        media_id = self.publish_container(container_id)
        return {"media_id": media_id, "container_id": container_id, "quota": quota}


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("Usage: python3 instagram_publisher.py <PUBLIC_MP4_URL> <CAPTION>")
        sys.exit(1)
    pub = InstagramReelsPublisher()
    res = pub.publish_reel(sys.argv[1], sys.argv[2])
    print("Published successfully:", res)
