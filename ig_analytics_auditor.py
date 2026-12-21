"""Autonomous Instagram Performance Auditor:
Calls Meta's official Instagram Media & Insights API to audit recent Reels (views, reach,
saves, shares, likes, comments, posting hour in IST), identifies winning topics & peak hours,
and feeds actionable recommendations directly back into the AI Creative Director."""
import os
import json
from pathlib import Path
from datetime import datetime, timedelta, timezone
import requests

GRAPH_BASE = "https://graph.facebook.com/v22.0"
IST = timezone(timedelta(hours=5, minutes=30))


def run_instagram_audit(out_path: Path, perf_log_path: Path | None = None) -> dict:
    """Audits recent published Instagram Reels and writes ig_audit_report.json."""
    ig_user_id = os.environ.get("IG_USER_ID", "").strip()
    token = os.environ.get("IG_ACCESS_TOKEN", "").strip()
    if not ig_user_id or not token:
        print("[IG Auditor] IG_USER_ID or IG_ACCESS_TOKEN not configured yet — skipping live audit.")
        if out_path.exists():
            return json.loads(out_path.read_text(encoding="utf-8"))
        return {}

    try:
        r = requests.get(
            f"{GRAPH_BASE}/{ig_user_id}/media",
            params={
                "fields": "id,caption,media_type,media_product_type,timestamp,like_count,comments_count,permalink",
                "limit": 25,
                "access_token": token,
            },
            timeout=30,
        )
        if r.status_code != 200:
            body = r.text[:300]
            if '"code":190' in body or "OAuthException" in body:
                print(
                    "[IG Auditor] [AUTH ALERT] IG_ACCESS_TOKEN expired/invalidated! "
                    "Regenerate a permanent System User Token in Meta Business Suite and update GitHub Secret IG_ACCESS_TOKEN. "
                    f"Details: {body}"
                )
            else:
                print(f"[IG Auditor] HTTP {r.status_code} fetching media list: {body}")
            if out_path.exists():
                return json.loads(out_path.read_text(encoding="utf-8"))
            return {}
        media_list = r.json().get("data", [])
    except Exception as e:
        print(f"[IG Auditor] Could not fetch media list: {e}")
        if out_path.exists():
            return json.loads(out_path.read_text(encoding="utf-8"))
        return {}

    reels = []
    hour_scores = {}

    for m in media_list:
        if m.get("media_product_type") != "REELS" and m.get("media_type") != "VIDEO":
            continue
        mid = m["id"]
        metrics = {"views": 0, "reach": 0, "saved": 0, "shares": 0}
        try:
            ir = requests.get(
                f"{GRAPH_BASE}/{mid}/insights",
                params={"metric": "views,reach,saved,shares", "access_token": token},
                timeout=20,
            )
            if ir.status_code == 200:
                for item in ir.json().get("data", []):
                    name = item.get("name")
                    vals = item.get("values", [])
                    if name in metrics and vals:
                        metrics[name] = int(vals[0].get("value", 0))
        except Exception:
            pass

        likes = int(m.get("like_count", 0))
        comments = int(m.get("comments_count", 0))
        # 2026 Instagram algorithm weights: Shares & Saves carry highest viral signal
        viral_score = (
            metrics["views"] * 0.15
            + metrics["reach"] * 0.20
            + metrics["shares"] * 8.0
            + metrics["saved"] * 6.0
            + comments * 4.0
            + likes * 1.0
        )

        ts_str = m.get("timestamp", "")
        ist_hour = None
        if ts_str:
            try:
                dt = datetime.fromisoformat(ts_str.replace("Z", "+00:00")).astimezone(IST)
                ist_hour = dt.hour
                hour_scores.setdefault(ist_hour, []).append(viral_score)
            except Exception:
                pass

        cap_preview = (m.get("caption") or "").replace("\n", " ")[:140]
        reels.append({
            "id": mid,
            "permalink": m.get("permalink", ""),
            "ist_hour": ist_hour,
            "caption_preview": cap_preview,
            "likes": likes,
            "comments": comments,
            **metrics,
            "viral_score": round(viral_score, 1),
        })

    reels.sort(key=lambda x: x["viral_score"], reverse=True)
    best_hours = sorted(
        [(h, round(sum(s) / len(s), 1)) for h, s in hour_scores.items()],
        key=lambda x: x[1],
        reverse=True,
    )

    perf_map = {}
    if perf_log_path and perf_log_path.exists():
        try:
            for entry in json.loads(perf_log_path.read_text(encoding="utf-8")):
                if entry.get("media_id"):
                    perf_map[str(entry["media_id"])] = entry
        except Exception:
            pass
    eng_scores, voice_scores = {}, {}
    for r in reels:
        meta = perf_map.get(str(r["id"]))
        if meta:
            if meta.get("engine"):
                eng_scores.setdefault(meta["engine"], []).append(r["viral_score"])
            if meta.get("voice_gender"):
                voice_scores.setdefault(meta["voice_gender"], []).append(r["viral_score"])
    winning_engine = max(eng_scores.items(), key=lambda kv: sum(kv[1]) / len(kv[1]))[0] if eng_scores else None
    winning_voice = max(voice_scores.items(), key=lambda kv: sum(kv[1]) / len(kv[1]))[0] if voice_scores else None

    report = {
        "audited_at_ist": datetime.now(IST).strftime("%Y-%m-%d %H:%M IST"),
        "total_reels_audited": len(reels),
        "winning_engine": winning_engine,
        "winning_voice": winning_voice,
        "top_reels": reels[:5],
        "weakest_reels": reels[-3:] if len(reels) >= 4 else [],
        "best_posting_hours_ist": [f"{h:02d}:00 IST (avg score {sc})" for h, sc in best_hours[:4]],
    }
    out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[IG Auditor] Audited {len(reels)} Reels -> saved {out_path.name}")
    return report


def summarize_audit_for_prompt(report: dict) -> str:
    if not report or not report.get("top_reels"):
        return ""
    lines = ["INSTAGRAM ACCOUNT PERFORMANCE AUDIT (LEARN FROM WHAT ACTUALLY WORKS):"]
    for r in report["top_reels"][:3]:
        lines.append(
            f"- WINNER (views={r['views']}, shares={r['shares']}, saves={r['saved']}, comments={r['comments']}): {r['caption_preview']}"
        )
    if report.get("best_posting_hours_ist"):
        lines.append("- Best IST posting hours: " + ", ".join(report["best_posting_hours_ist"]))
    lines.append("Replicate the winning hook energy & topic depth while keeping each Reel fresh.")
    return "\n".join(lines)
