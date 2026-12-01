"""Remotion Studio Bridge: Exports props.json (with voiceover-synced SVG icons & exact timing),
copies mix.wav to remotion_studio/public/mix.wav, and renders broadcast-ready 1080x1920 MP4
using true Remotion spring() physics (`npx remotion render`)."""
import json
import shutil
import subprocess
from pathlib import Path
from icon_library import detect_scene_icons


def render_with_remotion(
    remotion_dir: Path,
    plan: dict,
    timing: dict,
    mix_wav: Path,
    out_mp4: Path,
    style_mode: str,
    brand_name: str,
    brand_phone: str,
    brand_handle: str,
) -> None:
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    pub_dir = remotion_dir / "public"
    pub_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(mix_wav, pub_dir / "mix.wav")

    scenes_payload = []
    for idx, sc in enumerate(plan["scenes"]):
        st = timing["scenes"][idx]
        vo_text = " ".join([sc.get("voiceover_hindi", ""), sc.get("headline", ""), " ".join(sc.get("ui_items", []))])
        scenes_payload.append({
            "index": idx,
            "headline": sc.get("headline", plan["topic"]),
            "ui_items": sc.get("ui_items", ["24/7 AI Automation", "Zero Missed Leads", "3x Growth"]),
            "icons": detect_scene_icons(vo_text, max_icons=3),
            "start_s": round(st["start_s"], 3),
            "end_s": round(st["end_s"], 3),
            "chunks": st["chunks"],
        })

    vd = plan.get("visual_direction", {})
    props = {
        "brandName": brand_name,
        "brandPhone": brand_phone,
        "brandHandle": brand_handle,
        "topic": plan.get("topic", "AI Business Automation"),
        "service": plan.get("service_category", "Digital Automation"),
        "ctaKeyword": plan.get("cta_keyword", "AUTO"),
        "styleMode": style_mode,
        "accentPrimary": vd.get("accent_primary", "#2563eb"),
        "accentSecondary": vd.get("accent_secondary", "#10b981"),
        "durationInFrames": int(timing["n_frames"]),
        "scenes": scenes_payload,
    }
    props_file = out_mp4.parent / "remotion_props.json"
    props_file.write_text(json.dumps(props, ensure_ascii=False), encoding="utf-8")

    cmd = [
        "npx", "remotion", "render",
        "src/index.ts", "SadduMasterReel", str(out_mp4.resolve()),
        f"--props={props_file.resolve()}",
        "--codec=h264",
        "--audio-codec=aac",
        "--jpeg-quality=92",
    ]
    print(f"[Remotion] Rendering {timing['n_frames']} frames ({style_mode}) with spring physics...")
    subprocess.check_call(cmd, cwd=str(remotion_dir))
    print(f"[Remotion] Render complete -> {out_mp4}")
