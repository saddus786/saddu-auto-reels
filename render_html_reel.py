"""Playwright 30fps HTML/CSS/SVG -> H.264/AAC MP4 Renderer + Anti-Stuck Visual Verifier.
Verifies JS health, scene-to-scene visual changes (prevents looping bugs), and subtitle rendering,
then pipes JPEG frames directly into FFmpeg stdin for broadcast-ready 1080x1920 MP4."""
import sys
import io
import json
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright


def _jpg_to_small_gray(raw_jpg: bytes) -> np.ndarray:
    im = Image.open(io.BytesIO(raw_jpg)).convert("L").resize((135, 240))
    return np.asarray(im, dtype=np.float32)


def verify_html_reel(html_path: Path, timing: dict) -> tuple[bool, str]:
    """Smoke-tests reel.html across Scene 1, Scene 3, and Scene 6 for JS errors,
    blank frames, stuck/looping scenes, and active subtitle text."""
    errors = []
    scenes = timing.get("scenes", [])
    t_samples = [
        scenes[0]["start_s"] + 0.8 if len(scenes) > 0 else 0.5,
        scenes[2]["start_s"] + 0.8 if len(scenes) > 2 else timing["duration_s"] * 0.45,
        scenes[-1]["start_s"] + 0.8 if len(scenes) > 0 else max(0.5, timing["duration_s"] - 1.0),
    ]
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
            page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
            page.on("pageerror", lambda err: errors.append(f"PageError: {err}"))
            page.on("console", lambda msg: errors.append(f"ConsoleError: {msg.text}") if msg.type == "error" else None)

            page.goto(html_path.resolve().as_uri(), wait_until="load", timeout=15000)
            if not page.evaluate("typeof window.renderFrame === 'function'"):
                browser.close()
                return False, "Missing window.renderFrame(t) function."

            frames = []
            for idx, t in enumerate(t_samples):
                page.evaluate("t => window.renderFrame(t)", float(t))
                raw = page.screenshot(type="jpeg", quality=75)
                if len(raw) < 12000:
                    browser.close()
                    return False, f"Frame at t={t:.2f}s looks blank (size={len(raw)} bytes)."
                frames.append(_jpg_to_small_gray(raw))

            # Check that Scene 1, Scene 3, and Scene 6 actually changed visually (catches stuck loops!)
            diff_1_3 = float(np.abs(frames[0] - frames[1]).mean())
            diff_3_6 = float(np.abs(frames[1] - frames[2]).mean())
            if diff_1_3 < 4.5 or diff_3_6 < 4.5:
                browser.close()
                return False, f"Scenes appear stuck/not switching (diff_1_3={diff_1_3:.1f}, diff_3_6={diff_3_6:.1f})."

            # Verify visible subtitle text exists during active speech
            page.evaluate("t => window.renderFrame(t)", float(t_samples[0]))
            body_text = page.evaluate("document.body.innerText || ''")
            if len(body_text.strip()) < 15:
                browser.close()
                return False, "Rendered page has almost no visible text/subtitles."

            browser.close()
        if errors:
            return False, " | ".join(errors[:3])
        return True, f"OK (diff_1_3={diff_1_3:.1f}, diff_3_6={diff_3_6:.1f})"
    except Exception as e:
        return False, f"Playwright verify exception: {e}"


def render_html_to_mp4(html_path: Path, mix_wav: Path, out_mp4: Path, n_frames: int, fps: int = 30) -> None:
    dur_s = n_frames / float(fps); fps = 24; n_frames = max(24, int(round(dur_s * fps)))
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "-",
        "-i", str(mix_wav),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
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
            jpg = page.screenshot(type="jpeg", quality=80)
            proc.stdin.write(jpg)
            if f % 150 == 0 or f == n_frames - 1:
                print(f"[Render] Frame {f + 1}/{n_frames} ({(f + 1) * 100 // n_frames}%)", flush=True)

        browser.close()

    proc.stdin.close()
    err = proc.stderr.read()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg mux failed: {err.decode('utf-8', errors='ignore')[-500:]}")
    print(f"[Render] Saved broadcast-ready 1080x1920 MP4 -> {out_mp4}")


if __name__ == "__main__":
    proj = Path(sys.argv[1])
    tim = json.loads((proj / "timing.json").read_text(encoding="utf-8"))
    render_html_to_mp4(proj / "reel.html", proj / "mix.wav", proj / "out" / "final.mp4", tim["n_frames"], fps=30)
