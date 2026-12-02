import React from 'react';
import { spring } from 'remotion';
import { ReelProps, SceneSpec } from '../SadduMasterReel';
import { SharedBrandOutro, SharedCommentCard } from './SharedBlocks';

/** World 4 (Viral Reference #4 — Royal Blue Google Search + Red NOT FOUND + iPhone Maps + AI Chat)
 *  AND World 5 (Viral Reference #5 — Deep Navy 3D Isometric Layers + Stacked Red Invoice BAND!) */
export const GoogleAndIsometricWorld: React.FC<{
  props: ReelProps;
  sc: SceneSpec;
  idx: number;
  p: number;
  t: number;
  sceneFrame: number;
  fps: number;
  mode: 'google' | 'isometric';
}> = ({ props, sc, idx, p, t, sceneFrame, fps, mode }) => {
  const spr = spring({ frame: sceneFrame, fps, config: { damping: 13, stiffness: 180 } });
  const slam = spring({ frame: Math.max(0, sceneFrame - 22), fps, config: { damping: 10, stiffness: 250 } });
  const items = sc.ui_items?.length ? sc.ui_items : ['Top Google Rank', 'Fast Mobile UI', '24x7 Auto Leads'];
  const tilt = `perspective(1200px) rotateY(${Math.sin(t * 1.8) * 3.5}deg) translateY(${Math.sin(t * 2.4) * 8}px)`;

  if (idx === props.scenes.length - 1) return <SharedBrandOutro props={props} t={t} sceneFrame={sceneFrame} fps={fps} acc1="#3b82f6" acc2="#10b981" isDark={false} />;
  if (idx === props.scenes.length - 2) return <SharedCommentCard props={props} sc={sc} p={p} sceneFrame={sceneFrame} fps={fps} acc1="#3b82f6" acc2="#10b981" isDark={false} />;

  if (mode === 'isometric' && idx === 0) {
    // Blizmatt Signature Scene 1: 5-Phone Fan + Save Bookmark Action
    const cards = [
      { title: 'Factory CRM', col: '#1e3a8a', rot: -14, x: -240, y: 36 },
      { title: 'WhatsApp AI', col: '#ea580c', rot: -7, x: -120, y: 16 },
      { title: props.service, col: '#0f172a', rot: 0, x: 0, y: 0 },
      { title: 'Export SEO', col: '#16a34a', rot: 7, x: 120, y: 16 },
      { title: '3X Sales', col: '#7c3aed', rot: 14, x: 240, y: 36 },
    ];
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})`, textAlign: 'center' }}>
        <div style={{ fontSize: 64, fontWeight: 900, marginBottom: 24, lineHeight: 1.12 }}>{sc.headline}</div>
        <div style={{ position: 'relative', height: 420, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
          {cards.map((c, k) => {
            const cs = spring({ frame: Math.max(0, sceneFrame - k * 4), fps, config: { damping: 12, stiffness: 200 } });
            return (
              <div key={k} style={{ position: 'absolute', width: 220, height: 340, borderRadius: 32, background: c.col, border: '6px solid #ffffff', color: '#fff', padding: 20, display: 'flex', flexDirection: 'column', justifyContent: 'space-between', transform: `translateX(${c.x * cs}px) translateY(${c.y}px) rotate(${c.rot}deg) scale(${cs})`, boxShadow: '0 26px 55px rgba(0,0,0,0.42)', zIndex: k === 2 ? 5 : 4 - Math.abs(2 - k) }}>
                <div style={{ fontSize: 16, fontWeight: 800, opacity: 0.85 }}>{props.brandName}</div>
                <div style={{ fontSize: 28, fontWeight: 900, lineHeight: 1.15 }}>{c.title}</div>
                <div style={{ background: 'rgba(255,255,255,0.2)', borderRadius: 12, padding: '8px 10px', fontSize: 16, fontWeight: 900 }}>LIVE AI ✓</div>
              </div>
            );
          })}
        </div>
        <div style={{ display: 'inline-flex', alignItems: 'center', gap: 16, background: '#ffffff', color: '#0f172a', padding: '14px 32px', borderRadius: 999, fontSize: 26, fontWeight: 900, boxShadow: '0 18px 40px rgba(0,0,0,0.35)', transform: `scale(${slam})` }}>
          <span>🔖 Saved to Growth Blueprint</span>
          <span style={{ color: '#2563eb' }}>✓</span>
        </div>
      </div>
    );
  }

  if (mode === 'isometric' && idx === 2) {
    // Blizmatt Signature Scene 3: Exploded 3D Isometric Stack
    const layers = [
      { label: items[0] || 'WhatsApp AI Reply', badge: '2 SEC', col: '#2563eb' },
      { label: items[1] || 'Smart CRM Sync', badge: 'AUTO', col: '#7c3aed' },
      { label: items[2] || '3X Deal Closing', badge: 'LIVE ✓', col: '#10b981' },
    ];
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ fontSize: 62, fontWeight: 900, textAlign: 'center', marginBottom: 24 }}>{sc.headline}</div>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18, alignItems: 'center' }}>
          {layers.map((ly, k) => {
            const ls = spring({ frame: Math.max(0, sceneFrame - k * 8), fps, config: { damping: 12, stiffness: 200 } });
            return (
              <div key={k} style={{ width: 780, background: '#ffffff', color: '#0f172a', border: `4px solid ${ly.col}`, borderRadius: 28, padding: '26px 34px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', transform: `perspective(900px) rotateX(10deg) translateY(${(1 - ls) * 45}px) scale(${ls})`, boxShadow: '0 24px 55px rgba(0,0,0,0.38)' }}>
                <span style={{ fontSize: 32, fontWeight: 900 }}>⚡ {ly.label}</span>
                <span style={{ background: ly.col, color: '#fff', padding: '10px 22px', borderRadius: 999, fontSize: 22, fontWeight: 900 }}>{ly.badge}</span>
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  if (mode === 'isometric' && idx === 1) {
    // Stacked Red Monthly Invoices slammed with BAND! (Exact Reference #5)
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ fontSize: 64, fontWeight: 900, textAlign: 'center', marginBottom: 24 }}>{sc.headline}</div>
        <div style={{ position: 'relative', background: '#ffffff', color: '#0f172a', border: '4px solid #ef4444', borderRadius: 42, padding: 46, boxShadow: '0 36px 90px rgba(239,68,68,0.28)' }}>
          <div style={{ background: '#ef4444', color: '#fff', borderRadius: 22, padding: '22px 30px', display: 'flex', justifyContent: 'space-between', fontSize: 32, fontWeight: 900, marginBottom: 26 }}>
            <span>MONTHLY MANUAL LOSS</span><span>#INVOICE</span>
          </div>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 32, fontWeight: 800, padding: '18px 0', borderBottom: '2px solid #e2e8f0' }}><span>Manual Staff / Agency</span><span>₹25,000/mo</span></div>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 32, fontWeight: 800, padding: '18px 0', borderBottom: '2px solid #e2e8f0' }}><span>Lost Inquiries &amp; Ads</span><span>₹40,000/mo</span></div>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 48, fontWeight: 900, color: '#dc2626', paddingTop: 22 }}><span>TOTAL LOSS</span><span>₹65,000+</span></div>
          <div style={{ position: 'absolute', left: '50%', top: '54%', transform: `translate(-50%,-50%) rotate(-12deg) scale(${slam})`, opacity: slam, background: '#dc2626', color: '#fff', border: '8px solid #fff', padding: '20px 70px', borderRadius: 26, fontSize: 92, fontWeight: 900, boxShadow: '0 26px 65px rgba(0,0,0,0.45)' }}>
            BAND!
          </div>
        </div>
      </div>
    );
  }

  if (idx === 0) {
    const q = (props.topic + ' near me').slice(0, Math.ceil((props.topic.length + 8) * Math.min(1, p * 2.2)));
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ fontSize: 66, fontWeight: 900, textAlign: 'center', marginBottom: 24, lineHeight: 1.12 }}>{sc.headline}</div>
        <div style={{ background: '#ffffff', color: '#0f172a', borderRadius: 42, padding: 44, boxShadow: '0 34px 90px rgba(0,0,0,0.45)' }}>
          <div style={{ fontSize: 64, fontWeight: 900, textAlign: 'center', marginBottom: 22, letterSpacing: -2 }}>
            <span style={{ color: '#4285F4' }}>G</span><span style={{ color: '#EA4335' }}>o</span><span style={{ color: '#FBBC05' }}>o</span><span style={{ color: '#4285F4' }}>g</span><span style={{ color: '#34A853' }}>l</span><span style={{ color: '#EA4335' }}>e</span>
          </div>
          <div style={{ border: '3px solid #2563eb', borderRadius: 999, padding: '22px 34px', fontSize: 32, fontWeight: 800, background: '#f8fafc', marginBottom: 24 }}>🔍 {q}|</div>
          <div style={{ background: '#f1f5f9', borderRadius: 20, padding: '20px 26px', marginBottom: 18 }}>
            <div style={{ fontSize: 26, fontWeight: 900, color: '#1d4ed8' }}>Competitor #1 — Top Ranked ★ 4.9</div>
            <div style={{ fontSize: 20, color: '#475569' }}>Getting all Google Search &amp; Maps calls daily</div>
          </div>
          <div style={{ background: '#ef4444', color: '#fff', borderRadius: 26, padding: 32, display: 'flex', alignItems: 'center', gap: 22, transform: `scale(${slam}) rotate(-2deg)`, opacity: slam, boxShadow: '0 22px 50px rgba(239,68,68,0.45)' }}>
            <div style={{ width: 72, height: 72, borderRadius: '50%', background: 'rgba(255,255,255,0.22)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 44, fontWeight: 900 }}>✕</div>
            <div>
              <div style={{ fontSize: 46, fontWeight: 900 }}>NOT FOUND!</div>
              <div style={{ fontSize: 22 }}>Customers competitor ko call kar rahe hain</div>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (idx === 1) {
    // iPhone 16 Pro Mockup with Maps Calling Competitor
    return (
      <div style={{ width: 960, display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ fontSize: 62, fontWeight: 900, textAlign: 'center', marginBottom: 22 }}>{sc.headline}</div>
        <div style={{ width: 690, background: '#0f172a', border: '10px solid #334155', borderRadius: 62, padding: '32px 26px', boxShadow: '0 40px 100px rgba(0,0,0,0.55)' }}>
          <div style={{ width: 150, height: 26, background: '#1e293b', borderRadius: 999, margin: '0 auto 24px' }} />
          <div style={{ background: '#ffffff', color: '#0f172a', borderRadius: 36, padding: 28 }}>
            <div style={{ background: '#fef2f2', border: '3px dashed #ef4444', borderRadius: 22, padding: 22, display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 22 }}>
              <div><div style={{ fontSize: 28, fontWeight: 900, color: '#991b1b' }}>Your Business</div><div style={{ fontSize: 20, color: '#ef4444' }}>Missing on Mobile Maps</div></div>
              <div style={{ width: 52, height: 52, borderRadius: '50%', background: '#ef4444', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 30, fontWeight: 900 }}>✕</div>
            </div>
            <div style={{ background: '#f8fafc', border: '3px solid #2563eb', borderRadius: 24, padding: 24 }}>
              <div style={{ fontSize: 30, fontWeight: 900 }}>Competitor Store</div>
              <div style={{ fontSize: 22, color: '#f59e0b', fontWeight: 800, margin: '6px 0 18px' }}>★★★★★ 4.9 • Open Now</div>
              <div style={{ background: '#16a34a', color: '#fff', padding: 18, borderRadius: 16, textAlign: 'center', fontSize: 28, fontWeight: 900, transform: `scale(${1 + 0.05 * Math.sin(t * 14)})` }}>📞 Calling Competitor...</div>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (mode === 'google' && idx === 2) {
    // Exact Reference #4 Scene 3: Dark Blue 4-Step Visibility Checklist
    const steps = [
      { title: 'Clear Title & Offer', pill: items[0] || 'B2B Manufacturer #1' },
      { title: 'Buyer Search Words', pill: items[1] || 'Near Me • Export India' },
      { title: 'Fast 1-Sec Loading', pill: 'Speed 99/100 ⚡' },
      { title: 'Mobile-First Layout', pill: items[2] || 'Direct Call & WhatsApp' },
    ];
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ fontSize: 62, fontWeight: 900, textAlign: 'center', marginBottom: 22 }}>{sc.headline}</div>
        <div style={{ background: '#0b1c47', color: '#fff', border: '3px solid #2563eb', borderRadius: 42, padding: 38, boxShadow: '0 36px 90px rgba(0,0,0,0.48)' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 14, marginBottom: 22 }}>
            <span style={{ background: '#2563eb', padding: '8px 18px', borderRadius: 14, fontSize: 26, fontWeight: 900 }}>4</span>
            <span style={{ fontSize: 34, fontWeight: 900 }}>Google Visibility Checklist</span>
          </div>
          {steps.map((st, k) => {
            const done = p > k * 0.22;
            const rs = spring({ frame: Math.max(0, sceneFrame - k * 7), fps, config: { damping: 12, stiffness: 200 } });
            return (
              <div key={k} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: '#11265c', border: `2.5px solid ${done ? '#3b82f6' : '#1e3a8a'}`, borderRadius: 22, padding: '20px 26px', marginBottom: 14, transform: `translateX(${(1 - rs) * -40}px)`, opacity: rs }}>
                <div>
                  <div style={{ fontSize: 27, fontWeight: 900 }}>{st.title}</div>
                  <div style={{ fontSize: 19, color: '#93c5fd', fontWeight: 700, marginTop: 4 }}>{st.pill}</div>
                </div>
                <div style={{ width: 46, height: 46, borderRadius: '50%', background: done ? '#2563eb' : '#1e293b', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 26, fontWeight: 900 }}>
                  {done ? '✓' : '…'}
                </div>
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  // Scene 2 & 3: ChatGPT / Gemini AI Recommendation + 4-Step Visibility Checklist
  return (
    <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
      <div style={{ fontSize: 62, fontWeight: 900, textAlign: 'center', marginBottom: 24 }}>{sc.headline}</div>
      <div style={{ background: '#ffffff', color: '#0f172a', borderRadius: 42, padding: 44, boxShadow: '0 36px 90px rgba(0,0,0,0.45)' }}>
        <div style={{ fontSize: 26, fontWeight: 900, color: '#2563eb', marginBottom: 22 }}>✦ AI Search (ChatGPT &amp; Gemini) + Google #1</div>
        <div style={{ background: '#2563eb', color: '#fff', borderRadius: '26px 26px 6px 26px', padding: '24px 30px', fontSize: 30, fontWeight: 800, marginLeft: 'auto', maxWidth: '86%', marginBottom: 26 }}>
          "Best {props.service} near me?"
        </div>
        <div style={{ background: '#eff6ff', border: '4px solid #2563eb', borderRadius: 26, padding: '26px 30px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 22, transform: `scale(${slam})`, opacity: slam }}>
          <div>
            <div style={{ fontSize: 34, fontWeight: 900, color: '#1d4ed8' }}>Your Business ({props.brandName})</div>
            <div style={{ fontSize: 22, color: '#059669', fontWeight: 800, marginTop: 4 }}>✓ #1 Ranked • Instant WhatsApp • 3x Calls</div>
          </div>
          <div style={{ width: 60, height: 60, borderRadius: '50%', background: '#16a34a', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 34, fontWeight: 900 }}>✓</div>
        </div>
        <div style={{ display: 'flex', gap: 14 }}>
          {items.slice(0, 3).map((it, k) => (
            <div key={k} style={{ flex: 1, background: '#f8fafc', border: '2px solid #cbd5e1', borderRadius: 18, padding: 18, textAlign: 'center', fontSize: 23, fontWeight: 900 }}>✓ {it}</div>
          ))}
        </div>
      </div>
    </div>
  );
};
