"""Studio-Grade Infinite Architectural Canvas + Smooth Camera Pan & Zoom Engine (1080x1920 @ 30fps).
Inspired by viral Remotion/After Effects multi-agent architecture Reels:
- Massive 2800x2800 interconnected master system board on dot-grid canvas
- Flowing animated SVG dashed connectors, live platform signals, 6 interconnected nodes,
  database cylinders, live terminal log, tilted sticker slams, animated cursor clicks & confetti
- Smooth deterministic camera pan & zoom (zoom-out -> Node 1 -> Node 2 -> Node 3 -> Node 4 -> zoom-out CTA)
- Crisp outlined kinetic Devanagari+English subtitles (no bulky black box)"""
import json
from icon_library import detect_scene_icons


def build_infinite_canvas_html(plan: dict, timing: dict, brand_name: str, brand_phone: str, brand_handle: str, avatar_uri: str = "") -> str:
    vd = plan.get("visual_direction", {})
    # Keep Infinite Canvas super crisp (alternates bright architectural studio white/tinted or dark blueprint)
    is_dark = bool(vd.get("is_dark", False))
    bg_page = "#0b1120" if is_dark else "#f6f8fc"
    grid_dot = "rgba(148,163,184,0.22)" if is_dark else "rgba(15,23,42,0.12)"
    card_bg = "#111b31" if is_dark else "#ffffff"
    card_sub = "#182542" if is_dark else "#f8fafc"
    border_c = "rgba(255,255,255,0.13)" if is_dark else "#e2e8f0"
    txt1 = "#f8fafc" if is_dark else "#0f172a"
    txt2 = "#94a3b8" if is_dark else "#64748b"
    acc1 = vd.get("accent_primary", "#2563eb")
    acc2 = vd.get("accent_secondary", "#10b981")
    accent_warm = "#ff4d2e"
    accent_purple = "#7c3aed"
    accent_amber = "#f59e0b"

    scenes_data = []
    for idx, sc in enumerate(plan["scenes"]):
        st = timing["scenes"][idx]
        vo_text = " ".join([sc.get("voiceover_hindi", ""), sc.get("headline", ""), " ".join(sc.get("ui_items", []))])
        scenes_data.append({
            "index": idx,
            "tag": sc.get("tag", f"0{idx+1} // STEP"),
            "headline": sc.get("headline", plan["topic"]),
            "ui_items": sc.get("ui_items", ["Auto Capture", "Instant Reply", "CRM Sync"]),
            "icons": detect_scene_icons(vo_text, max_icons=3),
            "start_s": round(st["start_s"], 3),
            "end_s": round(st["end_s"], 3),
            "chunks": st["chunks"],
        })

    payload = json.dumps({
        "brand_name": brand_name,
        "brand_phone": brand_phone,
        "brand_handle": brand_handle,
        "topic": plan.get("topic", "AI Business Automation"),
        "service": plan.get("service_category", "Digital Automation"),
        "cta_keyword": plan.get("cta_keyword", "AUTO"),
        "duration_s": timing["duration_s"],
        "scenes": scenes_data,
    }, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px;
    height: 1920px;
    overflow: hidden;
    background: {bg_page};
    color: {txt1};
    font-family: 'Noto Sans Devanagari', 'DejaVu Sans', system-ui, sans-serif;
    position: relative;
  }}
  #progress-bar {{
    position: absolute; top: 0; left: 0; height: 9px; width: 0%;
    background: linear-gradient(90deg, {acc1}, {accent_warm}, {acc2});
    z-index: 90;
  }}
  /* Viewport Camera Container */
  #viewport {{
    position: absolute; inset: 0; overflow: hidden;
  }}
  #world {{
    position: absolute;
    width: 2600px;
    height: 2600px;
    left: 0; top: 0;
    transform-origin: 0 0;
    background-color: {bg_page};
    background-image: radial-gradient({grid_dot} 2px, transparent 2px);
    background-size: 32px 32px;
  }}
  /* Flowing SVG connectors layer */
  #connectors {{
    position: absolute; inset: 0; width: 2600px; height: 2600px; pointer-events: none; z-index: 1;
  }}
  .node {{
    position: absolute;
    background: {card_bg};
    border: 3px solid {border_c};
    border-radius: 30px;
    padding: 28px;
    box-shadow: 0 22px 55px rgba(15,23,42,0.14);
    z-index: 5;
  }}
  .node.active-glow {{
    border-color: {acc1};
    box-shadow: 0 0 0 8px rgba(37,99,235,0.18), 0 28px 70px rgba(37,99,235,0.28);
  }}
  .node-title {{
    font-size: 30px; font-weight: 900; display: flex; justify-content: space-between; align-items: center;
    margin-bottom: 18px;
  }}
  .badge-done {{
    background: {acc2}; color: #fff; font-size: 18px; font-weight: 900;
    padding: 6px 14px; border-radius: 10px; transform: rotate(4deg); opacity: 0;
  }}
  .mini-row {{
    display: flex; align-items: center; justify-content: space-between;
    background: {card_sub}; border: 2px solid {border_c};
    border-radius: 16px; padding: 14px 18px; margin-bottom: 12px;
    font-size: 22px; font-weight: 800;
  }}
  .bar-track {{ width: 92px; height: 10px; background: {border_c}; border-radius: 6px; overflow: hidden; }}
  .bar-val {{ height: 100%; border-radius: 6px; background: {acc1}; width: 0%; }}
  /* Master Center Hub */
  #master-hub {{
    position: absolute; left: 820px; top: 520px; width: 960px;
    background: #0f172a; color: #ffffff; border: 4px solid {acc1};
    border-radius: 34px; padding: 34px 40px; text-align: center;
    box-shadow: 0 32px 80px rgba(15,23,42,0.38); z-index: 8;
  }}
  .icon-row {{ display: flex; justify-content: center; gap: 22px; margin-top: 20px; }}
  .app-icon {{
    width: 72px; height: 72px; border-radius: 20px; display: flex; align-items: center; justify-content: center;
    font-size: 30px; font-weight: 900; color: #fff;
  }}
  /* Top Live Signals Bar */
  #signals-bar {{
    position: absolute; left: 520px; top: 180px; width: 1560px;
    display: flex; justify-content: space-between; gap: 18px; z-index: 6;
  }}
  .sig-chip {{
    flex: 1; background: {card_bg}; border: 2px solid {border_c}; border-radius: 22px;
    padding: 18px 20px; text-align: center; box-shadow: 0 12px 28px rgba(0,0,0,0.08);
  }}
  /* Terminal Footer on Canvas */
  #terminal-node {{
    position: absolute; left: 820px; top: 2120px; width: 960px;
    background: #090d16; color: #e2e8f0; border: 3px solid #1e293b;
    border-radius: 26px; padding: 26px 32px; font-family: monospace; font-size: 22px;
    z-index: 6;
  }}
  /* Top Screen HUD (Fixed to Viewport) */
  #hud {{
    position: absolute; top: 88px; left: 48px; right: 48px;
    display: flex; justify-content: space-between; align-items: center; z-index: 60;
  }}
  .hud-pill {{
    background: #0f172a; color: #fff; border: 2px solid rgba(255,255,255,0.18);
    padding: 14px 26px; border-radius: 999px; font-size: 23px; font-weight: 900;
    box-shadow: 0 14px 32px rgba(0,0,0,0.25); display: flex; align-items: center; gap: 12px;
  }}
  .live-dot {{ width: 14px; height: 14px; border-radius: 50%; background: {acc2}; }}
  /* Tilted Viral Sticker Slams */
  #sticker {{
    position: absolute; left: 50%; top: 44%; transform: translate(-50%, -50%) rotate(-5deg) scale(0);
    background: #0f172a; color: #fff; border: 6px solid #fff;
    padding: 24px 52px; border-radius: 24px; font-size: 64px; font-weight: 900;
    letter-spacing: 1px; box-shadow: 0 28px 70px rgba(0,0,0,0.45);
    z-index: 70; white-space: nowrap; opacity: 0;
  }}
  /* Floating Sales CTA Modal (Scene 6) */
  #cta-modal {{
    position: absolute; left: 50%; top: 46%; transform: translate(-50%, -50%) scale(0.8);
    width: 920px; background: #ffffff; color: #0f172a;
    border: 5px solid {acc1}; border-radius: 40px; padding: 48px 44px; text-align: center;
    box-shadow: 0 40px 100px rgba(15,23,42,0.45); z-index: 75; opacity: 0; pointer-events: none;
  }}
  /* Animated SVG Mouse Cursor */
  #cursor {{
    position: absolute; left: 540px; top: 960px; width: 64px; height: 64px;
    z-index: 85; opacity: 0; pointer-events: none;
    filter: drop-shadow(0 8px 14px rgba(0,0,0,0.35));
  }}
  #click-ring {{
    position: absolute; width: 90px; height: 90px; border-radius: 50%;
    border: 6px solid {acc1}; z-index: 84; opacity: 0; pointer-events: none;
  }}
  /* Confetti Layer */
  #confetti {{ position: absolute; inset: 0; z-index: 72; pointer-events: none; }}
  /* Viral Outlined Kinetic Subtitles (NO bulky black box!) */
  #subtitle-wrap {{
    position: absolute; bottom: 160px; left: 48px; right: 48px; text-align: center; z-index: 80;
  }}
  #subtitle {{
    display: inline-block; max-width: 960px; font-size: 56px; font-weight: 900; line-height: 1.3;
    color: #ffffff;
    -webkit-text-stroke: 3px #000000;
    paint-order: stroke fill;
    text-shadow: 0 6px 0 #000000, 0 12px 28px rgba(0,0,0,0.55);
  }}
  .hl {{
    color: #ffdf40;
    background: {accent_warm};
    -webkit-text-stroke: 0px transparent;
    text-shadow: none;
    padding: 2px 18px; border-radius: 16px; display: inline-block;
    box-shadow: 0 8px 20px rgba(255,77,46,0.45);
  }}
