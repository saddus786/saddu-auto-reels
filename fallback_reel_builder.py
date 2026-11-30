"""Bulletproof Dynamic Multi-Theme HTML/CSS/SVG Reel Engine.
Used automatically if AI-coded HTML ever fails verification, while STILL using
the AI Creative Director's chosen palette, theme, UI widgets, and Devanagari+English subtitles."""
import json


def build_fallback_html(plan: dict, timing: dict, brand_name: str, brand_phone: str, brand_handle: str, avatar_uri: str = "") -> str:
    vd = plan.get("visual_direction", {})
    is_dark = bool(vd.get("is_dark", False))
    bg1 = vd.get("bg_primary", "#0b1222" if is_dark else "#f4f7ff")
    bg2 = vd.get("bg_secondary", "#162544" if is_dark else "#e6efff")
    card_bg = vd.get("card_bg", "#131d33" if is_dark else "#ffffff")
    txt1 = vd.get("text_primary", "#f8fafc" if is_dark else "#0f172a")
    txt2 = vd.get("text_muted", "#94a3b8" if is_dark else "#475569")
    acc1 = vd.get("accent_primary", "#2563eb")
    acc2 = vd.get("accent_secondary", "#10b981")
    danger = vd.get("danger_color", "#ef4444")
    border_col = "rgba(255,255,255,0.12)" if is_dark else "rgba(15,23,42,0.10)"

    scenes_data = []
    for idx, sc in enumerate(plan["scenes"]):
        st = timing["scenes"][idx]
        scenes_data.append({
            "index": idx,
            "tag": sc.get("tag", f"0{idx+1} // SCENE"),
            "archetype": sc.get("ui_archetype", "checklist"),
            "headline": sc.get("headline", plan["topic"]),
            "subline": sc.get("subline", ""),
            "ui_items": sc.get("ui_items", []),
            "start_s": round(st["start_s"], 3),
            "end_s": round(st["end_s"], 3),
            "chunks": st["chunks"],
        })

    payload_json = json.dumps({
        "brand_name": brand_name,
        "brand_phone": brand_phone,
        "brand_handle": brand_handle,
        "topic": plan.get("topic", "Business Automation"),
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
    font-family: 'Noto Sans Devanagari', 'DejaVu Sans', system-ui, sans-serif;
    background: linear-gradient(155deg, {bg1} 0%, {bg2} 100%);
    color: {txt1};
    position: relative;
  }}
  .bg-grid {{
    position: absolute; inset: 0;
    background-image: radial-gradient({border_col} 1.5px, transparent 1.5px);
    background-size: 36px 36px;
    opacity: 0.7;
  }}
  .orb {{
    position: absolute; border-radius: 50%; filter: blur(95px); opacity: 0.35;
  }}
  .orb1 {{ width: 520px; height: 520px; background: {acc1}; top: -100px; left: -100px; }}
  .orb2 {{ width: 480px; height: 480px; background: {acc2}; bottom: 180px; right: -120px; }}
  .hud {{
    position: absolute; top: 115px; left: 56px; right: 56px;
    display: flex; justify-content: space-between; align-items: center; z-index: 20;
  }}
  .pill {{
    background: {card_bg}; border: 2px solid {border_col};
    padding: 14px 26px; border-radius: 999px; font-size: 24px; font-weight: 800;
    box-shadow: 0 12px 30px rgba(0,0,0,0.12); display: flex; align-items: center; gap: 12px;
  }}
  .dot {{ width: 14px; height: 14px; border-radius: 50%; background: {acc1}; display: inline-block; }}
  #stage {{
    position: absolute; top: 250px; left: 56px; right: 56px; height: 1180px;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    z-index: 10;
  }}
  .headline {{
    font-size: 62px; font-weight: 900; text-align: center; line-height: 1.18;
    margin-bottom: 36px; letter-spacing: -0.02em; max-width: 920px;
  }}
  .accent {{ color: {acc1}; }}
  .card {{
    width: 920px; background: {card_bg}; border: 2px solid {border_col};
    border-radius: 36px; padding: 44px; box-shadow: 0 28px 70px rgba(0,0,0,0.18);
  }}
  .search-bar {{
    background: {"#1e293b" if is_dark else "#f1f5f9"}; border-radius: 999px;
    padding: 24px 34px; font-size: 32px; font-weight: 700; display: flex;
    align-items: center; gap: 18px; margin-bottom: 28px; border: 2px solid {acc1};
  }}
  .danger-box {{
    background: {danger}; color: #fff; border-radius: 26px; padding: 34px;
    display: flex; align-items: center; gap: 24px; margin-top: 18px;
    box-shadow: 0 18px 40px rgba(239,68,68,0.35);
  }}
  .row-item {{
    display: flex; align-items: center; justify-content: space-between;
    background: {"rgba(255,255,255,0.05)" if is_dark else "#f8fafc"};
    border: 2px solid {border_col}; border-radius: 24px; padding: 26px 32px;
    margin-bottom: 20px;
  }}
  .check {{
    width: 48px; height: 48px; border-radius: 50%; background: {acc2}; color: #fff;
    display: flex; align-items: center; justify-content: center; font-size: 28px; font-weight: 900;
  }}
  .chat-in {{
    background: {"#1e293b" if is_dark else "#f1f5f9"}; padding: 24px 30px; border-radius: 26px 26px 26px 6px;
    font-size: 30px; font-weight: 600; max-width: 78%; margin-bottom: 22px;
  }}
  .chat-out {{
    background: {acc1}; color: #fff; padding: 24px 30px; border-radius: 26px 26px 6px 26px;
    font-size: 30px; font-weight: 700; max-width: 82%; margin-left: auto; margin-bottom: 18px;
  }}
  .bar-bg {{ width: 100%; height: 24px; background: {"rgba(255,255,255,0.1)" if is_dark else "#e2e8f0"}; border-radius: 12px; overflow: hidden; margin-top: 14px; }}
  .bar-fill {{ height: 100%; border-radius: 12px; background: linear-gradient(90deg, {acc1}, {acc2}); }}
  .comment-box {{
    background: {"#1e293b" if is_dark else "#f1f5f9"}; border: 3px solid {acc1};
    border-radius: 999px; padding: 24px 36px; font-size: 38px; font-weight: 800;
    display: flex; justify-content: space-between; align-items: center; margin: 26px 0;
  }}
  .send-btn {{
    background: {acc1}; color: #fff; padding: 14px 34px; border-radius: 999px; font-size: 28px; font-weight: 800;
  }}
  .cta-btns {{ display: flex; gap: 24px; justify-content: center; margin-top: 38px; }}
  .btn-wa {{ background: #16a34a; color: #fff; padding: 24px 44px; border-radius: 999px; font-size: 34px; font-weight: 900; }}
  .btn-call {{ background: {acc1}; color: #fff; padding: 24px 44px; border-radius: 999px; font-size: 34px; font-weight: 900; }}
  #subtitle-wrap {{
    position: absolute; bottom: 165px; left: 56px; right: 56px; text-align: center; z-index: 30;
  }}
  #subtitle {{
    display: inline-block; max-width: 940px; font-size: 50px; font-weight: 900; line-height: 1.38;
    background: {"rgba(10,15,28,0.82)" if is_dark else "rgba(255,255,255,0.92)"};
    padding: 18px 34px; border-radius: 28px; border: 2px solid {border_col};
    box-shadow: 0 18px 45px rgba(0,0,0,0.18);
  }}
  .hl {{
    background: {acc1}; color: #fff; padding: 2px 16px; border-radius: 14px; display: inline-block;
  }}
