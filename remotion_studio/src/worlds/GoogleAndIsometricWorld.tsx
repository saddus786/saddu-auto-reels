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
