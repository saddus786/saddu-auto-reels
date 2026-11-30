"""Branded Instagram Reel Cover Generator (1080x1920 JPEG thumbnail for uniform agency grid).
Uses Playwright Chromium to render a crisp cover with Founder Avatar, bold centered grid-safe title,
voiceover-matched SVG brand icons, and Saddu.com + 9953646502 branding."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from icon_library import detect_scene_icons


def generate_reel_cover(plan: dict, out_jpg: Path, brand_name: str, brand_phone: str, avatar_uri: str = "") -> Path:
    vd = plan.get("visual_direction", {})
    acc1 = vd.get("accent_primary", "#2563eb")
    acc2 = vd.get("accent_secondary", "#10b981")
    topic = plan.get("topic", "AI Business Automation")
    service = plan.get("service_category", "Digital Automation").upper()
    hook_text = plan["scenes"][0].get("headline", topic) if plan.get("scenes") else topic
    vo_all = " ".join(sc.get("voiceover_hindi", "") for sc in plan.get("scenes", [])[:2])
    icons = detect_scene_icons(topic + " " + vo_all, max_icons=3)

    icons_html = "".join(
        f'<div style="width:92px;height:92px;background:rgba(15,23,42,0.85);border:3px solid rgba(255,255,255,0.22);border-radius:24px;padding:12px;box-shadow:0 16px 36px rgba(0,0,0,0.35);">{ic["svg"]}</div>'
        for ic in icons
    )

    html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><style>
* {{ box-sizing:border-box; margin:0; padding:0; }}
html, body {{
  width:1080px; height:1920px; overflow:hidden;
  font-family:'Noto Sans Devanagari','DejaVu Sans',system-ui,sans-serif;
  background: radial-gradient(circle at 50% 35%, {acc1} 0%, #070d1f 74%);
  color:#fff; display:flex; flex-direction:column; align-items:center; justify-content:center;
  position:relative;
}}
.grid {{ position:absolute; inset:0; background-image:radial-gradient(rgba(255,255,255,0.14) 2px, transparent 2px); background-size:36px 36px; }}
.card {{
  position:relative; z-index:10; width:920px;
  background:rgba(10,16,32,0.82); border:5px solid {acc2};
  border-radius:48px; padding:64px 52px; text-align:center;
  box-shadow:0 40px 100px rgba(0,0,0,0.55);
}}
</style></head><body>
  <div class="grid"></div>
  <div class="card">
    <div style="display:flex;justify-content:center;align-items:center;gap:20px;margin-bottom:34px;">
      <img src="{avatar_uri}" style="width:118px;height:118px;border-radius:50%;object-fit:cover;border:5px solid {acc2};box-shadow:0 14px 34px rgba(16,185,129,0.4);">
      <div style="text-align:left;">
        <div style="font-size:44px;font-weight:900;line-height:1.05;">{brand_name}</div>
        <div style="font-size:28px;font-weight:900;color:#4ade80;margin-top:6px;">📞 {brand_phone}</div>
      </div>
    </div>
    <div style="display:inline-block;background:#ff4d2e;color:#fff;padding:12px 32px;border-radius:999px;font-size:28px;font-weight:900;letter-spacing:1.5px;margin-bottom:30px;">{service}</div>
    <div style="font-size:84px;font-weight:900;line-height:1.12;margin-bottom:36px;text-shadow:0 8px 24px rgba(0,0,0,0.45);">{hook_text}</div>
    <div style="display:flex;justify-content:center;gap:26px;margin-bottom:34px;">{icons_html}</div>
    <div style="font-size:30px;color:#cbd5e1;font-weight:800;">Websites • WhatsApp Auto • CRM • AI Voice • SEO</div>
  </div>
</body></html>"""

    tmp_html = out_jpg.with_suffix(".html")
    tmp_html.write_text(html, encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(tmp_html.resolve().as_uri(), wait_until="load", timeout=15000)
        page.screenshot(path=str(out_jpg), type="jpeg", quality=92)
        browser.close()
    tmp_html.unlink(missing_ok=True)
    print(f"[Cover] Generated branded 1080x1920 Reel cover -> {out_jpg.name}")
    return out_jpg