</style>
</head>
<body>
  <div class="bg-grid"></div>
  <div class="orb orb1" id="orb1"></div>
  <div class="orb orb2" id="orb2"></div>
  <div class="hud">
    <div class="pill" style="padding:10px 24px 10px 10px;">
      <img src="{avatar_uri}" style="width:50px;height:50px;border-radius:50%;object-fit:cover;border:3px solid {acc2};" alt="Founder">
      <span>{brand_name}</span>
    </div>
    <div class="pill" style="background:#16a34a;color:#fff;border-color:#4ade80;">
      <svg id="fb-call-icon" width="26" height="26" viewBox="0 0 24 24" fill="#ffffff"><path d="M6.62 10.79a15.05 15.05 0 006.59 6.59l2.2-2.2a1 1 0 011.01-.24 11.36 11.36 0 003.58.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.58a1 1 0 01-.25 1.01l-2.2 2.2z"/></svg>
      <span>{brand_phone}</span>
    </div>
  </div>
  <div id="stage"></div>
  <div id="subtitle-wrap"><div id="subtitle"></div></div>

<script>
const DATA = {payload_json};
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const easeOut = p => 1 - Math.pow(1 - clamp(p, 0, 1), 3);

function formatSub(txt) {{
  return txt.replace(/\\*([^*]+)\\*/g, '<span class="hl">$1</span>');
}}

