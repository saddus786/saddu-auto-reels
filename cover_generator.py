"""Branded Light-Theme Instagram Reel Cover Generator (1080x1920 JPEG thumbnail).
Designed for high-CTR Instagram Profile Grid (1080x1350 center safe zone) with a bright luminous
editorial palette, Founder Avatar, bold hook typography, floating light KPI chips, vivid SVG icons,
and Saddu.com + 9953646502 engagement CTA."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from icon_library import detect_scene_icons


# Rotating bright, airy luxury-agency pastel palettes so the Instagram grid looks cohesive & vibrant
LIGHT_PALETTES = [
    {"bg1": "#ffffff", "bg2": "#eef4ff", "bg3": "#f3e8ff", "orb1": "rgba(59,130,246,0.22)", "orb2": "rgba(168,85,247,0.20)", "acc": "#2563eb", "acc2": "#7c3aed", "pill_bg": "#eff6ff", "pill_bd": "#bfdbfe"},
    {"bg1": "#ffffff", "bg2": "#ecfdf5", "bg3": "#e0f2fe", "orb1": "rgba(16,185,129,0.22)", "orb2": "rgba(14,165,233,0.20)", "acc": "#059669", "acc2": "#0284c7", "pill_bg": "#ecfdf5", "pill_bd": "#a7f3d0"},
    {"bg1": "#ffffff", "bg2": "#fff7ed", "bg3": "#fce7f3", "orb1": "rgba(249,115,22,0.20)", "orb2": "rgba(236,72,153,0.18)", "acc": "#ea580c", "acc2": "#db2777", "pill_bg": "#fff7ed", "pill_bd": "#fed7aa"},
    {"bg1": "#ffffff", "bg2": "#f5f3ff", "bg3": "#ecfeff", "orb1": "rgba(124,58,237,0.20)", "orb2": "rgba(6,182,212,0.20)", "acc": "#6d28d9", "acc2": "#0891b2", "pill_bg": "#f5f3ff", "pill_bd": "#ddd6fe"},
]


def _pick_light_palette(topic: str) -> dict:
    return LIGHT_PALETTES[sum(ord(c) for c in topic) % len(LIGHT_PALETTES)]


def _highlight_hook(text: str, acc: str) -> str:
    words = text.strip().split()
    if len(words) <= 2:
        return f'<span style="color:{acc};">{text}</span>'
    # Highlight the last 2 punchy words with a clean marker highlight
    lead = " ".join(words[:-2])
    tail = " ".join(words[-2:])
    return (
        f'{lead} '
        f'<span style="display:inline-block;background:linear-gradient(120deg,{acc}22 0%,{acc}33 100%);'
        f'color:{acc};padding:4px 18px;border-radius:20px;border-bottom:6px solid {acc};">{tail}</span>'
    )


def generate_reel_cover(plan: dict, out_jpg: Path, brand_name: str, brand_phone: str, avatar_uri: str = "") -> Path:
    topic = plan.get("topic", "AI Business Automation")
    service = plan.get("service_category", "AI Automation").upper()
    cta_kw = (plan.get("cta_keyword") or "DEMO").strip().upper()
    scenes = plan.get("scenes") or []
    hook_text = scenes[0].get("headline", topic) if scenes else topic
    vo_all = " ".join(sc.get("voiceover_hindi", "") for sc in scenes[:2])
    icons = detect_scene_icons(topic + " " + vo_all, max_icons=3)
    pal = _pick_light_palette(topic)

    # Pull 3 crisp benefit chips from results/solution scene or fallback
    raw_chips = []
    for idx in (3, 2, 0):
        if len(scenes) > idx and scenes[idx].get("ui_items"):
            raw_chips = [str(x).strip() for x in scenes[idx]["ui_items"] if str(x).strip()][:3]
            if raw_chips:
                break
    if len(raw_chips) < 3:
        raw_chips = ["24/7 Auto Reply", "3X Client Leads", "Zero Missed Calls"]

    chip_icons = ["⚡", "📈", "✅"]
    chips_html = "".join(
        f'<div style="flex:1;background:#ffffff;border:2.5px solid {pal["pill_bd"]};border-radius:24px;'
        f'padding:20px 16px;text-align:center;box-shadow:0 14px 32px rgba(15,23,42,0.07);">'
        f'<div style="font-size:32px;margin-bottom:6px;">{chip_icons[i % 3]}</div>'
        f'<div style="font-size:24px;font-weight:900;color:#0f172a;line-height:1.18;">{txt[:22]}</div>'
        f'</div>'
        for i, txt in enumerate(raw_chips[:3])
    )

    icons_html = "".join(
        f'<div style="width:104px;height:104px;background:#ffffff;border:3px solid {pal["pill_bd"]};'
        f'border-radius:28px;padding:14px;box-shadow:0 18px 40px rgba(15,23,42,0.10);'
        f'display:flex;align-items:center;justify-content:center;">{ic["svg"]}</div>'
        for ic in icons
    )

    avatar_block = (
        f'<img src="{avatar_uri}" style="width:94px;height:94px;border-radius:50%;object-fit:cover;'
        f'border:4px solid #10b981;box-shadow:0 10px 24px rgba(16,185,129,0.28);">'
        if avatar_uri
        else f'<div style="width:94px;height:94px;border-radius:50%;background:{pal["acc"]};color:#fff;'
             f'font-size:44px;font-weight:900;display:flex;align-items:center;justify-content:center;">S</div>'
    )

    html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><style>
* {{ box-sizing:border-box; margin:0; padding:0; }}
html, body {{
  width:1080px; height:1920px; overflow:hidden;
  font-family:'Noto Sans','Noto Sans Devanagari','DejaVu Sans',system-ui,sans-serif;
  background: linear-gradient(155deg, {pal["bg1"]} 0%, {pal["bg2"]} 52%, {pal["bg3"]} 100%);
  color:#0f172a; display:flex; flex-direction:column; align-items:center; justify-content:center;
  position:relative;
}}
.dots {{
  position:absolute; inset:0;
  background-image:radial-gradient(rgba(15,23,42,0.08) 2px, transparent 2px);
  background-size:34px 34px;
}}
.orb1 {{
  position:absolute; top:140px; left:-120px; width:560px; height:560px; border-radius:50%;
  background:radial-gradient(circle, {pal["orb1"]} 0%, transparent 70%);
}}
.orb2 {{
  position:absolute; bottom:180px; right:-120px; width:600px; height:600px; border-radius:50%;
  background:radial-gradient(circle, {pal["orb2"]} 0%, transparent 70%);
}}
.safe-zone {{
  position:relative; z-index:10; width:960px;
  display:flex; flex-direction:column; align-items:center; gap:30px;
}}
.top-bar {{
  width:100%; display:flex; align-items:center; justify-content:space-between;
  background:rgba(255,255,255,0.92); border:2.5px solid rgba(15,23,42,0.08);
  border-radius:999px; padding:14px 26px 14px 16px;
  box-shadow:0 18px 44px rgba(15,23,42,0.08);
}}
.main-card {{
  width:100%; background:rgba(255,255,255,0.95);
  border:3.5px solid #ffffff; border-radius:48px; padding:54px 48px 48px;
  text-align:center;
  box-shadow:0 36px 90px rgba(15,23,42,0.12), 0 0 0 2px {pal["pill_bd"]};
}}
</style></head><body>
  <div class="dots"></div>
  <div class="orb1"></div>
  <div class="orb2"></div>

  <!-- Centered inside Instagram 4:5 Profile Grid Safe Zone (1080x1350) -->
  <div class="safe-zone">
    <div class="top-bar">
      <div style="display:flex;align-items:center;gap:18px;">
        {avatar_block}
        <div style="text-align:left;">
          <div style="font-size:38px;font-weight:900;color:#0f172a;line-height:1.05;">{brand_name} <span style="color:#10b981;">✓</span></div>
          <div style="font-size:22px;font-weight:800;color:#64748b;margin-top:4px;">AI Growth &amp; Automation Agency</div>
        </div>
      </div>
      <div style="background:linear-gradient(135deg,#10b981,#059669);color:#ffffff;padding:16px 28px;border-radius:999px;font-size:28px;font-weight:900;box-shadow:0 12px 28px rgba(16,185,129,0.34);">
        📞 {brand_phone}
      </div>
    </div>

    <div class="main-card">
      <div style="display:inline-flex;align-items:center;gap:12px;background:{pal["pill_bg"]};border:2.5px solid {pal["pill_bd"]};color:{pal["acc"]};padding:12px 30px;border-radius:999px;font-size:26px;font-weight:900;letter-spacing:1.2px;margin-bottom:32px;">
        <span>🔥</span><span>{service}</span>
      </div>

      <div style="font-size:82px;font-weight:900;line-height:1.14;color:#0f172a;margin-bottom:38px;letter-spacing:-1.2px;">
        {_highlight_hook(hook_text, pal["acc"])}
      </div>

      <div style="display:flex;justify-content:center;gap:28px;margin-bottom:38px;">
        {icons_html}
      </div>

      <div style="display:flex;gap:18px;margin-bottom:36px;">
        {chips_html}
      </div>

      <div style="background:linear-gradient(135deg,{pal["acc"]} 0%,{pal["acc2"]} 100%);color:#ffffff;padding:24px 36px;border-radius:26px;font-size:32px;font-weight:900;box-shadow:0 18px 40px {pal["orb1"]};display:flex;align-items:center;justify-content:center;gap:14px;">
        <span>💬 Comment &ldquo;{cta_kw}&rdquo; for Free Demo</span>
        <span style="background:rgba(255,255,255,0.22);padding:4px 16px;border-radius:999px;font-size:26px;">→</span>
      </div>
    </div>

    <div style="font-size:26px;font-weight:800;color:#475569;letter-spacing:0.6px;background:rgba(255,255,255,0.82);padding:14px 34px;border-radius:999px;border:2px solid rgba(15,23,42,0.06);">
      Websites • WhatsApp Auto • CRM • AI Voice • SEO
    </div>
  </div>
</body></html>"""

    tmp_html = out_jpg.with_suffix(".html")
    tmp_html.write_text(html, encoding="utf-8")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(tmp_html.resolve().as_uri(), wait_until="load", timeout=15000)
        page.screenshot(path=str(out_jpg), type="jpeg", quality=94)
        browser.close()
    tmp_html.unlink(missing_ok=True)
    print(f"[Cover] Generated bright light-theme 1080x1920 Reel cover -> {out_jpg.name}")
    return out_jpg
