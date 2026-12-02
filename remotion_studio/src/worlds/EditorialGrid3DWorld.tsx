import React from 'react';
import { interpolate, spring } from 'remotion';
import { ReelProps, SceneSpec } from '../SadduMasterReel';
import { SharedBrandOutro, SharedCommentCard } from './SharedBlocks';

/**
 * World 8 (Editorial 3D Grid — inspired by buildwithakhil.ai reference):
 * 1. 3D Perspective Tilted Card Wall + Giant Blue Counter
 * 2. 3-Tier Conversion Funnel with Side Callouts
 * 3. Monthly Automation Calendar + Live Bar Chart
 * 4. Mechanical Flip-Clock Counter + 24/7 Analog Clock
 */
export const EditorialGrid3DWorld: React.FC<{
  props: ReelProps;
  sc: SceneSpec;
  idx: number;
  p: number;
  t: number;
  sceneFrame: number;
  fps: number;
}> = ({ props, sc, idx, p, t, sceneFrame, fps }) => {
  const spr = spring({ frame: sceneFrame, fps, config: { damping: 12, stiffness: 190 } });
  const items = sc.ui_items?.length ? sc.ui_items : ['Auto Replies', 'CRM Sync', '3X Sales'];
  const camScale = 1 + p * 0.038;
  const floatY = Math.sin(t * 2.4 + idx) * 6;

  if (idx === props.scenes.length - 1) {
    return <SharedBrandOutro props={props} t={t} sceneFrame={sceneFrame} fps={fps} acc1="#2563eb" acc2="#10b981" isDark={false} />;
  }
  if (idx === props.scenes.length - 2) {
    return <SharedCommentCard props={props} sc={sc} p={p} sceneFrame={sceneFrame} fps={fps} acc1="#2563eb" acc2="#10b981" isDark={false} />;
  }

  // Pattern 1: 3D Perspective Card Wall + Giant Counter
  if (idx === 0) {
    const count = Math.round(100 * Math.min(1, p * 1.6));
    return (
      <div style={{ width: 960, transform: `scale(${(0.86 + 0.14 * spr) * camScale}) translateY(${floatY}px)`, textAlign: 'center' }}>
        <div style={{ fontSize: 60, fontWeight: 900, color: '#0f172a', marginBottom: 14, lineHeight: 1.12 }}>{sc.headline}</div>
        <div style={{ fontSize: 124, fontWeight: 900, color: '#2563eb', lineHeight: 1, letterSpacing: -3 }}>{count}x</div>
        <div style={{ fontSize: 24, fontWeight: 900, color: '#475569', marginBottom: 18 }}>AUTOMATED INQUIRIES • 30 DAYS</div>
        <div style={{ transform: 'perspective(900px) rotateX(22deg)', display: 'grid', gridTemplateColumns: 'repeat(5,1fr)', gap: 12, padding: '18px 24px', background: 'rgba(255,255,255,0.85)', borderRadius: 34, border: '2.5px solid #cbd5e1', boxShadow: '0 30px 70px rgba(37,99,235,0.18)' }}>
          {Array.from({ length: 15 }).map((_, k) => {
            const lit = p * 16 > k;
            return (
              <div key={k} style={{ height: 92, borderRadius: 16, background: lit ? (k % 3 === 0 ? '#2563eb' : k % 3 === 1 ? '#1d4ed8' : '#f97316') : '#e2e8f0', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 22, fontWeight: 900, boxShadow: lit ? '0 10px 20px rgba(37,99,235,0.28)' : 'none' }}>
                {lit ? '▶' : ''}
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  // Pattern 2: 3-Tier Dark Conversion Funnel
  if (idx === 1) {
    const tiers = [
      { label: '100% Inquiries', w: '92%', col: '#1e3a8a', tag: items[0] || 'Raw Leads' },
      { label: 'Instant Reply', w: '72%', col: '#2563eb', tag: items[1] || '2-Sec AI' },
      { label: '3X Closed Deals', w: '54%', col: '#10b981', tag: items[2] || 'Revenue ↑' },
    ];
    return (
      <div style={{ width: 960, transform: `scale(${(0.86 + 0.14 * spr) * camScale}) translateY(${floatY}px)` }}>
        <div style={{ fontSize: 60, fontWeight: 900, textAlign: 'center', color: '#0f172a', marginBottom: 22, lineHeight: 1.12 }}>{sc.headline}</div>
        <div style={{ background: '#0b1120', borderRadius: 42, padding: 42, border: '3px solid #1e293b', boxShadow: '0 32px 80px rgba(15,23,42,0.35)', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18 }}>
          <div style={{ fontSize: 24, fontWeight: 900, color: '#60a5fa', letterSpacing: 2 }}>CONVERSION FUNNEL MONITOR</div>
          {tiers.map((tr, k) => {
            const ts = spring({ frame: Math.max(0, sceneFrame - k * 8), fps, config: { damping: 12, stiffness: 200 } });
            return (
              <div key={k} style={{ width: tr.w, background: tr.col, color: '#fff', borderRadius: 22, padding: '24px 28px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', transform: `scale(${ts})`, boxShadow: '0 14px 30px rgba(0,0,0,0.25)' }}>
                <span style={{ fontSize: 30, fontWeight: 900 }}>{tr.label}</span>
                <span style={{ background: 'rgba(255,255,255,0.2)', padding: '8px 18px', borderRadius: 999, fontSize: 21, fontWeight: 900 }}>{tr.tag}</span>
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  // Pattern 3: 30-Day Automation Calendar + Bar Chart
  if (idx === 2) {
    const activeDay = Math.round(14 * Math.min(1, p * 1.4));
    return (
      <div style={{ width: 960, transform: `scale(${(0.86 + 0.14 * spr) * camScale}) translateY(${floatY}px)` }}>
        <div style={{ fontSize: 60, fontWeight: 900, textAlign: 'center', color: '#0f172a', marginBottom: 22, lineHeight: 1.12 }}>{sc.headline}</div>
        <div style={{ background: '#ffffff', border: '3px solid #bfdbfe', borderRadius: 40, padding: 36, boxShadow: '0 28px 75px rgba(15,23,42,0.12)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 18 }}>
            <span style={{ fontSize: 28, fontWeight: 900, color: '#0f172a' }}>📅 30-Day Autopilot Calendar</span>
            <span style={{ background: '#2563eb', color: '#fff', padding: '8px 20px', borderRadius: 999, fontSize: 22, fontWeight: 900 }}>{activeDay * 2}x Active</span>
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(7,1fr)', gap: 10, marginBottom: 22 }}>
            {Array.from({ length: 14 }).map((_, k) => (
              <div key={k} style={{ height: 54, borderRadius: 14, background: k <= activeDay ? '#dbeafe' : '#f8fafc', border: `2px solid ${k <= activeDay ? '#2563eb' : '#e2e8f0'}`, color: '#1d4ed8', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 20, fontWeight: 900 }}>
                {k <= activeDay ? '✓' : k + 1}
              </div>
            ))}
          </div>
          {/* Live Growing Bar Chart */}
          <div style={{ display: 'flex', alignItems: 'flex-end', gap: 12, height: 110, background: '#f8fafc', borderRadius: 22, padding: '16px 20px' }}>
            {[35, 48, 42, 65, 74, 88, 95, 100].map((h, k) => (
              <div key={k} style={{ flex: 1, height: `${Math.round(h * Math.min(1, p * 1.4))}%`, background: k >= 5 ? '#10b981' : '#2563eb', borderRadius: '10px 10px 4px 4px' }} />
            ))}
          </div>
        </div>
      </div>
    );
  }

  // Pattern 4: Flip-Clock Counter + 24/7 Spinning Analog Clock
  const digits = String(Math.round(631 * Math.min(1, p * 1.3))).padStart(4, '0').split('');
  const deg = interpolate(p, [0, 1], [0, 360]);
  return (
    <div style={{ width: 960, transform: `scale(${(0.86 + 0.14 * spr) * camScale}) translateY(${floatY}px)` }}>
      <div style={{ fontSize: 60, fontWeight: 900, textAlign: 'center', color: '#0f172a', marginBottom: 22, lineHeight: 1.12 }}>{sc.headline}</div>
      <div style={{ background: '#0f172a', color: '#fff', borderRadius: 42, padding: 42, boxShadow: '0 32px 80px rgba(15,23,42,0.35)', display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 28 }}>
        <div>
          <div style={{ fontSize: 22, fontWeight: 800, color: '#94a3b8', marginBottom: 14 }}>AUTOMATED ACTIONS</div>
          <div style={{ display: 'flex', gap: 10, marginBottom: 22 }}>
            {digits.map((d, k) => (
              <div key={k} style={{ width: 78, height: 102, background: '#1e293b', border: '2px solid #334155', borderRadius: 18, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 58, fontWeight: 900 }}>{d}</div>
            ))}
          </div>
          <div style={{ fontSize: 24, fontWeight: 900, color: '#4ade80' }}>✓ {items[0] || '24/7 Instant Response'}</div>
        </div>
        {/* Animated Clock */}
        <svg width="190" height="190" viewBox="0 0 180 180">
          <circle cx="90" cy="90" r="80" fill="#1e293b" stroke="#3b82f6" strokeWidth="8" />
          <line x1="90" y1="90" x2="90" y2="34" stroke="#ffffff" strokeWidth="7" strokeLinecap="round" transform={`rotate(${deg} 90 90)`} />
          <line x1="90" y1="90" x2="128" y2="90" stroke="#10b981" strokeWidth="7" strokeLinecap="round" transform={`rotate(${deg * 0.25} 90 90)`} />
          <circle cx="90" cy="90" r="8" fill="#3b82f6" />
        </svg>
      </div>
    </div>
  );
};
