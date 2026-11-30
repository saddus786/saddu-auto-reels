"""Playwright 30fps HTML/CSS/SVG -> H.264/AAC MP4 Renderer + Auto-Verifier.
Pipes JPEG frames directly into FFmpeg stdin (zero temp PNG bloat) for fast, crisp 1080x1920 Reels."""
import sys
import json
import subprocess
from pathlib import Path
import numpy as np
from playwright.sync_api import sync_playwright


def verify_html_reel(html_path: Path, duration_s: float) -> tuple[bool, str]:
    """Smoke-tests reel.html at start, middle, and end timestamps for JS errors and blank frames."""
    errors = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
            page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
            page.on("pageerror", lambda err: errors.append(f"PageError: {err}"))
            page.on("console", lambda msg: errors.append(f"ConsoleError: {msg.text}") if msg.type == "error" else None)

            page.goto(html_path.resolve().as_uri(), wait_until="load", timeout=15000)
            has_fn = page.evaluate("typeof window.renderFrame === 'function'")
            if not has_fn:
                browser.close()
                return False, "Missing window.renderFrame(t) function."

            for t in [0.1, duration_s * 0.45, max(0.2, duration_s - 0.5)]:
                page.evaluate("t => window.renderFrame(t)", float(t))
                raw = page.screenshot(type="jpeg", quality=75)
                if len(raw) < 12000:
                    browser.close()
                    return False, f"Frame at t={t:.2f}s looks blank/empty (size={len(raw)} bytes)."

            browser.close()
        if errors:
            return False, " | ".join(errors[:3])
        return True, "OK"
    except Exception as e:
        return False, f"Playwright verify exception: {e}"


def render_html_to_mp4(html_path: Path, mix_wav: Path, out_mp4: Path, n_frames: int, fps: int = 30) -> None:
    """Renders 1080x1920 frames via headless Chromium and pipes directly into FFmpeg."""
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-",
        "-i", str(mix_wav),
        "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart", "-shortest",
        str(out_mp4),
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(html_path.resolve().as_uri(), wait_until="load", timeout=20000)

        for f in range(n_frames):
            t = f / float(fps)
            page.evaluate("t => window.renderFrame(t)", t)
            jpg = page.screenshot(type="jpeg", quality=92)
            proc.stdin.write(jpg)
            if f % 150 == 0 or f == n_frames - 1:
                print(f"[Render] Frame {f + 1}/{n_frames} ({(f + 1) * 100 // n_frames}%)", flush=True)

        browser.close()

    proc.stdin.close()
    err = proc.stderr.read(); proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg mux failed: {err.decode('utf-8', errors='ignore')[-500:]}")
    print(f"[Render] Saved broadcast-ready 1080x1920 MP4 -> {out_mp4}")


if __name__ == "__main__":
    proj = Path(sys.argv[1])
    tim = json.loads((proj / "timing.json").read_text(encoding="utf-8"))
    render_html_to_mp4(proj / "reel.html", proj / "mix.wav", proj / "out" / "final.mp4", tim["n_frames"], fps=30)
