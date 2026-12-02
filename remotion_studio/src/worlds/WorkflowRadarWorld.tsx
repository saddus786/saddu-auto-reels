import React from 'react';
import { interpolate, spring } from 'remotion';
import { ReelProps, SceneSpec } from '../SadduMasterReel';
import { SharedBrandOutro, SharedCommentCard } from './SharedBlocks';

/**
 * World 7 (New Viral Reference — Architecture Blueprint Map + Tilted Black Stamp +
 * Concentric Buyer Radar + 3-Cylinder Data Funnel + 3D Isometric Conveyor + Multi-Channel Sync)
 */
export const WorkflowRadarWorld: React.FC<{
  props: ReelProps;
  sc: SceneSpec;
  idx: number;
  p: number;
  t: number;
  sceneFrame: number;
  fps: number;
}> = ({ props, sc, idx, p, t, sceneFrame, fps }) => {
  const spr = spring({ frame: sceneFrame, fps, config: { damping: 12, stiffness: 190 } });
  const slam = spring({ frame: Math.max(0, sceneFrame - 16), fps, config: { damping: 9, stiffness: 260 } });
  const items = sc.ui_items?.length ? sc.ui_items : ['Auto Capture', '2-Sec AI Reply', '3X Conversions'];
  const camScale = 1 + p * 0.04;
  const floatY = Math.sin(t * 2.5 + idx) * 6;

  if (idx === props.scenes.length - 1) {
    return <SharedBrandOutro props={props} t={t} sceneFrame={sceneFrame} fps={fps} acc1="#2563eb" acc2="#10b981" isDark={false} />;
  }
  if (idx === props.scenes.length - 2) {
    return <SharedCommentCard props={props} sc={sc} p={p} sceneFrame={sceneFrame} fps={fps} acc1="#2563eb" acc2="#10b981" isDark={false} />;
  }

  // Pattern 1: Master Architecture Map + Tilted Black Stamp Slam
  if (idx === 0) {
    const cards = [
      { title: items[0] || 'Lead Capture', badge: 'LIVE', col: '#2563eb' },
      { title: items[1] || 'AI Follow-up', badge: '2 SEC', col: '#7c3aed' },
      { title: items[2] || 'CRM Pipeline', badge: 'AUTO', col: '#10b981' },
      { title: 'WhatsApp + Calls', badge: '24/7', col: '#f97316' },
    ];
    return (
      <div style={{ width: 960, transform: `scale(${(0.86 + 0.14 * spr) * camScale}) translateY(${floatY}px)` }}>
        <div style={{ fontSize: 60, fontWeight: 900, textAlign: 'center', marginBottom: 22, color: '#0f172a', lineHeight: 1.12 }}>{sc.headline}</div>
        <div style={{ position: 'relative', background: '#ffffff', border: '3.5px solid #cbd5e1', borderRadius: 42, padding: 38, boxShadow: '0 30px 80px rgba(15,23,42,0.12)' }}>
          <div style={{ background: '#0f172a', color: '#fff', borderRadius: 24, padding: '18px 28px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
            <span style={{ fontSize: 28, fontWeight: 900 }}>⚡ {props.brandName} AI Engine</span>
            <span style={{ background: '#10b981', padding: '6px 16px', borderRadius: 999, fontSize: 19, fontWeight: 900 }}>● 30 AGENTS ONLINE</span>
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 18 }}>
            {cards.map((c, k) => {
              const cs = spring({ frame: Math.max(0, sceneFrame - k * 5), fps, config: { damping: 12, stiffness: 210 } });
              return (
                <div key={k} style={{ background: '#f8fafc', border: `2.5px solid ${c.col}`, borderRadius: 24, padding: '22px 20px', transform: `scale(${cs})` }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ fontSize: 25, fontWeight: 900, color: '#0f172a' }}>{c.title}</span>
                    <span style={{ background: c.col, color: '#fff', borderRadius: 999, padding: '4px 12px', fontSize: 16, fontWeight: 900 }}>{c.badge}</span>
                  </div>
                  <div style={{ height: 8, background: '#e2e8f0', borderRadius: 999, marginTop: 14, overflow: 'hidden' }}>
                    <div style={{ width: `${Math.min(100, Math.round(p * 130))}%`, height: '100%', background: c.col }} />
                  </div>
                </div>
              );
            })}
          </div>
          {/* Signature Tilted Black Stamp Slam */}
          <div style={{ position: 'absolute', left: '50%', top: '52%', transform: `translate(-50%,-50%) rotate(-7deg) scale(${slam})`, opacity: slam, background: '#0f172a', color: '#fff', border: '5px solid #ffffff', padding: '14px 40px', borderRadius: 18, fontSize: 44, fontWeight: 900, boxShadow: '0 24px 60px rgba(15,23,42,0.45)', whiteSpace: 'nowrap' }}>
            100% AUTOMATED
          </div>
        </div>
      </div>
    );
  }

  // Pattern 2: Concentric Radial Competitor / Buyer Radar + PICKED Card
  if (idx === 1) {
    const nodes = [
      { label: 'IndiaMART', x: 140, y: 80, col: '#2563eb' },
      { label: 'WhatsApp', x: 740, y: 80, col: '#16a34a' },
      { label: 'Google Maps', x: 110, y: 310, col: '#ea580c' },
      { label: 'Export Lead', x: 760, y: 310, col: '#7c3aed' },
    ];
    return (
      <div style={{ width: 960, transform: `scale(${(0.86 + 0.14 * spr) * camScale}) translateY(${floatY}px)` }}>
        <div style={{ fontSize: 60, fontWeight: 900, textAlign: 'center', marginBottom: 22, color: '#0f172a', lineHeight: 1.12 }}>{sc.headline}</div>
        <div style={{ position: 'relative', height: 470, background: '#ffffff', border: '3.5px solid #e2e8f0', borderRadius: 42, overflow: 'hidden', boxShadow: '0 30px 80px rgba(15,23,42,0.12)' }}>
          {/* Concentric Dashed Radar Rings */}
          {[180, 320, 460].map((d, ri) => (
            <div key={ri} style={{ position: 'absolute', left: '50%', top: '52%', width: d, height: d, marginLeft: -d / 2, marginTop: -d / 2, borderRadius: '50%', border: '2.5px dashed #cbd5e1', transform: `rotate(${t * (ri % 2 === 0 ? 12 : -10)}deg)` }} />
          ))}
          {/* Center Dark Isometric Hub */}
          <div style={{ position: 'absolute', left: '50%', top: '52%', transform: 'translate(-50%,-50%)', background: '#0f172a', color: '#fff', padding: '24px 36px', borderRadius: 26, fontSize: 28, fontWeight: 900, boxShadow: '0 22px 50px rgba(15,23,42,0.35)', zIndex: 5 }}>
            🎯 {props.brandName} Radar
          </div>
          {nodes.map((n, k) => {
            const ns = spring({ frame: Math.max(0, sceneFrame - k * 6), fps, config: { damping: 12, stiffness: 210 } });
            return (
              <div key={k} style={{ position: 'absolute', left: n.x, top: n.y, transform: `scale(${ns})`, background: '#ffffff', border: `3px solid ${n.col}`, borderRadius: 20, padding: '14px 22px', fontSize: 22, fontWeight: 900, color: '#0f172a', boxShadow: '0 14px 32px rgba(15,23,42,0.1)' }}>
                {n.label}
              </div>
            );
          })}
          <div style={{ position: 'absolute', right: 32, bottom: 24, background: '#10b981', color: '#fff', padding: '10px 24px', borderRadius: 16, fontSize: 24, fontWeight: 900, transform: `scale(${slam})` }}>
            HOT BUYER PICKED ✓
          </div>
        </div>
      </div>
    );
  }

  // Pattern 3: 3-Cylinder Data Funnel -> Live Horizontal Conversion Bars
  if (idx === 2) {
    const cyls = [
      { label: 'leads.db', sub: '1,240 leads', col: '#3b82f6' },
      { label: 'whatsapp.db', sub: '2s auto-reply', col: '#10b981' },
      { label: 'deals.db', sub: '3X closed', col: '#f59e0b' },
    ];
    return (
      <div style={{ width: 960, transform: `scale(${(0.86 + 0.14 * spr) * camScale}) translateY(${floatY}px)` }}>
        <div style={{ fontSize: 60, fontWeight: 900, textAlign: 'center', marginBottom: 22, color: '#0f172a', lineHeight: 1.12 }}>{sc.headline}</div>
        <div style={{ background: '#ffffff', border: '3.5px solid #bfdbfe', borderRadius: 42, padding: 40, boxShadow: '0 30px 80px rgba(15,23,42,0.12)' }}>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3,1fr)', gap: 18, marginBottom: 26 }}>
            {cyls.map((c, k) => (
              <div key={k} style={{ background: '#f8fafc', border: `3px solid ${c.col}`, borderRadius: 26, padding: '22px 16px', textAlign: 'center' }}>
                <div style={{ width: 64, height: 64, borderRadius: '50%', background: c.col, color: '#fff', fontSize: 28, fontWeight: 900, display: 'flex', alignItems: 'center', justifyContent: 'center', margin: '0 auto 10px' }}>🛢</div>
                <div style={{ fontSize: 24, fontWeight: 900, color: '#0f172a' }}>{c.label}</div>
                <div style={{ fontSize: 19, fontWeight: 800, color: c.col, marginTop: 4 }}>{c.sub}</div>
              </div>
            ))}
          </div>
          {items.slice(0, 2).map((it, k) => (
            <div key={k} style={{ background: '#f1f5f9', borderRadius: 20, padding: '18px 24px', marginBottom: 14 }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 24, fontWeight: 900, color: '#0f172a', marginBottom: 10 }}>
                <span>🔥 {it}</span>
                <span style={{ color: '#2563eb' }}>{k === 0 ? '+310%' : '24/7'}</span>
              </div>
              <div style={{ height: 12, background: '#cbd5e1', borderRadius: 999, overflow: 'hidden' }}>
                <div style={{ width: `${Math.min(100, Math.round(p * (k === 0 ? 120 : 105)))}%`, height: '100%', background: k === 0 ? '#ef4444' : '#10b981', borderRadius: 999 }} />
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  // Pattern 4: 3D Isometric Conveyor Belt + Multi-Channel Auto-Sync Bar
  const progPct = Math.min(100, Math.round(p * 125));
  return (
    <div style={{ width: 960, transform: `scale(${(0.86 + 0.14 * spr) * camScale}) translateY(${floatY}px)` }}>
      <div style={{ fontSize: 60, fontWeight: 900, textAlign: 'center', marginBottom: 22, color: '#0f172a', lineHeight: 1.12 }}>{sc.headline}</div>
      <div style={{ background: '#ffffff', border: '3.5px solid #ddd6fe', borderRadius: 42, padding: 40, boxShadow: '0 30px 80px rgba(15,23,42,0.12)' }}>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 18, marginBottom: 28 }}>
          <div style={{ flex: 1, background: '#0f172a', color: '#fff', borderRadius: 26, padding: 26, textAlign: 'center', boxShadow: '0 20px 45px rgba(15,23,42,0.28)' }}>
            <div style={{ fontSize: 18, color: '#94a3b8', fontWeight: 800 }}>STAGE 1</div>
            <div style={{ fontSize: 28, fontWeight: 900, marginTop: 6 }}>{items[0] || 'AI Capture'}</div>
            <div style={{ marginTop: 10, background: '#2563eb', borderRadius: 999, padding: '6px 14px', fontSize: 18, fontWeight: 900, display: 'inline-block' }}>{progPct}%</div>
          </div>
          <div style={{ fontSize: 40, fontWeight: 900, color: '#10b981' }}>➜</div>
          <div style={{ flex: 1, background: '#0f172a', color: '#fff', borderRadius: 26, padding: 26, textAlign: 'center', boxShadow: '0 20px 45px rgba(15,23,42,0.28)' }}>
            <div style={{ fontSize: 18, color: '#94a3b8', fontWeight: 800 }}>STAGE 2</div>
            <div style={{ fontSize: 28, fontWeight: 900, marginTop: 6 }}>{items[1] || 'Pro Auto Close'}</div>
            <div style={{ marginTop: 10, background: '#10b981', borderRadius: 999, padding: '6px 14px', fontSize: 18, fontWeight: 900, display: 'inline-block' }}>PRO SYNC ✓</div>
          </div>
        </div>
        <div style={{ background: '#ecfdf5', border: '2.5px solid #10b981', borderRadius: 24, padding: '20px 26px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <span style={{ fontSize: 25, fontWeight: 900, color: '#065f46' }}>🚀 Auto-Sync: IG • FB • YouTube • WhatsApp</span>
          <span style={{ background: '#10b981', color: '#fff', padding: '8px 18px', borderRadius: 999, fontSize: 20, fontWeight: 900 }}>LIVE ✓</span>
        </div>
      </div>
    </div>
  );
};
