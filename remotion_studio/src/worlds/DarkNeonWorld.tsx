import React from 'react';
import { spring } from 'remotion';
import { ReelProps, SceneSpec } from '../SadduMasterReel';
import { SharedBrandOutro, SharedCommentCard } from './SharedBlocks';

/** World 2 (Viral Reference #2 — Pitch-Black Obsidian + Neon Coral Red + 11-Tile Counter + Retention Graph + 10s Ring) */
export const DarkNeonWorld: React.FC<{ props: ReelProps; sc: SceneSpec; idx: number; p: number; t: number; sceneFrame: number; fps: number }> = ({ props, sc, idx, p, t, sceneFrame, fps }) => {
  const spr = spring({ frame: sceneFrame, fps, config: { damping: 13, stiffness: 180 } });
  const slam = spring({ frame: Math.max(0, sceneFrame - 20), fps, config: { damping: 10, stiffness: 250 } });
  const items = sc.ui_items?.length ? sc.ui_items : ['Instant Reply', 'Auto CRM', '3x Conversions'];
  const tilt = `perspective(1200px) rotateY(${Math.sin(t * 1.8) * 3.5}deg) translateY(${Math.sin(t * 2.4) * 8}px)`;

  if (idx === props.scenes.length - 1) return <SharedBrandOutro props={props} t={t} sceneFrame={sceneFrame} fps={fps} acc1="#ff4d4f" acc2="#10b981" isDark={true} />;
  if (idx === props.scenes.length - 2) return <SharedCommentCard props={props} sc={sc} p={p} sceneFrame={sceneFrame} fps={fps} acc1="#ff4d4f" acc2="#10b981" isDark={true} />;

  if (idx === 0) {
    // Giant Animated Counter + 9 Neon Capability Tiles (Exact Reference #2 Scene 3)
    const count = Math.round(11 * Math.min(1, p * 1.8));
    const skills = ['Website', 'WhatsApp', 'CRM', 'AI Voice', 'SEO', 'IG Bot', 'Mobile App', 'Payments', 'Analytics'];
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})`, textAlign: 'center' }}>
        <div style={{ display: 'inline-block', background: '#ff4d4f', color: '#fff', padding: '10px 28px', borderRadius: 999, fontSize: 26, fontWeight: 900, marginBottom: 14 }}>{props.service.toUpperCase()}</div>
        <div style={{ fontSize: 64, fontWeight: 900, marginBottom: 20, lineHeight: 1.12 }}>{sc.headline}</div>
        <div style={{ fontSize: 150, fontWeight: 900, color: '#ffffff', lineHeight: 1, textShadow: '0 0 50px rgba(255,77,79,0.65)' }}>{count}+</div>
        <div style={{ fontSize: 26, color: '#ff4d4f', fontWeight: 900, letterSpacing: 4, marginBottom: 24 }}>AI AUTOMATION SYSTEMS</div>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3,1fr)', gap: 16 }}>
          {skills.map((sk, k) => {
            const ts = spring({ frame: Math.max(0, sceneFrame - k * 3), fps, config: { damping: 12, stiffness: 220 } });
            return (
              <div key={sk} style={{ background: '#111520', border: `3px solid ${k % 2 === 0 ? '#ff4d4f' : '#262d3f'}`, borderRadius: 22, padding: '22px 12px', transform: `scale(${ts})` }}>
                <div style={{ fontSize: 18, color: '#ff4d4f', fontWeight: 900 }}>0{k + 1}</div>
                <div style={{ fontSize: 28, fontWeight: 900, marginTop: 4 }}>{sk}</div>
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  if (idx === 1) {
    // Retention / Revenue Drop Graph + Red Warning Circle
    const dashOff = 800 * (1 - Math.min(1, p * 1.5));
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ fontSize: 64, fontWeight: 900, textAlign: 'center', marginBottom: 24 }}>{sc.headline}</div>
        <div style={{ position: 'relative', background: '#0e121b', border: '4px solid #ff4d4f', borderRadius: 42, padding: 44, boxShadow: '0 32px 90px rgba(255,77,79,0.28)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
            <span style={{ fontSize: 28, fontWeight: 900, color: '#fca5a5' }}>Lead Conversion Drop-off</span>
            <span style={{ background: '#ff4d4f', color: '#fff', padding: '8px 20px', borderRadius: 999, fontSize: 22, fontWeight: 900 }}>-74% LOST</span>
          </div>
          <svg width="860" height="290" viewBox="0 0 860 290">
            <path d="M 30 45 Q 240 65, 440 190 T 830 265" stroke="#1e293b" strokeWidth="12" fill="none" />
            <path d="M 30 45 Q 240 65, 440 190 T 830 265" stroke="#ff4d4f" strokeWidth="14" fill="none" strokeLinecap="round" strokeDasharray="800" strokeDashoffset={dashOff} />
            <circle cx="440" cy="190" r="44" stroke="#ff4d4f" strokeWidth="5" fill="rgba(255,77,79,0.18)" opacity={p > 0.4 ? 1 : 0} />
          </svg>
          <div style={{ display: 'flex', gap: 16, marginTop: 18 }}>
            {items.slice(0, 3).map((it, k) => (
              <div key={k} style={{ flex: 1, background: '#161b29', border: '2px solid #ef4444', borderRadius: 20, padding: 20, textAlign: 'center', fontSize: 24, fontWeight: 900, fontFamily: "'Noto Sans', 'DejaVu Sans', sans-serif" }}>⚠ {it}</div>
            ))}
          </div>
        </div>
      </div>
    );
  }

  if (idx === 2) {
    // Mac Terminal Window + Spinning -> Checked Rows + Tilted "100% AUTO" Stamp (Exact Reference #2 Scene 1)
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ fontSize: 64, fontWeight: 900, textAlign: 'center', marginBottom: 24 }}>{sc.headline}</div>
        <div style={{ position: 'relative', background: '#0e1118', border: '4px solid #ff4d4f', borderRadius: 38, padding: 40, boxShadow: '0 32px 90px rgba(0,0,0,0.55)' }}>
          <div style={{ display: 'flex', gap: 12, marginBottom: 24 }}>
            <span style={{ width: 18, height: 18, borderRadius: '50%', background: '#ef4444' }} />
            <span style={{ width: 18, height: 18, borderRadius: '50%', background: '#f59e0b' }} />
            <span style={{ width: 18, height: 18, borderRadius: '50%', background: '#10b981' }} />
            <span style={{ marginLeft: 12, color: '#94a3b8', fontSize: 20, fontFamily: 'monospace' }}>saddu-engine • live-system</span>
          </div>
          {items.slice(0, 3).map((it, k) => {
            const rs = spring({ frame: Math.max(0, sceneFrame - k * 10), fps, config: { damping: 13, stiffness: 190 } });
            return (
              <div key={k} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: '#161b28', borderRadius: 20, padding: '26px 30px', marginBottom: 18, transform: `translateX(${(1 - rs) * 45}px)`, opacity: rs }}>
                <span style={{ fontSize: 32, fontWeight: 900 }}>⚡ {it}</span>
                <span style={{ width: 46, height: 46, borderRadius: '50%', background: '#ff4d4f', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 26, fontWeight: 900 }}>✓</span>
              </div>
            );
          })}
          <div style={{ position: 'absolute', right: 24, top: -24, background: '#ff4d4f', color: '#fff', padding: '12px 32px', borderRadius: 16, fontSize: 34, fontWeight: 900, transform: `rotate(6deg) scale(${slam})`, boxShadow: '0 18px 40px rgba(255,77,79,0.5)' }}>100% AUTO ✓</div>
        </div>
      </div>
    );
  }

  // Scene 3: 10-Second Circular Red Countdown Ring (Exact Reference #2 Scene 10)
  const sec = Math.min(10, Math.round(10 * Math.min(1, p * 1.4)));
  const ringOff = 628 * (1 - Math.min(1, p * 1.4));
  return (
    <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})`, textAlign: 'center' }}>
      <div style={{ fontSize: 64, fontWeight: 900, marginBottom: 24 }}>{sc.headline}</div>
      <div style={{ background: '#0f131f', border: '4px solid #10b981', borderRadius: 42, padding: 44, boxShadow: '0 34px 90px rgba(16,185,129,0.28)' }}>
        <svg width="260" height="260" viewBox="0 0 260 260" style={{ marginBottom: 20 }}>
          <circle cx="130" cy="130" r="100" stroke="#1e293b" strokeWidth="18" fill="none" />
          <circle cx="130" cy="130" r="100" stroke="#ff4d4f" strokeWidth="18" fill="none" strokeLinecap="round" strokeDasharray="628" strokeDashoffset={ringOff} transform="rotate(-90 130 130)" />
          <text x="130" y="148" textAnchor="middle" fill="#ffffff" fontSize="78" fontWeight="900">{sec}s</text>
        </svg>
        <div style={{ fontSize: 30, fontWeight: 900, color: '#4ade80', marginBottom: 18 }}>INSTANT RESPONSE • 3X CONVERSIONS</div>
        {/* Animated Score Bars (Hook & Conversion Score) */}
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12, marginBottom: 18, textAlign: 'left' }}>
          {[{ l: 'Response Speed', v: 96 }, { l: 'Lead Capture', v: 94 }].map((bar, bi) => (
            <div key={bi} style={{ background: '#161b29', borderRadius: 14, padding: '12px 16px' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 18, fontWeight: 900, marginBottom: 6 }}>
                <span style={{ color: '#cbd5e1' }}>{bar.l}</span>
                <span style={{ color: '#ff4d4f' }}>{Math.round(bar.v * Math.min(1, p * 1.4))}%</span>
              </div>
              <div style={{ height: 8, background: '#1e293b', borderRadius: 999, overflow: 'hidden' }}>
                <div style={{ width: `${Math.round(bar.v * Math.min(1, p * 1.4))}%`, height: '100%', background: '#ff4d4f', borderRadius: 999 }} />
              </div>
            </div>
          ))}
        </div>
        <div style={{ display: 'flex', gap: 16 }}>
          {items.slice(0, 3).map((it, k) => (
            <div key={k} style={{ flex: 1, background: '#161b29', border: '2px solid #10b981', borderRadius: 20, padding: '22px 12px', fontSize: 24, fontWeight: 900 }}>✓ {it}</div>
          ))}
        </div>
      </div>
    </div>
  );
};