</style>
</head>
<body>
  <div id="progress-bar"></div>
  <div id="hud">
    <div class="hud-pill" style="padding:10px 24px 10px 10px;">
      <img src="{avatar_uri}" style="width:52px;height:52px;border-radius:50%;object-fit:cover;border:3px solid {acc2};" alt="Founder">
      <div style="line-height:1.15;">
        <div style="font-size:23px;font-weight:900;">{brand_name}</div>
        <div style="font-size:15px;color:#94a3b8;font-weight:700;">{brand_handle}</div>
      </div>
    </div>
    <div class="hud-pill" id="call-pill" style="background:#16a34a;border-color:#4ade80;padding:12px 24px;">
      <span style="position:relative;display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;">
        <span id="call-wave" style="position:absolute;inset:-4px;border-radius:50%;border:3px solid #bbf7d0;opacity:0.8;"></span>
        <svg id="call-icon" width="26" height="26" viewBox="0 0 24 24" fill="#ffffff"><path d="M6.62 10.79a15.05 15.05 0 006.59 6.59l2.2-2.2a1 1 0 011.01-.24 11.36 11.36 0 003.58.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.58a1 1 0 01-.25 1.01l-2.2 2.2z"/></svg>
      </span>
      <span style="font-size:26px;font-weight:900;letter-spacing:1px;">{brand_phone}</span>
    </div>
  </div>

  <div id="viewport">
    <div id="world">
      <!-- Animated Dashed Flow Connectors -->
      <svg id="connectors" viewBox="0 0 2600 2600">
        <defs>
          <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="{acc1}" />
          </marker>
        </defs>
        <path class="flow-line" d="M 1300 320 L 1300 515" stroke="{acc1}" stroke-width="6" stroke-dasharray="16 12" fill="none" marker-end="url(#arrow)" />
        <path class="flow-line" d="M 1050 780 C 1050 860, 620 820, 620 920" stroke="{accent_warm}" stroke-width="6" stroke-dasharray="16 12" fill="none" marker-end="url(#arrow)" />
        <path class="flow-line" d="M 1300 780 L 1300 920" stroke="{acc1}" stroke-width="6" stroke-dasharray="16 12" fill="none" marker-end="url(#arrow)" />
        <path class="flow-line" d="M 1550 780 C 1550 860, 1980 820, 1980 920" stroke="{accent_purple}" stroke-width="6" stroke-dasharray="16 12" fill="none" marker-end="url(#arrow)" />
        <path class="flow-line" d="M 620 1440 L 620 1560" stroke="{accent_amber}" stroke-width="6" stroke-dasharray="16 12" fill="none" marker-end="url(#arrow)" />
        <path class="flow-line" d="M 1300 1440 L 1300 1560" stroke="{acc2}" stroke-width="6" stroke-dasharray="16 12" fill="none" marker-end="url(#arrow)" />
        <path class="flow-line" d="M 1980 1440 L 1980 1560" stroke="{acc1}" stroke-width="6" stroke-dasharray="16 12" fill="none" marker-end="url(#arrow)" />
        <path class="flow-line" d="M 1300 2020 L 1300 2115" stroke="{acc2}" stroke-width="6" stroke-dasharray="16 12" fill="none" marker-end="url(#arrow)" />
      </svg>

      <!-- Top Live Signals Strip -->
      <div id="signals-bar">
        <div class="sig-chip"><div style="font-size:20px;color:{txt2};font-weight:800;">GOOGLE SEO</div><div style="font-size:36px;font-weight:900;color:{acc1};" id="sig1">48K</div></div>
        <div class="sig-chip"><div style="font-size:20px;color:{txt2};font-weight:800;">WHATSAPP</div><div style="font-size:36px;font-weight:900;color:{acc2};" id="sig2">92K</div></div>
        <div class="sig-chip"><div style="font-size:20px;color:{txt2};font-weight:800;">INSTAGRAM</div><div style="font-size:36px;font-weight:900;color:{accent_warm};" id="sig3">73K</div></div>
        <div class="sig-chip"><div style="font-size:20px;color:{txt2};font-weight:800;">CRM LEADS</div><div style="font-size:36px;font-weight:900;color:{accent_purple};" id="sig4">114K</div></div>
        <div class="sig-chip"><div style="font-size:20px;color:{txt2};font-weight:800;">WEBSITES</div><div style="font-size:36px;font-weight:900;color:{accent_amber};" id="sig5">24x7</div></div>
      </div>

      <!-- Master Central Hub -->
      <div id="master-hub">
        <div style="font-size:22px;color:{acc2};font-weight:900;letter-spacing:2px;">● {brand_name.upper()} GROWTH ENGINE • LIVE</div>
        <div style="font-size:44px;font-weight:900;margin-top:8px;" id="hub-topic"></div>
        <div class="icon-row">
          <div class="app-icon" style="background:{acc1};">WEB</div>
          <div class="app-icon" style="background:{acc2};">WA</div>
          <div class="app-icon" style="background:{accent_warm};">IG</div>
          <div class="app-icon" style="background:{accent_purple};">CRM</div>
          <div class="app-icon" style="background:{accent_amber};">SEO</div>
        </div>
      </div>

      <!-- Node 1 (Top Left): PROBLEM / LEAK DETECTOR -->
      <div class="node" id="node-1" style="left:310px; top:930px; width:620px; height:500px;">
        <div class="node-title"><span style="color:{accent_warm};">Leak Detector</span><span class="badge-done" id="done-1">FIXED ✓</span></div>
        <div id="n1-head" style="font-size:26px;font-weight:900;margin-bottom:16px;"></div>
        <div id="n1-rows"></div>
        <div style="margin-top:16px;background:rgba(239,68,68,0.14);border:2px solid #ef4444;border-radius:16px;padding:14px 18px;display:flex;justify-content:space-between;align-items:center;">
          <span style="font-size:22px;font-weight:900;color:#ef4444;">LOST SALES RISK</span>
          <span id="leak-pct" style="font-size:34px;font-weight:900;color:#ef4444;">0%</span>
        </div>
      </div>

      <!-- Node 2 (Top Center): AI SOLUTION ENGINE -->
      <div class="node" id="node-2" style="left:990px; top:930px; width:620px; height:500px;">
        <div class="node-title"><span style="color:{acc1};">{brand_name} AI</span><span class="badge-done" id="done-2">ACTIVE ✓</span></div>
        <div id="n2-head" style="font-size:26px;font-weight:900;margin-bottom:16px;"></div>
        <div id="n2-rows"></div>
        <div style="display:flex;gap:14px;margin-top:16px;">
          <div style="flex:1;background:rgba(37,99,235,0.12);border:2px solid {acc1};border-radius:14px;padding:12px;text-align:center;font-weight:900;font-size:20px;color:{acc1};">leads.db</div>
          <div style="flex:1;background:rgba(16,185,129,0.12);border:2px solid {acc2};border-radius:14px;padding:12px;text-align:center;font-weight:900;font-size:20px;color:{acc2};">bot.live</div>
          <div style="flex:1;background:rgba(124,58,237,0.12);border:2px solid {accent_purple};border-radius:14px;padding:12px;text-align:center;font-weight:900;font-size:20px;color:{accent_purple};">crm.sync</div>
        </div>
      </div>

      <!-- Node 3 (Top Right): GROWTH & ROI CURVE -->
      <div class="node" id="node-3" style="left:1670px; top:930px; width:620px; height:500px;">
        <div class="node-title"><span style="color:{accent_purple};">Revenue Surge</span><span class="badge-done" id="done-3">3X ROI ✓</span></div>
        <div id="n3-head" style="font-size:26px;font-weight:900;margin-bottom:10px;"></div>
        <svg width="556" height="175" viewBox="0 0 556 175" style="margin:6px 0 12px;">
          <path d="M 20 155 Q 150 140, 260 95 T 535 20" stroke="{border_c}" stroke-width="8" fill="none" stroke-linecap="round"/>
          <path id="growth-curve" d="M 20 155 Q 150 140, 260 95 T 535 20" stroke="{acc2}" stroke-width="10" fill="none" stroke-linecap="round" stroke-dasharray="600" stroke-dashoffset="600"/>
        </svg>
        <div id="n3-rows"></div>
      </div>

      <!-- Node 4 (Bottom Left): AUTO CRM PIPELINE -->
      <div class="node" id="node-4" style="left:310px; top:1570px; width:620px; height:440px;">
        <div class="node-title"><span style="color:{accent_amber};">Auto Pipeline</span><span class="badge-done" id="done-4">DONE ✓</span></div>
        <div class="mini-row"><span>1. Instant Capture</span><span style="color:{acc2};">24/7 ON</span></div>
        <div class="mini-row"><span>2. Auto Follow-up</span><span style="color:{acc1};">&lt; 2 SEC</span></div>
        <div class="mini-row"><span>3. Booking &amp; Payment</span><span style="color:{accent_purple};">AUTO</span></div>
        <div class="mini-row"><span>4. Sales Alert to Phone</span><span style="color:{acc2};">✓ LIVE</span></div>
      </div>

      <!-- Node 5 (Bottom Center): COMMENT-TO-DM TRIGGER -->
      <div class="node" id="node-5" style="left:990px; top:1570px; width:620px; height:440px;">
        <div class="node-title"><span style="color:{acc2};">Instant DM Trigger</span><span class="badge-done" id="done-5">SENT ✓</span></div>
        <div style="font-size:24px;color:{txt2};font-weight:800;margin-bottom:14px;">COMMENT KEYWORD BELOW 👇</div>
        <div style="background:{card_sub};border:4px solid {acc1};border-radius:999px;padding:18px 28px;display:flex;justify-content:space-between;align-items:center;margin-bottom:22px;">
          <span id="typed-kw" style="font-size:38px;font-weight:900;color:{acc1};"></span>
          <span id="post-btn" style="background:{acc1};color:#fff;padding:10px 28px;border-radius:999px;font-size:26px;font-weight:900;">Post</span>
        </div>
        <div id="dm-toast" style="background:{acc2};color:#fff;border-radius:20px;padding:22px 24px;font-size:25px;font-weight:900;opacity:0;transform:translateY(20px);">
          ✓ DM Sent! Free {brand_name} Audit &amp; Demo Link
        </div>
      </div>

      <!-- Node 6 (Bottom Right): ALL-CHANNEL SYNC -->
      <div class="node" id="node-6" style="left:1670px; top:1570px; width:620px; height:440px;">
        <div class="node-title"><span style="color:{acc1};">24x7 Growth</span><span class="badge-done" id="done-6">LIVE ✓</span></div>
        <div class="mini-row"><span>Website &amp; Landing Page</span><span style="color:{acc2};">✓ READY</span></div>
        <div class="mini-row"><span>WhatsApp + IG Bot</span><span style="color:{acc2};">✓ READY</span></div>
        <div class="mini-row"><span>Custom CRM &amp; SEO</span><span style="color:{acc2};">✓ READY</span></div>
        <div class="mini-row"><span>Direct Calls &amp; Leads</span><span style="color:{accent_warm};">🔥 HIGH</span></div>
      </div>

      <!-- Bottom Live Terminal -->
      <div id="terminal-node">
        <div style="color:{acc2};">$ saddu-growth-engine --status=LIVE</div>
        <div style="margin-top:8px;">✓ Websites + WhatsApp Auto + CRM + SEO: <span style="color:#4ade80;">100% ACTIVE</span></div>
        <div style="margin-top:4px;">✓ Direct Agency Helpline: <span style="color:#fbbf24;">{brand_phone}</span></div>
      </div>
    </div>
  </div>

  <!-- Voiceover-Synced Floating Icon Dock -->
  <div id="vo-icons" style="position:absolute;top:185px;left:44px;right:44px;display:flex;justify-content:center;gap:20px;z-index:65;pointer-events:none;"></div>
  <!-- Viral Sticker Slam Overlay -->
  <div id="sticker">100% AUTOMATED</div>

  <!-- High-Converting Direct Sales Modal (Scene 6) -->
  <div id="cta-modal">
    <img src="{avatar_uri}" style="width:136px;height:136px;border-radius:50%;object-fit:cover;border:5px solid {acc2};box-shadow:0 14px 34px rgba(16,185,129,0.35);margin-bottom:14px;" alt="Founder"><br><div style="display:inline-block;background:{accent_warm};color:#fff;padding:10px 28px;border-radius:14px;font-size:26px;font-weight:900;transform:rotate(-2deg);margin-bottom:18px;">FOR YOUR BUSINESS 🚀</div>
    <div style="font-size:74px;font-weight:900;color:#0f172a;line-height:1.05;">{brand_name}</div>
    <div style="font-size:26px;color:#475569;font-weight:800;margin:12px 0 22px;">Websites • WhatsApp Auto • CRM • SEO</div>
    <div style="font-size:84px;font-weight:900;color:{acc1};letter-spacing:2px;margin-bottom:28px;">{brand_phone}</div>
    <div style="display:flex;gap:22px;justify-content:center;">
      <div id="btn-wa" style="background:#16a34a;color:#fff;padding:22px 44px;border-radius:999px;font-size:32px;font-weight:900;box-shadow:0 16px 35px rgba(22,163,74,0.35);">WhatsApp Now</div>
      <div id="btn-call" style="background:{acc1};color:#fff;padding:22px 44px;border-radius:999px;font-size:32px;font-weight:900;box-shadow:0 16px 35px rgba(37,99,235,0.35);">Call Now</div>
    </div>
  </div>

  <!-- Confetti & Mouse Cursor -->
  <svg id="confetti" viewBox="0 0 1080 1920"></svg>
  <div id="click-ring"></div>
  <svg id="cursor" viewBox="0 0 48 48">
    <path d="M8 4 L38 22 L24 26 L31 40 L25 43 L18 29 L8 37 Z" fill="#ffffff" stroke="#0f172a" stroke-width="4" stroke-linejoin="round"/>
  </svg>

  <!-- Crisp Outlined Kinetic Subtitles -->
  <div id="subtitle-wrap"><div id="subtitle"></div></div>

