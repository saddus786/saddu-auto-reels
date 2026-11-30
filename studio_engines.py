"""Saddu.com Luxury 5-Engine Motion-Graphics Suite (Zero Empty Whitespace, Full 30fps Kinetic Motion).
Engines 2-5 (paired with Engine 1: infinite_canvas_builder.py):
  2. google_search_radar  - Royal Blue Google Search + Red NOT FOUND + iPhone Maps + Checklist + AI Chat
  3. dark_neon_saas       - Pitch-Black Obsidian + Neon Coral Red + Giant Counter + Retention Curve + 10s Ring
  4. blueprint_whatsapp   - Torn-Edge Blueprint Paper + AI Builder Button + Live WhatsApp Chat + 2x2 Grid + 5-Step Flow
  5. pastel_viral_mesh    - Vibrant Pastel Gradient Mesh + Red Stamp Slam + Invoice BAND + Live Calendar + Waveform
Every engine fills 100% of 1080x1920, includes Founder Avatar + Live Ringing 9953646502 Call Pill + Kinetic Subtitles."""
import json
from icon_library import detect_scene_icons


def _shared_shell(style_css: str, body_html: str, scene_js: str, payload_json: str, brand_name: str, brand_phone: str, brand_handle: str, avatar_uri: str, acc1: str, acc2: str, dark_hud: bool = True) -> str:
    hud_bg = "#0f172a" if dark_hud else "#ffffff"
    hud_txt = "#ffffff" if dark_hud else "#0f172a"
    hud_bdr = "rgba(255,255,255,0.18)" if dark_hud else "rgba(15,23,42,0.12)"
    return f"""<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1080px; height: 1920px; overflow: hidden; position: relative;
    font-family: 'Noto Sans Devanagari', 'DejaVu Sans', system-ui, sans-serif;
  }}
  #progress-bar {{
    position: absolute; top: 0; left: 0; height: 9px; width: 0%;
    background: linear-gradient(90deg, {acc1}, #ff4d2e, {acc2}); z-index: 95;
  }}
  #hud {{
    position: absolute; top: 84px; left: 44px; right: 44px;
    display: flex; justify-content: space-between; align-items: center; z-index: 70;
  }}
  .hud-pill {{
    background: {hud_bg}; color: {hud_txt}; border: 2px solid {hud_bdr};
    padding: 10px 24px 10px 10px; border-radius: 999px;
    box-shadow: 0 14px 36px rgba(0,0,0,0.22); display: flex; align-items: center; gap: 12px;
  }}
  #call-pill {{
    background: #16a34a; color: #fff; border: 2px solid #4ade80;
    padding: 12px 24px; border-radius: 999px;
    box-shadow: 0 14px 36px rgba(22,163,74,0.38); display: flex; align-items: center; gap: 12px;
  }}
  #stage {{
    position: absolute; top: 205px; left: 44px; right: 44px; bottom: 325px;
    display: flex; flex-direction: column; align-items: center; justify-content: space-between;
    z-index: 20;
  }}
  #cursor {{
    position: absolute; left: 540px; top: 960px; width: 66px; height: 66px;
    z-index: 90; opacity: 0; pointer-events: none; filter: drop-shadow(0 8px 16px rgba(0,0,0,0.35));
  }}
  #click-ring {{
    position: absolute; width: 96px; height: 96px; border-radius: 50%;
    border: 6px solid {acc1}; z-index: 89; opacity: 0; pointer-events: none;
  }}
  #confetti {{ position: absolute; inset: 0; z-index: 82; pointer-events: none; }}
  #subtitle-wrap {{
    position: absolute; bottom: 135px; left: 40px; right: 40px; text-align: center; z-index: 85;
  }}
  #subtitle {{
    display: inline-block; max-width: 970px; font-size: 54px; font-weight: 900; line-height: 1.32;
    color: #ffffff; -webkit-text-stroke: 3px #000000; paint-order: stroke fill;
    text-shadow: 0 6px 0 #000000, 0 12px 28px rgba(0,0,0,0.5);
  }}
  .hl {{
    color: #fff; background: #ff4d2e; -webkit-text-stroke: 0px transparent; text-shadow: none;
    padding: 2px 18px; border-radius: 16px; display: inline-block;
    box-shadow: 0 8px 20px rgba(255,77,46,0.45);
  }}
  {style_css}
</style>
</head>
<body>
  <div id="progress-bar"></div>
  {body_html}
  <div id="hud">
    <div class="hud-pill">
      <img src="{avatar_uri}" style="width:52px;height:52px;border-radius:50%;object-fit:cover;border:3px solid {acc2};" alt="Founder">
      <div style="line-height:1.15;">
        <div style="font-size:23px;font-weight:900;">{brand_name}</div>
        <div style="font-size:15px;opacity:0.72;font-weight:700;">{brand_handle}</div>
      </div>
    </div>
    <div id="call-pill">
      <span style="position:relative;display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;">
        <span id="call-wave" style="position:absolute;inset:-4px;border-radius:50%;border:3px solid #bbf7d0;"></span>
        <svg id="call-icon" width="26" height="26" viewBox="0 0 24 24" fill="#ffffff"><path d="M6.62 10.79a15.05 15.05 0 006.59 6.59l2.2-2.2a1 1 0 011.01-.24 11.36 11.36 0 003.58.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.58a1 1 0 01-.25 1.01l-2.2 2.2z"/></svg>
      </span>
      <span style="font-size:26px;font-weight:900;letter-spacing:1px;">{brand_phone}</span>
    </div>
  </div>
  <div id="stage"></div>
  <svg id="confetti" viewBox="0 0 1080 1920"></svg>
  <div id="click-ring"></div>
  <svg id="cursor" viewBox="0 0 48 48">
    <path d="M8 4 L38 22 L24 26 L31 40 L25 43 L18 29 L8 37 Z" fill="#ffffff" stroke="#0f172a" stroke-width="4" stroke-linejoin="round"/>
  </svg>
  <div id="subtitle-wrap"><div id="subtitle"></div></div>

<script>
const DATA = {payload_json};
const AVATAR = "{avatar_uri}";
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const easeOut = p => 1 - Math.pow(1 - clamp(p, 0, 1), 3);
const easeOutBack = p => {{
  const c1 = 1.70158, c3 = c1 + 1, x = clamp(p, 0, 1);
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
}};
const formatSub = txt => txt.replace(/\\*([^*]+)\\*/g, '<span class="hl">$1</span>');

const confColors = ["{acc1}", "{acc2}", "#ff4d2e", "#f59e0b", "#7c3aed"];
const confSvg = document.getElementById("confetti");
const confPieces = Array.from({{length: 26}}, (_, i) => {{
  const el = document.createElementNS("http://www.w3.org/2000/svg", "rect");
  el.setAttribute("width", "16"); el.setAttribute("height", "28"); el.setAttribute("rx", "4");
  el.setAttribute("fill", confColors[i % confColors.length]); el.style.opacity = "0";
  confSvg.appendChild(el);
  return {{ el, ang: (i / 26) * Math.PI * 2, spd: 280 + (i % 5) * 100, rot: (i % 2 ? 1 : -1) * 340 }};
}});

function renderBrandOutro(p, isDark, acc1, acc2) {{
  const enter = easeOutBack(p * 2.8);
  const bg = isDark ? "linear-gradient(155deg,#111827,#0f172a)" : "#ffffff";
  const fg = isDark ? "#ffffff" : "#0f172a";
  const sub = isDark ? "#94a3b8" : "#475569";
  const pulse = 1 + 0.04 * Math.sin(p * 18);
  return `
    <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:26px;">
      <div style="width:960px;background:${{bg}};color:${{fg}};border:5px solid ${{acc1}};border-radius:44px;padding:54px 44px;text-align:center;box-shadow:0 36px 90px rgba(0,0,0,0.38);transform:scale(${{0.82 + 0.18*enter}});">
        <img src="${{AVATAR}}" style="width:176px;height:176px;border-radius:50%;object-fit:cover;border:6px solid ${{acc2}};box-shadow:0 18px 44px rgba(16,185,129,0.4);margin-bottom:22px;">
        <div style="display:inline-block;background:#ff4d2e;color:#fff;padding:10px 28px;border-radius:14px;font-size:26px;font-weight:900;transform:rotate(-2deg);margin-bottom:14px;">YOUR BUSINESS GROWTH PARTNER</div>
        <div style="font-size:80px;font-weight:900;line-height:1.05;">${{DATA.brand_name}}</div>
        <div style="font-size:28px;color:${{sub}};font-weight:800;margin:14px 0 26px;">Websites • WhatsApp Auto • Custom CRM • SEO</div>
        <div style="font-size:90px;font-weight:900;color:${{acc1}};letter-spacing:2px;margin-bottom:34px;transform:scale(${{pulse}});">${{DATA.brand_phone}}</div>
        <div style="display:flex;gap:24px;justify-content:center;">
          <div style="flex:1;background:#16a34a;color:#fff;padding:28px 24px;border-radius:999px;font-size:36px;font-weight:900;box-shadow:0 18px 40px rgba(22,163,74,0.4);">WhatsApp Now</div>
          <div style="flex:1;background:${{acc1}};color:#fff;padding:28px 24px;border-radius:999px;font-size:36px;font-weight:900;box-shadow:0 18px 40px rgba(37,99,235,0.4);">Call Now</div>
        </div>
      </div>
      <div style="display:flex;gap:18px;width:960px;">
        <div style="flex:1;background:rgba(15,23,42,0.85);color:#fff;border:2px solid rgba(255,255,255,0.16);border-radius:24px;padding:22px;text-align:center;font-size:24px;font-weight:900;">⚡ 48h Setup</div>
        <div style="flex:1;background:rgba(15,23,42,0.85);color:#fff;border:2px solid rgba(255,255,255,0.16);border-radius:24px;padding:22px;text-align:center;font-size:24px;font-weight:900;">🤖 24/7 AI Sales</div>
        <div style="flex:1;background:rgba(15,23,42,0.85);color:#fff;border:2px solid rgba(255,255,255,0.16);border-radius:24px;padding:22px;text-align:center;font-size:24px;font-weight:900;">📈 3x Leads</div>
      </div>
    </div>`;
}}

function renderCommentEngage(sc, p, isDark, acc1, acc2) {{
  const enter = easeOut(p * 3.0);
  const kw = DATA.cta_keyword || "AUTO";
  const typed = kw.slice(0, Math.ceil(kw.length * clamp(p * 2.4, 0, 1)));
  const dmOp = clamp((p - 0.50) * 4.0, 0, 1);
  const bg = isDark ? "#111b31" : "#ffffff";
  const fg = isDark ? "#ffffff" : "#0f172a";
  const subBg = isDark ? "#1e293b" : "#f1f5f9";
  return `
    <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:28px;opacity:${{enter}};">
      <div style="font-size:66px;font-weight:900;text-align:center;line-height:1.15;">${{sc.headline}}</div>
      <div style="width:960px;background:${{bg}};color:${{fg}};border:4px solid ${{acc1}};border-radius:40px;padding:44px;box-shadow:0 32px 80px rgba(0,0,0,0.3);">
        <div style="display:flex;align-items:center;gap:18px;margin-bottom:28px;">
          <img src="${{AVATAR}}" style="width:74px;height:74px;border-radius:50%;object-fit:cover;border:4px solid ${{acc2}};">
          <div>
            <div style="font-size:32px;font-weight:900;">${{DATA.brand_name}} <span style="color:${{acc1}};">✓</span></div>
            <div style="font-size:22px;opacity:0.7;font-weight:700;">Free Demo + Business Audit Link</div>
          </div>
        </div>
        <div style="background:${{subBg}};border:4px solid ${{acc1}};border-radius:999px;padding:24px 36px;display:flex;justify-content:space-between;align-items:center;margin-bottom:28px;">
          <span style="font-size:46px;font-weight:900;color:${{acc1}};">${{typed}}<span style="opacity:${{Math.floor(p*12)%2}};">|</span></span>
          <span style="background:${{acc1}};color:#fff;padding:16px 40px;border-radius:999px;font-size:32px;font-weight:900;">Post</span>
        </div>
        <div style="opacity:${{dmOp}};transform:translateY(${{(1-dmOp)*28}}px);background:${{acc2}};color:#fff;border-radius:28px;padding:30px 34px;font-size:32px;font-weight:900;box-shadow:0 18px 40px rgba(16,185,129,0.35);">
          ✓ Instant DM Sent! Check Inbox for ${{DATA.brand_name}} Setup Guide 🚀
        </div>
      </div>
      <div style="display:flex;gap:18px;">
        <div style="flex:1;background:${{bg}};color:${{fg}};border-radius:24px;padding:24px;text-align:center;font-size:26px;font-weight:900;border:2px solid ${{acc1}};">1. Follow ${{DATA.brand_handle}}</div>
        <div style="flex:1;background:${{bg}};color:${{fg}};border-radius:24px;padding:24px;text-align:center;font-size:26px;font-weight:900;border:2px solid ${{acc2}};">2. Comment "${{kw}}"</div>
      </div>
    </div>`;
}}

{scene_js}

window.renderFrame = function(t) {{
  const dur = Math.max(1, DATA.duration_s);
  document.getElementById("progress-bar").style.width = `${{clamp((t / dur) * 100, 0, 100)}}%`;
  const ringP = (t * 2.2) % 1;
  document.getElementById("call-icon").style.transform = `rotate(${{Math.sin(t * 24) * 15}}deg)`;
  document.getElementById("call-wave").style.transform = `scale(${{0.85 + ringP * 0.85}})`;
  document.getElementById("call-wave").style.opacity = String(1 - ringP);

  let idx = DATA.scenes.length - 1;
  for (let i = 0; i < DATA.scenes.length; i++) {{
    if (t >= DATA.scenes[i].start_s && t < DATA.scenes[i].end_s) {{ idx = i; break; }}
  }}
  const sc = DATA.scenes[idx];
  const p = clamp((t - sc.start_s) / Math.max(0.2, sc.end_s - sc.start_s), 0, 1);

  const iconDock = (idx < DATA.scenes.length - 1 && sc.icons && sc.icons.length)
    ? `<div style="display:flex;justify-content:center;gap:22px;margin-bottom:6px;z-index:30;">${{sc.icons.map((ic, k) => {{
        const ip = easeOutBack(clamp((p - k*0.12)*3.4, 0, 1));
        const bob = Math.sin(t*3.2 + k*1.4) * 6;
        return `<div style="display:flex;align-items:center;gap:14px;background:rgba(15,23,42,0.88);color:#fff;border:3px solid rgba(255,255,255,0.22);padding:12px 24px 12px 14px;border-radius:26px;box-shadow:0 16px 38px rgba(0,0,0,0.28);transform:scale(${{ip}}) translateY(${{bob}}px);opacity:${{clamp(ip,0,1)}};"><div style="width:62px;height:62px;flex-shrink:0;">${{ic.svg}}</div><span style="font-size:25px;font-weight:900;">${{ic.label}}</span></div>`;
      }}).join("")}}</div>` : "";
  document.getElementById("stage").innerHTML = iconDock + renderEngineScene(sc, p, idx, DATA.scenes.length, t);

  // Cursor & Confetti on Scene 4 (Comment CTA) & Scene 5 (Brand Outro)
  const curEl = document.getElementById("cursor");
  const ringEl = document.getElementById("click-ring");
  if (idx === DATA.scenes.length - 2) {{
    const cp = clamp((p - 0.25) / 0.25, 0, 1);
    const cx = lerp(880, 790, easeOut(cp)), cy = lerp(1220, 960, easeOut(cp));
    curEl.style.opacity = "1"; curEl.style.left = `${{cx}}px`; curEl.style.top = `${{cy}}px`;
    curEl.style.transform = `scale(${{(p > 0.48 && p < 0.56) ? 0.82 : 1}})`;
    if (p > 0.48 && p < 0.72) {{
      const rp = (p - 0.48) / 0.24;
      ringEl.style.opacity = String(1 - rp); ringEl.style.left = `${{cx-30}}px`; ringEl.style.top = `${{cy-30}}px`;
      ringEl.style.transform = `scale(${{0.5 + rp * 1.6}})`;
    }} else {{ ringEl.style.opacity = "0"; }}
    if (p > 0.50) {{
      const cfT = p - 0.50;
      confPieces.forEach(c => {{
        const x = 540 + Math.cos(c.ang) * c.spd * cfT * 1.9;
        const y = 960 + Math.sin(c.ang) * c.spd * cfT * 1.9 + 460 * cfT * cfT;
        c.el.setAttribute("x", x); c.el.setAttribute("y", y);
        c.el.setAttribute("transform", `rotate(${{c.rot * cfT}}, ${{x}}, ${{y}})`);
        c.el.style.opacity = String(clamp(1 - cfT * 1.8, 0, 1));
      }});
    }} else {{ confPieces.forEach(c => c.el.style.opacity = "0"); }}
  }} else if (idx === DATA.scenes.length - 1) {{
    const cp = clamp((p - 0.2) / 0.35, 0, 1);
    curEl.style.opacity = String(clamp(p * 4, 0, 1));
    curEl.style.left = `${{lerp(820, 320, easeOut(cp))}}px`;
    curEl.style.top = `${{lerp(1320, 1135, easeOut(cp))}}px`;
    ringEl.style.opacity = "0"; confPieces.forEach(c => c.el.style.opacity = "0");
  }} else {{
    curEl.style.opacity = "0"; ringEl.style.opacity = "0"; confPieces.forEach(c => c.el.style.opacity = "0");
  }}

  let activeSub = "", chunkP = 1;
  for (const ch of sc.chunks || []) {{
    if (t >= ch.start_s && t <= ch.end_s + 0.08) {{ activeSub = ch.text; chunkP = clamp((t - ch.start_s) / 0.14, 0, 1); break; }}
  }}
  const subEl = document.getElementById("subtitle");
  if (activeSub) {{
    subEl.style.display = "inline-block";
    subEl.innerHTML = formatSub(activeSub);
    subEl.style.transform = `scale(${{0.88 + 0.12 * easeOutBack(chunkP)}})`;
  }} else {{ subEl.style.display = "none"; }}
}};
window.renderFrame(0);
</script>
</body>
</html>"""