function renderSceneHTML(sc, p, idx, total) {{
  const items = sc.ui_items && sc.ui_items.length ? sc.ui_items : ["Instant Setup", "24x7 Automation", "3x Business Growth"];
  const arch = sc.archetype || "checklist";
  const enter = easeOut(p * 3.2);

  // Final Brand Outro
  if (idx === total - 1) {{
    return `
      <div class="card" style="text-align:center; transform:scale(${{0.9 + 0.1*enter}}); opacity:${{enter}};">
        <img src="{avatar_uri}" style="width:148px;height:148px;border-radius:50%;object-fit:cover;border:5px solid {acc2};margin:0 auto 24px;display:block;" alt="Founder">
        <div style="font-size:76px;font-weight:900;margin-bottom:10px;">${{DATA.brand_name}}</div>
        <div style="font-size:28px;color:{txt2};font-weight:700;margin-bottom:28px;">Websites • WhatsApp Auto • CRM • SEO</div>
        <div style="font-size:84px;font-weight:900;color:{acc1};letter-spacing:2px;">${{DATA.brand_phone}}</div>
        <div class="cta-btns">
          <div class="btn-wa">WhatsApp</div>
          <div class="btn-call">Call Now</div>
        </div>
      </div>`;
  }}

  // Second-to-last: Comment CTA
  if (idx === total - 2) {{
    const kw = DATA.cta_keyword || "AUTO";
    const typed = kw.slice(0, Math.ceil(kw.length * clamp(p * 2.2, 0, 1)));
    const sentOp = easeOut((p - 0.55) * 3.5);
    return `
      <div class="headline" style="opacity:${{enter}};">${{sc.headline}}</div>
      <div class="card" style="opacity:${{enter}};">
        <div style="font-size:26px;font-weight:800;color:{txt2};">COMMENT BELOW 👇</div>
        <div class="comment-box">
          <span>${{typed}}<span style="opacity:${{Math.floor(p*10)%2}};">|</span></span>
          <span class="send-btn">Post</span>
        </div>
        <div style="opacity:${{sentOp}};transform:translateY(${{(1-sentOp)*24}}px);background:{acc2};color:#fff;padding:24px 30px;border-radius:22px;font-size:30px;font-weight:800;">
          ✓ Instant DM Sent: Free ${{DATA.brand_name}} Demo & Audit Link!
        </div>
      </div>`;
  }}

  if (arch === "search_not_found") {{
    const q = (items[0] || DATA.topic);
    const typed = q.slice(0, Math.ceil(q.length * clamp(p * 2.4, 0, 1)));
    const alertOp = easeOut((p - 0.35) * 3.2);
    return `
      <div class="headline" style="opacity:${{enter}};">${{sc.headline}}</div>
      <div class="card" style="opacity:${{enter}};">
        <div class="search-bar"><span>🔍</span><span>${{typed}}</span></div>
        <div class="danger-box" style="opacity:${{alertOp}};transform:scale(${{0.85+0.15*alertOp}});">
          <div style="font-size:56px;font-weight:900;">✕</div>
          <div>
            <div style="font-size:44px;font-weight:900;">NOT FOUND!</div>
            <div style="font-size:26px;opacity:0.92;">${{items[1] || "Customers competitors ke paas ja rahe hain"}}</div>
          </div>
        </div>
      </div>`;
  }}

  if (arch === "whatsapp_chat") {{
    const op1 = easeOut(p * 3.5);
    const op2 = easeOut((p - 0.35) * 3.5);
    const op3 = easeOut((p - 0.65) * 3.5);
    return `
      <div class="headline" style="opacity:${{enter}};">${{sc.headline}}</div>
      <div class="card" style="opacity:${{enter}};">
        <div style="font-size:26px;font-weight:800;color:{acc2};margin-bottom:24px;">● ${{DATA.brand_name}} Auto Assistant • Online</div>
        <div class="chat-in" style="opacity:${{op1}};transform:translateY(${{(1-op1)*20}}px);">${{items[0] || "Hi! Price aur details bhejenge?"}}</div>
        <div class="chat-out" style="opacity:${{op2}};transform:translateY(${{(1-op2)*20}}px);">⚡ 2-Sec Auto Reply: ${{items[1] || "Ye rahi complete details & booking link!"}}</div>
        <div class="row-item" style="opacity:${{op3}};margin-bottom:0;">
          <span style="font-size:28px;font-weight:800;">${{items[2] || "Lead saved to CRM automatically"}}</span>
          <span class="check">✓</span>
        </div>
      </div>`;
  }}

  if (arch === "metrics_graph") {{
    const rows = items.slice(0, 3).map((lbl, k) => {{
      const bp = easeOut((p - k * 0.16) * 2.0);
      const pct = Math.round((84 + k * 5) * bp);
      return `<div style="margin-bottom:32px;">
        <div style="display:flex;justify-content:space-between;font-size:32px;font-weight:800;">
          <span>${{lbl}}</span><span style="color:{acc2};">+${{pct}}%</span>
        </div>
        <div class="bar-bg"><div class="bar-fill" style="width:${{pct}}%;"></div></div>
      </div>`;
    }}).join("");
    return `
      <div class="headline" style="opacity:${{enter}};">${{sc.headline}}</div>
      <div class="card" style="opacity:${{enter}};">${{rows}}</div>`;
  }}

  // Default: Animated Checklist / Workflow Cards
  const listHtml = items.slice(0, 4).map((it, k) => {{
    const op = easeOut((p - k * 0.16) * 3.2);
    return `<div class="row-item" style="opacity:${{op}};transform:translateX(${{(1-op)*-40}}px);">
      <div style="font-size:34px;font-weight:800;">${{it}}</div>
      <div class="check">✓</div>
    </div>`;
  }}).join("");
  return `
    <div class="headline" style="opacity:${{enter}};">${{sc.headline}}</div>
    <div class="card" style="opacity:${{enter}};">${{listHtml}}</div>`;
}}