<script>
const DATA = {payload};
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const easeInOut = p => p < 0.5 ? 4*p*p*p : 1 - Math.pow(-2*p + 2, 3)/2;
const easeOutBack = p => {{
  const c1 = 1.70158, c3 = c1 + 1;
  return 1 + c3 * Math.pow(clamp(p, 0, 1) - 1, 3) + c1 * Math.pow(clamp(p, 0, 1) - 1, 2);
}};

// Populate dynamic content from plan.json
document.getElementById("hub-topic").textContent = DATA.topic;
const s1 = DATA.scenes[1] || DATA.scenes[0];
const s2 = DATA.scenes[2] || DATA.scenes[0];
const s3 = DATA.scenes[3] || DATA.scenes[0];

document.getElementById("n1-head").textContent = s1.headline;
document.getElementById("n1-rows").innerHTML = (s1.ui_items || ["Slow Replies", "Missed Leads", "No Google Rank"]).slice(0,3).map((it, k) =>
  `<div class="mini-row"><span>⚠ ${{it}}</span><div class="bar-track"><div class="bar-val" id="n1b-${{k}}" style="background:#ef4444;"></div></div></div>`
).join("");

document.getElementById("n2-head").textContent = s2.headline;
document.getElementById("n2-rows").innerHTML = (s2.ui_items || ["Instant Auto-Reply", "Smart Qualification", "CRM Integration"]).slice(0,3).map((it, k) =>
  `<div class="mini-row"><span>⚡ ${{it}}</span><div class="bar-track"><div class="bar-val" id="n2b-${{k}}" style="background:{acc1};"></div></div></div>`
).join("");