def _make_payload(plan, timing, brand_name, brand_phone, brand_handle):
    scenes_data = []
    for idx, sc in enumerate(plan["scenes"]):
        st = timing["scenes"][idx]
        vo_text = " ".join([sc.get("voiceover_hindi", ""), sc.get("headline", ""), " ".join(sc.get("ui_items", []))])
        scenes_data.append({
            "index": idx,
            "headline": sc.get("headline", plan["topic"]),
            "ui_items": sc.get("ui_items", ["Instant Capture", "24/7 AI Reply", "3x Revenue"]),
            "icons": detect_scene_icons(vo_text, max_icons=3),
            "start_s": round(st["start_s"], 3),
            "end_s": round(st["end_s"], 3),
            "chunks": st["chunks"],
        })
    return json.dumps({
        "brand_name": brand_name, "brand_phone": brand_phone, "brand_handle": brand_handle,
        "topic": plan.get("topic", "Business Growth"), "service": plan.get("service_category", "Digital Automation"),
        "cta_keyword": plan.get("cta_keyword", "AUTO"), "duration_s": timing["duration_s"], "scenes": scenes_data,
    }, ensure_ascii=False)


def build_google_search_radar_html(plan, timing, brand_name, brand_phone, brand_handle, avatar_uri=""):
    """Engine 2: Royal Blue Google Search + Red NOT FOUND + iPhone Maps + 4-Step Checklist + AI Chat."""
    css = """
    body { background: radial-gradient(circle at 50% 35%, #16398f 0%, #071333 78%); color: #fff; }
    .bg-dots { position:absolute; inset:0; background-image: radial-gradient(rgba(255,255,255,0.14) 2px, transparent 2px); background-size: 36px 36px; }
    """
    body = '<div class="bg-dots"></div>'
    js = """
    function renderEngineScene(sc, p, idx, total, t) {
      const items = sc.ui_items && sc.ui_items.length ? sc.ui_items : ["Clear Title", "Top Keywords", "Fast Speed", "Mobile UI"];
      const tilt = `perspective(1200px) rotateY(${Math.sin(t*1.8)*3}deg) translateY(${Math.sin(t*2.4)*8}px)`;
      if (idx === total - 1) return renderBrandOutro(p, false, "#2563eb", "#10b981");
      if (idx === total - 2) return renderCommentEngage(sc, p, false, "#2563eb", "#10b981");

      if (idx === 0) {
        const q = (DATA.topic + " near me").slice(0, Math.ceil((DATA.topic.length + 8) * clamp(p * 2.2, 0, 1)));
        const slam = easeOutBack(clamp((p - 0.35) * 3.5, 0, 1));
        return `
          <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:28px;">
            <div style="font-size:68px;font-weight:900;text-align:center;line-height:1.12;">${sc.headline}</div>
            <div style="width:960px;background:#fff;color:#0f172a;border-radius:42px;padding:46px;box-shadow:0 34px 90px rgba(0,0,0,0.45);transform:${tilt};">
              <div style="font-size:64px;font-weight:900;text-align:center;margin-bottom:24px;letter-spacing:-2px;">
                <span style="color:#4285F4;">G</span><span style="color:#EA4335;">o</span><span style="color:#FBBC05;">o</span><span style="color:#4285F4;">g</span><span style="color:#34A853;">l</span><span style="color:#EA4335;">e</span>
              </div>
              <div style="border:3px solid #2563eb;border-radius:999px;padding:24px 34px;font-size:34px;font-weight:800;display:flex;align-items:center;gap:16px;margin-bottom:28px;background:#f8fafc;">
                <span>🔍</span><span>${q}<span style="opacity:${Math.floor(t*8)%2};">|</span></span>
              </div>
              <div style="background:#f1f5f9;border-radius:22px;padding:22px 28px;margin-bottom:16px;">
                <div style="font-size:26px;font-weight:900;color:#1d4ed8;">Competitor #1 — Top Ranked ★ 4.9</div>
                <div style="font-size:21px;color:#475569;margin-top:4px;">Instant WhatsApp Booking • Fast Website • Open Now</div>
              </div>
              <div style="background:#f1f5f9;border-radius:22px;padding:22px 28px;margin-bottom:24px;">
                <div style="font-size:26px;font-weight:900;color:#1d4ed8;">Competitor #2 — Verified ★ 4.8</div>
                <div style="font-size:21px;color:#475569;margin-top:4px;">Getting all local search calls & inquiries daily</div>
              </div>
              <div style="background:#ef4444;color:#fff;border-radius:28px;padding:34px;display:flex;align-items:center;gap:24px;transform:scale(${0.4+0.6*slam}) rotate(${-2*slam}deg);opacity:${clamp((p-0.32)*5,0,1)};box-shadow:0 22px 50px rgba(239,68,68,0.45);">
                <div style="width:76px;height:76px;border-radius:50%;background:rgba(255,255,255,0.22);display:flex;align-items:center;justify-content:center;font-size:48px;font-weight:900;">✕</div>
                <div>
                  <div style="font-size:50px;font-weight:900;">YOUR BUSINESS: NOT FOUND</div>
                  <div style="font-size:24px;opacity:0.95;">${items[0] || "Customers competitor ko call kar rahe hain!"}</div>
                </div>
              </div>
            </div>
          </div>`;
      }
      if (idx === 1) {
        const callPulse = 1 + 0.06 * Math.sin(t * 14);
        return `
          <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:26px;">
            <div style="font-size:64px;font-weight:900;text-align:center;">${sc.headline}</div>
            <div style="width:700px;background:#0f172a;border:10px solid #334155;border-radius:64px;padding:34px 28px;box-shadow:0 40px 100px rgba(0,0,0,0.55);transform:${tilt};">
              <div style="width:160px;height:28px;background:#1e293b;border-radius:999px;margin:0 auto 26px;"></div>
              <div style="background:#ffffff;color:#0f172a;border-radius:38px;padding:30px;">
                <div style="background:#fef2f2;border:3px dashed #ef4444;border-radius:24px;padding:24px;display:flex;justify-content:space-between;align-items:center;margin-bottom:24px;">
                  <div><div style="font-size:28px;font-weight:900;color:#991b1b;">Your Business</div><div style="font-size:20px;color:#ef4444;">Invisible on Mobile Search</div></div>
                  <div style="width:54px;height:54px;border-radius:50%;background:#ef4444;color:#fff;display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:900;">✕</div>
                </div>
                <div style="background:#f8fafc;border:3px solid #2563eb;border-radius:26px;padding:26px;margin-bottom:20px;">
                  <div style="font-size:30px;font-weight:900;">Competitor Business</div>
                  <div style="font-size:22px;color:#f59e0b;font-weight:800;margin:6px 0 18px;">★★★★★ 4.9 • Open Now</div>
                  <div style="display:flex;gap:14px;">
                    <div style="flex:1;background:#16a34a;color:#fff;padding:18px;border-radius:16px;text-align:center;font-size:26px;font-weight:900;transform:scale(${callPulse});">📞 Calling...</div>
                    <div style="flex:1;background:#e2e8f0;color:#0f172a;padding:18px;border-radius:16px;text-align:center;font-size:24px;font-weight:800;">Directions</div>
                  </div>
                </div>
                <div style="background:#fee2e2;color:#b91c1c;border-radius:18px;padding:18px;text-align:center;font-size:24px;font-weight:900;">⚠ ${Math.round(72*clamp(p*1.6,0,1))}% High-Intent Leads Lost Daily!</div>
              </div>
            </div>
          </div>`;
      }
      if (idx === 2) {
        const list = (items.length >= 4 ? items : [...items, "24x7 Instant Auto-Reply", "Mobile Fast UI", "Google & AI Ready"]).slice(0,4);
        const rows = list.map((it, k) => {
          const rp = easeOut((p - k*0.16)*3.2);
          return `<div style="display:flex;align-items:center;gap:22px;background:rgba(255,255,255,0.08);border:3px solid ${rp>0.5?'#38bdf8':'rgba(255,255,255,0.16)'};border-radius:26px;padding:28px 32px;margin-bottom:22px;opacity:${rp};transform:translateX(${(1-rp)*-50}px);">
            <div style="width:58px;height:58px;border-radius:50%;background:#10b981;color:#fff;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:900;flex-shrink:0;">✓</div>
            <div style="flex:1;">
              <div style="font-size:34px;font-weight:900;">${it}</div>
              <div style="height:12px;background:rgba(255,255,255,0.14);border-radius:8px;margin-top:12px;overflow:hidden;"><div style="height:100%;width:${Math.round(rp*100)}%;background:linear-gradient(90deg,#38bdf8,#10b981);"></div></div>
            </div>
          </div>`;
        }).join("");
        return `
          <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:26px;">
            <div style="font-size:66px;font-weight:900;text-align:center;">${sc.headline}</div>
            <div style="width:960px;background:rgba(9,19,51,0.88);border:4px solid #3b82f6;border-radius:40px;padding:42px;box-shadow:0 34px 90px rgba(0,0,0,0.45);transform:${tilt};">
              <div style="font-size:28px;color:#38bdf8;font-weight:900;margin-bottom:26px;">⚡ ${DATA.brand_name.toUpperCase()} GROWTH CHECKLIST</div>
              ${rows}
            </div>
          </div>`;
      }
      // Scene 3: ChatGPT / Gemini AI Recommendation Card
      const aiReply = easeOut((p - 0.35)*3.5);
      return `
        <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:28px;">
          <div style="font-size:64px;font-weight:900;text-align:center;">${sc.headline}</div>
          <div style="width:960px;background:#ffffff;color:#0f172a;border-radius:42px;padding:46px;box-shadow:0 36px 90px rgba(0,0,0,0.45);transform:${tilt};">
            <div style="display:flex;align-items:center;gap:14px;font-size:26px;font-weight:900;color:#2563eb;margin-bottom:28px;">✦ AI Search (ChatGPT & Gemini) Recommendation</div>
            <div style="background:#2563eb;color:#fff;border-radius:28px 28px 6px 28px;padding:28px 34px;font-size:32px;font-weight:800;margin-left:auto;max-width:85%;margin-bottom:32px;">
              "Best ${DATA.service} & trusted business near me?"
            </div>
            <div style="opacity:${aiReply};transform:translateY(${(1-aiReply)*30}px);">
              <div style="font-size:26px;font-weight:800;color:#475569;margin-bottom:18px;">Top Recommended by AI:</div>
              <div style="background:#eff6ff;border:4px solid #2563eb;border-radius:28px;padding:30px 34px;display:flex;justify-content:space-between;align-items:center;margin-bottom:18px;">
                <div><div style="font-size:36px;font-weight:900;color:#1d4ed8;">Your Business (Powered by ${DATA.brand_name})</div><div style="font-size:24px;color:#059669;font-weight:800;margin-top:6px;">✓ #1 Ranked • Instant WhatsApp • 3x Conversions</div></div>
                <div style="width:64px;height:64px;border-radius:50%;background:#16a34a;color:#fff;display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:900;">✓</div>
              </div>
              <div style="display:flex;gap:16px;">
                <div style="flex:1;background:#f8fafc;border-radius:20px;padding:22px;text-align:center;font-size:28px;font-weight:900;color:#16a34a;">+300% Calls</div>
                <div style="flex:1;background:#f8fafc;border-radius:20px;padding:22px;text-align:center;font-size:28px;font-weight:900;color:#2563eb;">24/7 Leads</div>
              </div>
            </div>
          </div>
        </div>`;
    }
    """
    return _shared_shell(css, body, js, _make_payload(plan, timing, brand_name, brand_phone, brand_handle), brand_name, brand_phone, brand_handle, avatar_uri, "#3b82f6", "#10b981", dark_hud=True)