window.renderFrame = function(t) {{
  document.getElementById("orb1").style.transform = `translate(${{Math.sin(t*0.8)*30}}px, ${{Math.cos(t*0.6)*25}}px)`;
  document.getElementById("orb2").style.transform = `translate(${{Math.cos(t*0.7)*30}}px, ${{Math.sin(t*0.5)*25}}px)`;

  let idx = DATA.scenes.length - 1;
  for (let i = 0; i < DATA.scenes.length; i++) {{
    if (t >= DATA.scenes[i].start_s && t < DATA.scenes[i].end_s) {{ idx = i; break; }}
  }}
  const sc = DATA.scenes[idx];
  const dur = Math.max(0.1, sc.end_s - sc.start_s);
  const p = clamp((t - sc.start_s) / dur, 0, 1);

  document.getElementById("fb-call-icon").style.transform = `rotate(${{Math.sin(t*24)*15}}deg)`;
  document.getElementById("stage").innerHTML = renderSceneHTML(sc, p, idx, DATA.scenes.length);

  let activeSub = "";
  for (const ch of sc.chunks || []) {{
    if (t >= ch.start_s && t <= ch.end_s + 0.08) {{ activeSub = ch.text; break; }}
  }}
  const subEl = document.getElementById("subtitle");
  if (activeSub) {{
    subEl.style.display = "inline-block";
    subEl.innerHTML = formatSub(activeSub);
  }} else {{
    subEl.style.display = "none";
  }}
}};
window.renderFrame(0);
</script>
</body>
</html>"""