document.getElementById("n3-head").textContent = s3.headline;
document.getElementById("n3-rows").innerHTML = (s3.ui_items || ["3x More Leads", "Zero Missed Calls"]).slice(0,2).map((it, k) =>
  `<div class="mini-row"><span>📈 ${{it}}</span><span style="color:{acc2};">+${{240 + k*60}}%</span></div>`
).join("");

// Pre-create confetti pieces
const confColors = ["{acc1}", "{acc2}", "{accent_warm}", "{accent_amber}", "{accent_purple}"];
const confSvg = document.getElementById("confetti");
const confPieces = Array.from({{length: 24}}, (_, i) => {{
  const el = document.createElementNS("http://www.w3.org/2000/svg", "rect");
  el.setAttribute("width", "16"); el.setAttribute("height", "26"); el.setAttribute("rx", "4");
  el.setAttribute("fill", confColors[i % confColors.length]);
  el.style.opacity = "0";
  confSvg.appendChild(el);
  return {{ el, ang: (i / 24) * Math.PI * 2, spd: 260 + (i % 5) * 95, rot: (i % 2 ? 1 : -1) * 320 }};
}});

// Camera keyframes in world coordinates (cx, cy, scale) -> centers (cx, cy) at viewport (540, 860)
const CAM = [
  {{ cx: 1300, cy: 1050, s: 0.56 }}, // Scene 0: Full Master Architecture Overview
  {{ cx: 620,  cy: 1180, s: 1.48 }}, // Scene 1: Zoom into Node 1 (Problem / Leak Detector)
  {{ cx: 1300, cy: 1180, s: 1.48 }}, // Scene 2: Pan to Node 2 (Saddu.com AI Solution)
  {{ cx: 1980, cy: 1180, s: 1.48 }}, // Scene 3: Pan to Node 3 (Revenue Surge Curve)
  {{ cx: 1300, cy: 1790, s: 1.48 }}, // Scene 4: Zoom into Node 5 (Comment-to-DM Trigger)
  {{ cx: 1300, cy: 1220, s: 0.54 }}, // Scene 5: Zoom back out + Floating Saddu.com Sales Modal
];