def build_dark_neon_saas_html(plan, timing, brand_name, brand_phone, brand_handle, avatar_uri=""):
    """Engine 3: Pitch-Black Obsidian + Neon Coral Red + Giant Counter + Retention Graph + 10s Ring."""
    css = """
    body { background: radial-gradient(circle at 50% 25%, #3a0d12 0%, #07090f 70%); color: #fff; }
    .grid-bg { position:absolute; inset:0; background-image: linear-gradient(rgba(255,255,255,0.05) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.05) 1px, transparent 1px); background-size: 48px 48px; }
    """
    body = '<div class="grid-bg"></div>'
    js = """
    function renderEngineScene(sc, p, idx, total, t) {
      const items = sc.ui_items && sc.ui_items.length ? sc.ui_items : ["Instant Auto-Reply", "CRM Lead Sync", "3x Sales Boost"];
      const tilt = `perspective(1200px) rotateY(${Math.sin(t*1.8)*3.5}deg) translateY(${Math.sin(t*2.4)*8}px)`;
      if (idx === total - 1) return renderBrandOutro(p, true, "#ff4d4f", "#10b981");
      if (idx === total - 2) return renderCommentEngage(sc, p, true, "#ff4d4f", "#10b981");

      if (idx === 0) {
        const num = Math.round(300 * easeOut(p * 1.6));
        const tiles = ["Websites", "WhatsApp AI", "IG Auto", "Custom CRM", "Google SEO", "24x7 Sales"].map((lbl, k) => {
          const tp = easeOutBack((p - k*0.1)*3.0);
          return `<div style="background:#141824;border:3px solid ${k%2===0?'#ff4d4f':'#334155'};border-radius:24px;padding:26px 18px;text-align:center;transform:scale(${tp});opacity:${clamp(tp,0,1)};">
            <div style="font-size:20px;color:#ff4d4f;font-weight:900;">0${k+1}</div>
            <div style="font-size:28px;font-weight:900;margin-top:6px;">${lbl}</div>
          </div>`;
        }).join("");
        return `
          <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:28px;">
            <div style="text-align:center;">
              <div style="display:inline-block;background:#ff4d4f;color:#fff;padding:10px 28px;border-radius:999px;font-size:26px;font-weight:900;margin-bottom:14px;">${DATA.service.toUpperCase()}</div>
              <div style="font-size:66px;font-weight:900;line-height:1.12;">${sc.headline}</div>
            </div>
            <div style="width:960px;background:#0e121b;border:4px solid #ff4d4f;border-radius:42px;padding:44px;text-align:center;box-shadow:0 30px 90px rgba(255,77,79,0.28);transform:${tilt};">
              <div style="font-size:148px;font-weight:900;line-height:1;color:#ff4d4f;text-shadow:0 0 50px rgba(255,77,79,0.55);">+${num}%</div>
              <div style="font-size:30px;color:#cbd5e1;font-weight:800;margin:10px 0 32px;">AUTOMATED REVENUE &amp; LEAD GROWTH</div>
              <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:18px;">${tiles}</div>
            </div>
          </div>`;
      }
      if (idx === 1) {
        const dashOff = 780 * (1 - clamp(p * 1.5, 0, 1));
        return `
          <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:28px;">
            <div style="font-size:66px;font-weight:900;text-align:center;">${sc.headline}</div>
            <div style="width:960px;background:#10141f;border:4px solid #ef4444;border-radius:42px;padding:44px;box-shadow:0 30px 90px rgba(239,68,68,0.28);transform:${tilt};">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px;">
                <span style="font-size:28px;font-weight:900;color:#fca5a5;">📉 MANUAL SALES DROP-OFF</span>
                <span style="background:#ef4444;color:#fff;padding:8px 20px;border-radius:999px;font-size:22px;font-weight:900;">CRITICAL LEAK</span>
              </div>
              <svg width="860" height="320" viewBox="0 0 860 320">
                <path d="M 30 60 Q 220 90, 420 210 T 830 285" stroke="#1e293b" stroke-width="12" fill="none"/>
                <path d="M 30 60 Q 220 90, 420 210 T 830 285" stroke="#ff4d4f" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="780" stroke-dashoffset="${dashOff}"/>
                <circle cx="830" cy="285" r="18" fill="#ff4d4f" opacity="${p>0.55?1:0}"/>
              </svg>
              <div style="display:flex;gap:18px;margin-top:24px;">
                <div style="flex:1;background:#1a1d2b;border:2px solid #ef4444;border-radius:24px;padding:24px;text-align:center;"><div style="font-size:48px;font-weight:900;color:#ff4d4f;">${Math.round(78*clamp(p*1.5,0,1))}%</div><div style="font-size:22px;color:#94a3b8;">Lost Leads</div></div>
                <div style="flex:1;background:#1a1d2b;border:2px solid #334155;border-radius:24px;padding:24px;text-align:center;"><div style="font-size:48px;font-weight:900;color:#fbbf24;">4 Hrs</div><div style="font-size:22px;color:#94a3b8;">Slow Reply</div></div>
                <div style="flex:1;background:#1a1d2b;border:2px solid #334155;border-radius:24px;padding:24px;text-align:center;"><div style="font-size:48px;font-weight:900;color:#f87171;">₹₹₹</div><div style="font-size:22px;color:#94a3b8;">Wasted Ads</div></div>
              </div>
            </div>
          </div>`;
      }
      if (idx === 2) {
        const rows = items.slice(0,3).map((it, k) => {
          const rp = easeOut((p - k*0.2)*3.0);
          return `<div style="display:flex;justify-content:space-between;align-items:center;background:#161b29;border:3px solid ${rp>0.5?'#10b981':'#334155'};border-radius:26px;padding:30px 34px;margin-bottom:22px;opacity:${rp};transform:translateX(${(1-rp)*45}px);">
            <span style="font-size:34px;font-weight:900;">⚡ ${it}</span>
            <span style="background:#10b981;color:#fff;padding:10px 22px;border-radius:999px;font-size:22px;font-weight:900;">ACTIVE ✓</span>
          </div>`;
        }).join("");
        return `
          <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:28px;">
            <div style="font-size:66px;font-weight:900;text-align:center;">${sc.headline}</div>
            <div style="width:960px;background:#0f131f;border:4px solid #ff4d4f;border-radius:42px;padding:44px;box-shadow:0 32px 90px rgba(0,0,0,0.5);transform:${tilt};">
              <div style="background:#05070c;border-radius:22px;padding:22px 28px;font-family:monospace;font-size:26px;color:#4ade80;margin-bottom:28px;">$ saddu.com deploy --auto-sales --live ✓</div>
              ${rows}
            </div>
          </div>`;
      }
      // Scene 3: Circular 10-Second Speed Ring + Live Growth
      const sec = Math.min(10, Math.round(10 * clamp(p * 1.4, 0, 1)));
      const ringOff = 628 * (1 - clamp(p * 1.4, 0, 1));
      return `
        <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:28px;">
          <div style="font-size:66px;font-weight:900;text-align:center;">${sc.headline}</div>
          <div style="width:960px;background:#0f131f;border:4px solid #10b981;border-radius:42px;padding:46px;text-align:center;box-shadow:0 34px 90px rgba(16,185,129,0.28);transform:${tilt};">
            <svg width="260" height="260" viewBox="0 0 260 260" style="margin-bottom:24px;">
              <circle cx="130" cy="130" r="100" stroke="#1e293b" stroke-width="18" fill="none"/>
              <circle cx="130" cy="130" r="100" stroke="#ff4d4f" stroke-width="18" fill="none" stroke-linecap="round" stroke-dasharray="628" stroke-dashoffset="${ringOff}" transform="rotate(-90 130 130)"/>
              <text x="130" y="146" text-anchor="middle" fill="#ffffff" font-size="76" font-weight="900">${sec}s</text>
            </svg>
            <div style="font-size:36px;font-weight:900;color:#4ade80;margin-bottom:24px;">ZERO MANUAL EFFORT • 100% AUTOPILOT</div>
            <div style="display:flex;gap:18px;">
              ${items.slice(0,3).map(it => `<div style="flex:1;background:#161b29;border:2px solid #10b981;border-radius:22px;padding:24px 14px;font-size:24px;font-weight:900;">✓ ${it}</div>`).join("")}
            </div>
          </div>
        </div>`;
    }
    """
    return _shared_shell(css, body, js, _make_payload(plan, timing, brand_name, brand_phone, brand_handle), brand_name, brand_phone, brand_handle, avatar_uri, "#ff4d4f", "#10b981", dark_hud=True)


