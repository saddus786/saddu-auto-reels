import React from 'react';
import { interpolate, spring } from 'remotion';
import { ReelProps, SceneSpec } from '../SadduMasterReel';
import { SharedBrandOutro, SharedCommentCard } from './SharedBlocks';

/** World 1 (Viral Reference #1 — Pastel Gradient Mesh + Color Wipe Transitions + Red Stamp + 7-Day Calendar + Laser Scan) */
export const PastelViralWorld: React.FC<{ props: ReelProps; sc: SceneSpec; idx: number; p: number; t: number; sceneFrame: number; fps: number }> = ({ props, sc, idx, p, t, sceneFrame, fps }) => {
  const spr = spring({ frame: sceneFrame, fps, config: { damping: 13, stiffness: 180 } });
  const slam = spring({ frame: Math.max(0, sceneFrame - 24), fps, config: { damping: 10, stiffness: 260 } });
  const items = sc.ui_items?.length ? sc.ui_items : ['Auto Replies', 'CRM Tracking', '3x Conversions'];
  const tilt = `perspective(1200px) rotateY(${Math.sin(t * 1.9) * 3.5}deg) translateY(${Math.sin(t * 2.4) * 8}px)`;

  if (idx === props.scenes.length - 1) return <SharedBrandOutro props={props} t={t} sceneFrame={sceneFrame} fps={fps} acc1="#7c3aed" acc2="#10b981" isDark={false} />;
  if (idx === props.scenes.length - 2) return <SharedCommentCard props={props} sc={sc} p={p} sceneFrame={sceneFrame} fps={fps} acc1="#7c3aed" acc2="#10b981" isDark={false} />;

  if (idx === 0) {
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ fontSize: 66, fontWeight: 900, textAlign: 'center', marginBottom: 24, lineHeight: 1.12 }}>{sc.headline}</div>
        <div style={{ position: 'relative', background: '#ffffff', borderRadius: 42, padding: 46, boxShadow: '0 34px 90px rgba(15,23,42,0.16)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
            <span style={{ fontSize: 32, fontWeight: 900 }}>Business Leads Dashboard</span>
            <span style={{ background: '#fee2e2', color: '#dc2626', padding: '10px 22px', borderRadius: 999, fontSize: 24, fontWeight: 900 }}>0% Auto Growth</span>
          </div>
          <div style={{ fontSize: 130, fontWeight: 900, lineHeight: 1, marginBottom: 20 }}>0 <span style={{ fontSize: 38, color: '#64748b' }}>Auto Sales</span></div>
          <svg width="860" height="100" viewBox="0 0 860 100"><path d="M 10 55 Q 150 48, 300 58 T 600 52 T 850 60" stroke="#ef4444" strokeWidth="10" fill="none" strokeLinecap="round" /></svg>
          <div style={{ display: 'flex', gap: 16, marginTop: 18 }}>
            <div style={{ flex: 1, background: '#f8fafc', borderRadius: 18, padding: 20, fontSize: 24, fontWeight: 900, textAlign: 'center' }}>Missed: 42</div>
            <div style={{ flex: 1, background: '#f8fafc', borderRadius: 18, padding: 20, fontSize: 24, fontWeight: 900, textAlign: 'center' }}>Slow Reply: 4h</div>
            <div style={{ flex: 1, background: '#f8fafc', borderRadius: 18, padding: 20, fontSize: 24, fontWeight: 900, textAlign: 'center' }}>Lost: 70%</div>
          </div>
          <div style={{ position: 'absolute', left: '50%', top: '52%', transform: `translate(-50%,-50%) rotate(-10deg) scale(${slam})`, opacity: slam, background: '#fff', border: '12px solid #dc2626', color: '#dc2626', padding: '20px 60px', borderRadius: 28, fontSize: 84, fontWeight: 900, boxShadow: '0 26px 70px rgba(220,38,38,0.4)' }}>
            STOP LOSS!
          </div>
        </div>
      </div>
    );
  }

  if (idx === 1) {
    // Two-Icon Dashed Bridge + Connected File Checklist (Exact Reference #1 Scene 3)
    const conn = p > 0.42;
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ fontSize: 64, fontWeight: 900, textAlign: 'center', marginBottom: 26 }}>{sc.headline}</div>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 24, marginBottom: 28 }}>
          <div style={{ width: 150, height: 150, borderRadius: 36, background: '#ff5a36', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 44, fontWeight: 900, boxShadow: '0 22px 50px rgba(255,90,54,0.4)' }}>AI</div>
          <div style={{ width: 220, borderTop: `8px dashed ${conn ? '#10b981' : '#3b82f6'}`, position: 'relative' }}>
            <div style={{ position: 'absolute', top: -24, left: '50%', transform: 'translateX(-50%)', background: conn ? '#10b981' : '#2563eb', color: '#fff', padding: '8px 20px', borderRadius: 999, fontSize: 20, fontWeight: 900, whiteSpace: 'nowrap' }}>{conn ? '● CONNECTED' : 'SYNCING...'}</div>
          </div>
          <div style={{ width: 150, height: 150, borderRadius: 36, background: '#16a34a', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 38, fontWeight: 900, boxShadow: '0 22px 50px rgba(22,163,74,0.4)' }}>SALES</div>
        </div>
        <div style={{ background: '#ffffff', borderRadius: 38, padding: 40, boxShadow: '0 30px 80px rgba(15,23,42,0.16)' }}>
          {items.slice(0, 3).map((it, k) => {
            const rs = spring({ frame: Math.max(0, sceneFrame - k * 9), fps, config: { damping: 14, stiffness: 200 } });
            return (
              <div key={k} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: '#fef2f2', border: '2px solid #fecaca', borderRadius: 22, padding: '24px 28px', marginBottom: 16, transform: `translateX(${(1 - rs) * -45}px)`, opacity: rs }}>
                <span style={{ fontSize: 32, fontWeight: 900, color: '#991b1b' }}>⚠ {it}</span>
                <span style={{ width: 48, height: 48, borderRadius: '50%', background: '#ef4444', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 28, fontWeight: 900 }}>✕</span>
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  if (idx === 2) {
    // 7-Day Autopilot Calendar Grid (Exact Reference #1 Scene 9)
    const days = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'];
    const cols = ['#7c3aed', '#2563eb', '#10b981', '#f97316', '#ec4899', '#0ea5e9', '#16a34a'];
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ fontSize: 64, fontWeight: 900, textAlign: 'center', marginBottom: 24 }}>{sc.headline}</div>
        <div style={{ background: '#ffffff', borderRadius: 42, padding: 42, boxShadow: '0 34px 90px rgba(15,23,42,0.16)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
            <span style={{ fontSize: 30, fontWeight: 900, color: '#7c3aed' }}>📅 7-Day Automated Sales Engine</span>
            <span style={{ background: '#ede9fe', color: '#6d28d9', padding: '6px 16px', borderRadius: 999, fontSize: 20, fontWeight: 900 }}>Automated Timeline</span>
          </div>
          <div style={{ display: 'flex', gap: 10, marginBottom: 20 }}>
            {['#7c3aed', '#f97316', '#2563eb', '#10b981'].map((c, ci) => (
              <div key={ci} style={{ flex: ci === 0 ? 1.4 : 1, height: 18, borderRadius: 999, background: c, opacity: p > ci * 0.15 ? 1 : 0.25 }} />
            ))}
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(7,1fr)', gap: 12, marginBottom: 26 }}>
            {days.map((d, k) => {
              const cs = spring({ frame: Math.max(0, sceneFrame - k * 4), fps, config: { damping: 12, stiffness: 220 } });
              return (
                <div key={d} style={{ background: cols[k], color: '#fff', borderRadius: 20, padding: '22px 8px', textAlign: 'center', transform: `scale(${cs})` }}>
                  <div style={{ fontSize: 20, fontWeight: 900 }}>{d}</div>
                  <div style={{ fontSize: 24, fontWeight: 900, marginTop: 10 }}>LIVE</div>
                  <div style={{ fontSize: 22, marginTop: 6 }}>✓</div>
                </div>
              );
            })}
          </div>
          <div style={{ background: '#0f172a', color: '#4ade80', borderRadius: 22, padding: '22px 28px', fontFamily: 'monospace', fontSize: 25, fontWeight: 800 }}>
            $ saddu-ai --autopilot=ON → 24/7 Leads Active ✓
          </div>
        </div>
      </div>
    );
  }

  // Scene 3: Virality Laser Scan + Dancing Audio Waveform + Upward Curve
  const laserX = interpolate(p, [0, 1], [30, 820]);
  return (
    <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
      <div style={{ fontSize: 64, fontWeight: 900, textAlign: 'center', marginBottom: 24 }}>{sc.headline}</div>
      <div style={{ position: 'relative', background: '#ffffff', borderRadius: 42, padding: 44, boxShadow: '0 34px 90px rgba(15,23,42,0.16)', overflow: 'hidden' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 20 }}>
          <span style={{ fontSize: 32, fontWeight: 900 }}>🔥 Live Growth Scanner</span>
          <span style={{ background: '#10b981', color: '#fff', padding: '8px 22px', borderRadius: 999, fontSize: 24, fontWeight: 900 }}>+{Math.round(300 * Math.min(1, p * 1.4))}%</span>
        </div>
        {/* Animated Waveform */}
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', height: 90, marginBottom: 24, padding: '0 10px' }}>
          {Array.from({ length: 28 }).map((_, i) => (
            <div key={i} style={{ width: 14, borderRadius: 8, background: i % 2 === 0 ? '#7c3aed' : '#2563eb', height: `${22 + Math.abs(Math.sin(t * 7 + i * 0.6)) * 64}px` }} />
          ))}
        </div>
        <svg width="860" height="220" viewBox="0 0 860 220">
          <path d="M 20 195 Q 240 180, 440 110 T 840 25" stroke="#e2e8f0" strokeWidth="12" fill="none" />
          <path d="M 20 195 Q 240 180, 440 110 T 840 25" stroke="#2563eb" strokeWidth="14" fill="none" strokeLinecap="round" strokeDasharray="860" strokeDashoffset={860 * (1 - Math.min(1, p * 1.4))} />
        </svg>
        {/* Red Scanning Laser Line */}
        <div style={{ position: 'absolute', top: 0, bottom: 0, left: laserX, width: 6, background: '#ef4444', boxShadow: '0 0 24px #ef4444' }} />
      </div>
    </div>
  );
};