function formatSub(txt) {{
  return txt.replace(/\\*([^*]+)\\*/g, '<span class="hl">$1</span>');
}}

window.renderFrame = function(t) {{
  const dur = Math.max(1, DATA.duration_s);
  document.getElementById("progress-bar").style.width = `${{clamp((t / dur) * 100, 0, 100)}}%`;
  const ringPhase = (t * 2.2) % 1;
  document.getElementById("call-icon").style.transform = `rotate(${{Math.sin(t * 24) * 15}}deg)`;
  document.getElementById("call-wave").style.transform = `scale(${{0.85 + ringPhase * 0.85}})`;
  document.getElementById("call-wave").style.opacity = String(1 - ringPhase);

  // Animate flowing dashed connectors continuously
  const dashOff = -(t * 75);
  document.querySelectorAll(".flow-line").forEach(p => p.setAttribute("stroke-dashoffset", dashOff));

  // Determine active scene
  let idx = DATA.scenes.length - 1;
  for (let i = 0; i < DATA.scenes.length; i++) {{
    if (t >= DATA.scenes[i].start_s && t < DATA.scenes[i].end_s) {{ idx = i; break; }}
  }}
  const sc = DATA.scenes[idx];
  const sDur = Math.max(0.2, sc.end_s - sc.start_s);
  const p = clamp((t - sc.start_s) / sDur, 0, 1);
  // Clean HUD: ringing call pill always visible

  // Smooth Camera Pan & Zoom between previous scene and current scene (0.65s glide)
  const prevCam = CAM[Math.max(0, idx - 1)];
  const curCam = CAM[Math.min(CAM.length - 1, idx)];
  const moveT = easeInOut(clamp((t - sc.start_s) / 0.65, 0, 1));
  const camX = lerp(prevCam.cx, curCam.cx, moveT) + Math.sin(t * 1.4) * 6;
  const camY = lerp(prevCam.cy, curCam.cy, moveT) + Math.cos(t * 1.2) * 5;
  const camS = lerp(prevCam.s, curCam.s, moveT);

  // Subtle camera micro-shake on Scene 0 sticker slam
  let shakeX = 0, shakeY = 0;
  if (idx === 0 && p > 0.25 && p < 0.35) {{
    shakeX = Math.sin(t * 95) * 8; shakeY = Math.cos(t * 85) * 6;
  }}
  const tx = 540 - camX * camS + shakeX;
  const ty = 850 - camY * camS + shakeY;
  document.getElementById("world").style.transform = `translate3d(${{tx}}px, ${{ty}}px, 0) scale(${{camS}})`;

  // Highlight active node
  for (let n = 1; n <= 6; n++) {{
    const el = document.getElementById(`node-${{n}}`);
    el.classList.toggle("active-glow", (idx === 1 && n === 1) || (idx === 2 && n === 2) || (idx === 3 && n === 3) || (idx === 4 && n === 5));
    const doneEl = document.getElementById(`done-${{n}}`);
    doneEl.style.opacity = (idx === 5 || (idx > n)) ? "1" : "0";
  }}

  // Scene 0: Tilted Sticker Slams over full architecture
  const stEl = document.getElementById("sticker");
  if (idx === 0) {{
    const labels = [DATA.service.toUpperCase(), "BUILD ONCE", "100% AUTOMATED"];
    const bgs = ["#0f172a", "{acc1}", "{accent_warm}"];
    const stage = Math.min(2, Math.floor(p * 3));
    const localP = (p * 3) - stage;
    const scVal = easeOutBack(clamp(localP * 3.5, 0, 1));
    stEl.textContent = labels[stage];
    stEl.style.background = bgs[stage];
    stEl.style.opacity = localP < 0.92 ? "1" : String(clamp((1 - localP) * 12, 0, 1));
    stEl.style.transform = `translate(-50%, -50%) rotate(${{stage % 2 === 0 ? -5 : 4}}deg) scale(${{scVal}})`;
  }} else {{
    stEl.style.opacity = "0";
  }}

  // Scene 1: Node 1 Leak Bars & Counter
  const p1 = idx > 1 ? 1 : (idx === 1 ? p : 0);
  [0, 1, 2].forEach(k => {{
    const el = document.getElementById(`n1b-${{k}}`);
    if (el) el.style.width = `${{Math.round(clamp((p1 - k*0.18)*2.2, 0, 1) * (88 - k*8))}}%`;
  }});
  document.getElementById("leak-pct").textContent = `${{Math.round(74 * clamp(p1 * 1.6, 0, 1))}}%`;

  // Scene 2: Node 2 AI Solution Bars
  const p2 = idx > 2 ? 1 : (idx === 2 ? p : 0);
  [0, 1, 2].forEach(k => {{
    const el = document.getElementById(`n2b-${{k}}`);
    if (el) el.style.width = `${{Math.round(clamp((p2 - k*0.18)*2.2, 0, 1) * 100)}}%`;
  }});

  // Scene 3: Node 3 Live Drawing Growth Curve
  const p3 = idx > 3 ? 1 : (idx === 3 ? p : 0);
  document.getElementById("growth-curve").setAttribute("stroke-dashoffset", String(600 * (1 - clamp(p3 * 1.5, 0, 1))));

  // Scene 4: Node 5 Comment Typing + Animated Cursor Clicking Post + Confetti!
  const p4 = idx > 4 ? 1 : (idx === 4 ? p : 0);
  const kw = DATA.cta_keyword || "AUTO";
  document.getElementById("typed-kw").textContent = kw.slice(0, Math.ceil(kw.length * clamp(p4 * 2.4, 0, 1)));
  const dmOp = clamp((p4 - 0.52) * 4, 0, 1);
  const dmEl = document.getElementById("dm-toast");
  dmEl.style.opacity = String(dmOp);
  dmEl.style.transform = `translateY(${{(1 - dmOp) * 20}}px)`;

  const curEl = document.getElementById("cursor");
  const ringEl = document.getElementById("click-ring");
  if (idx === 4) {{
    const cp = clamp((p4 - 0.28) / 0.24, 0, 1);
    const cx = lerp(860, 770, easeInOut(cp));
    const cy = lerp(1120, 865, easeInOut(cp));
    const clickScale = (p4 > 0.50 && p4 < 0.58) ? 0.82 : 1.0;
    curEl.style.opacity = "1";
    curEl.style.left = `${{cx}}px`; curEl.style.top = `${{cy}}px`;
    curEl.style.transform = `scale(${{clickScale}})`;
    if (p4 > 0.50 && p4 < 0.72) {{
      const rp = (p4 - 0.50) / 0.22;
      ringEl.style.opacity = String(1 - rp);
      ringEl.style.left = `${{cx - 30}}px`; ringEl.style.top = `${{cy - 30}}px`;
      ringEl.style.transform = `scale(${{0.5 + rp * 1.6}})`;
    }} else {{ ringEl.style.opacity = "0"; }}
  }} else if (idx === 5) {{
    // Cursor hovers & clicks WhatsApp / Call button on Sales Modal
    const cp = clamp((p - 0.25) / 0.35, 0, 1);
    const cx = lerp(820, 360, easeInOut(cp));
    const cy = lerp(1280, 1085, easeInOut(cp));
    curEl.style.opacity = String(clamp(p * 4, 0, 1));
    curEl.style.left = `${{cx}}px`; curEl.style.top = `${{cy}}px`;
    curEl.style.transform = `scale(${{(p > 0.62 && p < 0.70) ? 0.85 : 1}})`;
    ringEl.style.opacity = "0";
  }} else {{
    curEl.style.opacity = "0"; ringEl.style.opacity = "0";
  }}

  // Confetti burst when DM triggers on Scene 4
  if (idx === 4 && p4 > 0.52) {{
    const cfT = p4 - 0.52;
    confPieces.forEach(c => {{
      const x = 540 + Math.cos(c.ang) * c.spd * cfT * 1.8;
      const y = 880 + Math.sin(c.ang) * c.spd * cfT * 1.8 + 420 * cfT * cfT;
      c.el.setAttribute("x", x); c.el.setAttribute("y", y);
      c.el.setAttribute("transform", `rotate(${{c.rot * cfT}}, ${{x}}, ${{y}})`);
      c.el.style.opacity = String(clamp(1 - cfT * 1.8, 0, 1));
    }});
  }} else {{
    confPieces.forEach(c => c.el.style.opacity = "0");
  }}

  // Scene 5: Floating Saddu.com Sales Modal
  const modal = document.getElementById("cta-modal");
  if (idx === 5) {{
    const mp = easeOutBack(clamp(p * 3.0, 0, 1));
    modal.style.opacity = String(clamp(p * 4, 0, 1));
    modal.style.transform = `translate(-50%, -50%) scale(${{0.75 + 0.25 * mp}})`;
  }} else {{
    modal.style.opacity = "0";
  }}

  // Voiceover-Synced Floating Brand Icons (Excel, WhatsApp, CRM, Voice AI, Google, App, etc.)
  const voEl = document.getElementById("vo-icons");
  if (idx < DATA.scenes.length - 1 && sc.icons && sc.icons.length) {{
    voEl.innerHTML = sc.icons.map((ic, k) => {{
      const ip = easeOutBack(clamp((p - k*0.12)*3.4, 0, 1));
      const bob = Math.sin(t*3.2 + k*1.3) * 6;
      return `<div style="display:flex;align-items:center;gap:12px;background:rgba(15,23,42,0.9);color:#fff;border:3px solid rgba(255,255,255,0.22);padding:10px 22px 10px 12px;border-radius:24px;box-shadow:0 16px 38px rgba(0,0,0,0.32);transform:scale(${{ip}}) translateY(${{bob}}px);opacity:${{clamp(ip,0,1)}};"><div style="width:58px;height:58px;flex-shrink:0;">${{ic.svg}}</div><span style="font-size:24px;font-weight:900;">${{ic.label}}</span></div>`;
    }}).join("");
  }} else {{ voEl.innerHTML = ""; }}

  // Outlined Kinetic Subtitles
  let activeSub = "", chunkP = 1;
  for (const ch of sc.chunks || []) {{
    if (t >= ch.start_s && t <= ch.end_s + 0.08) {{
      activeSub = ch.text;
      chunkP = clamp((t - ch.start_s) / 0.14, 0, 1);
      break;
    }}
  }}
  const subEl = document.getElementById("subtitle");
  if (activeSub) {{
    subEl.style.display = "inline-block";
    subEl.innerHTML = formatSub(activeSub);
    subEl.style.transform = `scale(${{0.88 + 0.12 * easeOutBack(chunkP)}})`;
  }} else {{
    subEl.style.display = "none";
  }}
}};

window.renderFrame(0);
</script>
</body>
</html>"""