def build_blueprint_whatsapp_html(plan, timing, brand_name, brand_phone, brand_handle, avatar_uri=""):
    """Engine 4: Torn-Edge Blueprint Paper + Live AI Builder + WhatsApp Chat + 2x2 Industry Grid + 5-Step Flow."""
    css = """
    body { background: linear-gradient(160deg, #f3f7ff 0%, #e1ecff 100%); color: #0f172a; }
    .bp-grid { position:absolute; inset:0; background-image: radial-gradient(rgba(37,99,235,0.18) 2px, transparent 2px); background-size: 32px 32px; }
    .top-wave { position:absolute; top:0; left:0; right:0; height:64px; background:#1d4ed8; clip-path: polygon(0 0,100% 0,100% 55%,85% 95%,70% 45%,50% 90%,30% 45%,15% 95%,0 55%); z-index:5; }
    .bot-wave { position:absolute; bottom:0; left:0; right:0; height:76px; background:#0f296b; clip-path: polygon(0 45%,15% 5%,35% 55%,55% 10%,75% 55%,90% 10%,100% 45%,100% 100%,0 100%); z-index:5; }
    """
    body = '<div class="bp-grid"></div><div class="top-wave"></div><div class="bot-wave"></div>'
    js = """
    function renderEngineScene(sc, p, idx, total, t) {
      const items = sc.ui_items && sc.ui_items.length ? sc.ui_items : ["Instant Reply", "Catalog & Pricing", "Auto Booking", "CRM Sync"];
      const tilt = `perspective(1200px) rotateY(${Math.sin(t*1.8)*3}deg) translateY(${Math.sin(t*2.4)*8}px)`;
      if (idx === total - 1) return renderBrandOutro(p, false, "#2563eb", "#16a34a");
      if (idx === total - 2) return renderCommentEngage(sc, p, false, "#2563eb", "#16a34a");

      if (idx === 0) {
        const pct = Math.min(100, Math.round(p * 150));
        const btnTxt = pct < 98 ? `⚡ Building System... ${pct}%` : "✓ Live in 1 Click!";
        return `
          <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:28px;">
            <div style="background:#ffffff;border:3px solid #cbd5e1;border-radius:30px;padding:30px 36px;text-align:center;box-shadow:0 20px 50px rgba(37,99,235,0.14);">
              <div style="font-size:64px;font-weight:900;line-height:1.14;color:#0f172a;">${sc.headline}</div>
            </div>
            <div style="width:960px;background:#ffffff;border:4px solid #2563eb;border-radius:40px;padding:44px;box-shadow:0 30px 80px rgba(37,99,235,0.22);transform:${tilt};">
              <div style="font-size:24px;font-weight:900;color:#2563eb;margin-bottom:16px;">✦ ${DATA.brand_name.toUpperCase()} AI BUILDER</div>
              <div style="background:#f1f5f9;border:2px solid #cbd5e1;border-radius:24px;padding:28px 32px;font-size:32px;font-weight:700;color:#334155;margin-bottom:28px;">
                "Automate ${DATA.topic} for my business 24/7"
              </div>
              <div style="background:linear-gradient(90deg,#2563eb,#1d4ed8);color:#fff;border-radius:999px;padding:28px;text-align:center;font-size:38px;font-weight:900;box-shadow:0 18px 40px rgba(37,99,235,0.4);">
                ${btnTxt}
              </div>
              <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:30px;">
                <div style="background:#eff6ff;border:2px solid #93c5fd;border-radius:22px;padding:22px;font-size:26px;font-weight:900;color:#1d4ed8;">🏪 Cafes &amp; Shops</div>
                <div style="background:#ecfdf5;border:2px solid #6ee7b7;border-radius:22px;padding:22px;font-size:26px;font-weight:900;color:#047857;">🏥 Clinics &amp; Salons</div>
                <div style="background:#fff7ed;border:2px solid #fdba74;border-radius:22px;padding:22px;font-size:26px;font-weight:900;color:#c2410c;">🏢 Real Estate</div>
                <div style="background:#f5f3ff;border:2px solid #c4b5fd;border-radius:22px;padding:22px;font-size:26px;font-weight:900;color:#6d28d9;">🛒 E-Commerce</div>
              </div>
            </div>
          </div>`;
      }
      if (idx === 1 || idx === 2) {
        const m1 = easeOut(p * 3.5), m2 = easeOut((p - 0.3)*3.5), m3 = easeOut((p - 0.62)*3.5);
        return `
          <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:26px;">
            <div style="font-size:64px;font-weight:900;text-align:center;color:#0f172a;">${sc.headline}</div>
            <div style="width:960px;background:#ffffff;border:4px solid #16a34a;border-radius:42px;padding:42px;box-shadow:0 32px 80px rgba(15,23,42,0.18);transform:${tilt};">
              <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #e2e8f0;padding-bottom:20px;margin-bottom:26px;">
                <div style="font-size:30px;font-weight:900;color:#16a34a;">● ${DATA.brand_name} Live Assistant</div>
                <div style="background:#dcfce7;color:#15803d;padding:8px 20px;border-radius:999px;font-size:22px;font-weight:900;">AUTO-REPLY ON</div>
              </div>
              <div style="background:#f1f5f9;border-radius:28px 28px 28px 6px;padding:26px 32px;font-size:32px;font-weight:700;max-width:82%;margin-bottom:22px;opacity:${m1};transform:translateY(${(1-m1)*24}px);">
                "Hi! Details, pricing aur booking link bhejenge?"
              </div>
              <div style="background:#2563eb;color:#fff;border-radius:28px 28px 6px 28px;padding:26px 32px;font-size:32px;font-weight:800;max-width:85%;margin-left:auto;margin-bottom:24px;opacity:${m2};transform:translateY(${(1-m2)*24}px);">
                ⚡ 2-Sec Auto Reply: ${items[0] || "Ye rahi pricing PDF + instant booking link!"}
              </div>
              <div style="background:#ecfdf5;border:3px solid #10b981;border-radius:24px;padding:24px 30px;display:flex;justify-content:space-between;align-items:center;opacity:${m3};transform:translateY(${(1-m3)*24}px);">
                <span style="font-size:30px;font-weight:900;color:#065f46;">✓ ${items[1] || "Lead Captured & Team Notified"}</span>
                <span style="background:#10b981;color:#fff;padding:8px 18px;border-radius:999px;font-size:22px;font-weight:900;">DONE</span>
              </div>
            </div>
          </div>`;
      }
      // Scene 3: 5-Step Workflow Builder (TESTING -> PASSED)
      const steps = ["Understand Business Needs", "Build Custom AI Workflow", "Connect WhatsApp & IG", "Test Every Step Automatically", "24/7 Live Sales Engine"];
      const rows = steps.map((st, k) => {
        const sp = easeOut((p - k*0.14)*3.2);
        return `<div style="display:flex;align-items:center;gap:20px;background:#f8fafc;border:3px solid ${sp>0.5?'#2563eb':'#e2e8f0'};border-radius:24px;padding:22px 28px;margin-bottom:16px;opacity:${sp};transform:translateX(${(1-sp)*-40}px);">
          <div style="width:52px;height:52px;border-radius:50%;background:#2563eb;color:#fff;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:900;">${k+1}</div>
          <div style="flex:1;font-size:30px;font-weight:900;">${st}</div>
          <div style="background:#16a34a;color:#fff;padding:8px 18px;border-radius:999px;font-size:20px;font-weight:900;">✓ PASSED</div>
        </div>`;
      }).join("");
      return `
        <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:24px;">
          <div style="font-size:64px;font-weight:900;text-align:center;">${sc.headline}</div>
          <div style="width:960px;background:#ffffff;border:4px solid #2563eb;border-radius:40px;padding:38px;box-shadow:0 30px 80px rgba(37,99,235,0.2);transform:${tilt};">${rows}</div>
        </div>`;
    }
    """
    return _shared_shell(css, body, js, _make_payload(plan, timing, brand_name, brand_phone, brand_handle), brand_name, brand_phone, brand_handle, avatar_uri, "#2563eb", "#16a34a", dark_hud=False)


def build_pastel_viral_mesh_html(plan, timing, brand_name, brand_phone, brand_handle, avatar_uri=""):
    """Engine 5: Vibrant Pastel Gradient Mesh + Red Stamp Slam + Invoice BAND + Weekly Calendar."""
    css = """
    body { background: radial-gradient(at 15% 15%, #fbcfe8 0px, transparent 50%), radial-gradient(at 85% 20%, #bfdbfe 0px, transparent 50%), radial-gradient(at 75% 80%, #a7f3d0 0px, transparent 55%), radial-gradient(at 20% 85%, #ddd6fe 0px, transparent 55%), #f8fafc; color: #0f172a; }
    """
    body = ""
    js = """
    function renderEngineScene(sc, p, idx, total, t) {
      const items = sc.ui_items && sc.ui_items.length ? sc.ui_items : ["Zero Missed Leads", "Auto Follow-Ups", "3x Conversion"];
      const tilt = `perspective(1200px) rotateY(${Math.sin(t*1.8)*3.5}deg) translateY(${Math.sin(t*2.4)*9}px)`;
      if (idx === total - 1) return renderBrandOutro(p, false, "#7c3aed", "#10b981");
      if (idx === total - 2) return renderCommentEngage(sc, p, false, "#7c3aed", "#10b981");

      if (idx === 0) {
        const slam = easeOutBack(clamp((p - 0.36) * 3.5, 0, 1));
        return `
          <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:28px;">
            <div style="font-size:68px;font-weight:900;text-align:center;line-height:1.12;">${sc.headline}</div>
            <div style="position:relative;width:960px;background:#ffffff;border-radius:44px;padding:48px;box-shadow:0 34px 90px rgba(15,23,42,0.16);transform:${tilt};">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:24px;">
                <div style="font-size:32px;font-weight:900;">Your Business Growth</div>
                <div style="background:#fee2e2;color:#dc2626;padding:10px 22px;border-radius:999px;font-size:24px;font-weight:900;">0% Auto Growth</div>
              </div>
              <div style="font-size:132px;font-weight:900;line-height:1;margin-bottom:24px;">0 <span style="font-size:38px;color:#64748b;">Auto Leads</span></div>
              <svg width="860" height="120" viewBox="0 0 860 120"><path d="M 10 60 Q 150 54, 300 62 T 600 58 T 850 64" stroke="#ef4444" stroke-width="10" fill="none" stroke-linecap="round"/></svg>
              <div style="display:flex;gap:18px;margin-top:20px;">
                <div style="flex:1;background:#f8fafc;border-radius:20px;padding:22px;font-size:26px;font-weight:900;text-align:center;">Missed Calls: 42</div>
                <div style="flex:1;background:#f8fafc;border-radius:20px;padding:22px;font-size:26px;font-weight:900;text-align:center;">Slow Replies: 85%</div>
              </div>
              <div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(-11deg) scale(${0.4+0.6*slam});opacity:${clamp((p-0.34)*6,0,1)};background:#fff;border:12px solid #dc2626;color:#dc2626;padding:24px 64px;border-radius:28px;font-size:88px;font-weight:900;box-shadow:0 28px 70px rgba(220,38,38,0.4);">
                STOP LOSS!
              </div>
            </div>
          </div>`;
      }
      if (idx === 1) {
        const band = easeOutBack(clamp((p - 0.35)*3.5, 0, 1));
        return `
          <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:28px;">
            <div style="font-size:66px;font-weight:900;text-align:center;">${sc.headline}</div>
            <div style="position:relative;width:940px;background:#ffffff;border:4px solid #ef4444;border-radius:42px;padding:46px;box-shadow:0 36px 90px rgba(239,68,68,0.22);transform:${tilt};">
              <div style="background:#ef4444;color:#fff;border-radius:24px;padding:22px 30px;display:flex;justify-content:space-between;font-size:32px;font-weight:900;margin-bottom:28px;">
                <span>MONTHLY MANUAL COST</span><span>#INVOICE</span>
              </div>
              <div style="display:flex;justify-content:space-between;font-size:32px;font-weight:800;padding:18px 0;border-bottom:2px solid #e2e8f0;"><span>Manual Staff Salary</span><span>₹25,000/mo</span></div>
              <div style="display:flex;justify-content:space-between;font-size:32px;font-weight:800;padding:18px 0;border-bottom:2px solid #e2e8f0;"><span>Lost Ad Leads</span><span>₹40,000/mo</span></div>
              <div style="display:flex;justify-content:space-between;font-size:48px;font-weight:900;color:#dc2626;padding-top:24px;"><span>TOTAL LOSS</span><span>₹65,000+</span></div>
              <div style="position:absolute;left:50%;top:54%;transform:translate(-50%,-50%) rotate(-12deg) scale(${0.4+0.6*band});opacity:${clamp((p-0.32)*6,0,1)};background:#dc2626;color:#fff;border:8px solid #fff;padding:22px 72px;border-radius:26px;font-size:94px;font-weight:900;box-shadow:0 26px 65px rgba(0,0,0,0.4);">
                BAND!
              </div>
            </div>
          </div>`;
      }
      if (idx === 2) {
        const days = ["MON","TUE","WED","THU","FRI","SAT","SUN"];
        const cols = ["#7c3aed","#2563eb","#10b981","#f97316","#ec4899","#0ea5e9","#16a34a"];
        const cells = days.map((d, k) => {
          const cp = easeOutBack((p - k*0.09)*3.0);
          return `<div style="background:${cols[k]};color:#fff;border-radius:20px;padding:22px 10px;text-align:center;transform:scale(${cp});opacity:${clamp(cp,0,1)};">
            <div style="font-size:20px;font-weight:900;opacity:0.9;">${d}</div>
            <div style="font-size:26px;font-weight:900;margin-top:10px;">AUTO ✓</div>
            <div style="font-size:18px;margin-top:6px;">24x7</div>
          </div>`;
        }).join("");
        return `
          <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:28px;">
            <div style="font-size:66px;font-weight:900;text-align:center;">${sc.headline}</div>
            <div style="width:960px;background:#ffffff;border-radius:42px;padding:44px;box-shadow:0 34px 90px rgba(15,23,42,0.16);transform:${tilt};">
              <div style="font-size:32px;font-weight:900;color:#7c3aed;margin-bottom:26px;">📅 ${DATA.brand_name.toUpperCase()} 7-DAY AUTOPILOT ENGINE</div>
              <div style="display:grid;grid-template-columns:repeat(7,1fr);gap:12px;margin-bottom:30px;">${cells}</div>
              ${items.slice(0,3).map(it => `<div style="background:#f5f3ff;border:3px solid #7c3aed;border-radius:22px;padding:22px 28px;font-size:30px;font-weight:900;margin-bottom:14px;display:flex;justify-content:space-between;"><span>⚡ ${it}</span><span style="color:#10b981;">✓ ON</span></div>`).join("")}
            </div>
          </div>`;
      }
      // Scene 3: Upward Viral Growth Graph + KPI Badges
      const dashOff = 820 * (1 - clamp(p * 1.5, 0, 1));
      return `
        <div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:center;gap:28px;">
          <div style="font-size:66px;font-weight:900;text-align:center;">${sc.headline}</div>
          <div style="width:960px;background:#ffffff;border-radius:44px;padding:46px;box-shadow:0 34px 90px rgba(15,23,42,0.16);transform:${tilt};">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;">
              <span style="font-size:32px;font-weight:900;">Live Sales &amp; Leads Velocity</span>
              <span style="background:#10b981;color:#fff;padding:10px 24px;border-radius:999px;font-size:26px;font-weight:900;">+${Math.round(300*clamp(p*1.4,0,1))}% 🚀</span>
            </div>
            <svg width="860" height="320" viewBox="0 0 860 320">
              <path d="M 30 280 Q 220 265, 430 165 T 830 35" stroke="#e2e8f0" stroke-width="12" fill="none"/>
              <path d="M 30 280 Q 220 265, 430 165 T 830 35" stroke="#7c3aed" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="820" stroke-dashoffset="${dashOff}"/>
            </svg>
            <div style="display:flex;gap:18px;margin-top:20px;">
              ${items.slice(0,3).map(it => `<div style="flex:1;background:#ecfdf5;border:3px solid #10b981;border-radius:24px;padding:24px 14px;text-align:center;font-size:26px;font-weight:900;color:#065f46;">✓ ${it}</div>`).join("")}
            </div>
          </div>
        </div>`;
    }
    """
    return _shared_shell(css, body, js, _make_payload(plan, timing, brand_name, brand_phone, brand_handle), brand_name, brand_phone, brand_handle, avatar_uri, "#7c3aed", "#10b981", dark_hud=False)
