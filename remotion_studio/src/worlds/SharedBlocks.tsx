import React from 'react';
import { Img, interpolate, spring, staticFile } from 'remotion';
import { ReelProps, SceneSpec } from '../SadduMasterReel';

export const SharedCommentCard: React.FC<{
  props: ReelProps;
  sc: SceneSpec;
  p: number;
  sceneFrame: number;
  fps: number;
  acc1: string;
  acc2: string;
  isDark: boolean;
}> = ({ props, sc, p, sceneFrame, fps, acc1, acc2, isDark }) => {
  const spr = spring({ frame: sceneFrame, fps, config: { damping: 13, stiffness: 180 } });
  const dmSpr = spring({ frame: Math.max(0, sceneFrame - Math.round(fps * 2.2)), fps, config: { damping: 12, stiffness: 200 } });
  const kw = props.ctaKeyword || 'AUTO';
  const typed = kw.slice(0, Math.ceil(kw.length * Math.min(1, p * 2.5)));
  const curX = interpolate(p, [0.22, 0.46], [850, 760], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const curY = interpolate(p, [0.22, 0.46], [520, 265], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const clickScale = p > 0.46 && p < 0.54 ? 0.8 : 1;

  return (
    <div style={{ position: 'relative', width: 960, transform: `scale(${0.86 + 0.14 * spr})` }}>
      <div style={{ fontSize: 64, fontWeight: 900, textAlign: 'center', marginBottom: 26, lineHeight: 1.12 }}>{sc.headline}</div>
      <div style={{ background: isDark ? '#111827' : '#ffffff', color: isDark ? '#fff' : '#0f172a', border: `4px solid ${acc1}`, borderRadius: 42, padding: 44, boxShadow: '0 34px 90px rgba(0,0,0,0.34)' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 18, marginBottom: 28 }}>
          <Img src={staticFile('founder_avatar.jpg')} style={{ width: 76, height: 76, borderRadius: '50%', objectFit: 'cover', border: `4px solid ${acc2}` }} />
          <div>
            <div style={{ fontSize: 32, fontWeight: 900 }}>{props.brandName} <span style={{ color: acc1 }}>✓</span></div>
            <div style={{ fontSize: 22, opacity: 0.72, fontWeight: 700 }}>Auto-DM Instant Setup Link</div>
          </div>
        </div>
        <div style={{ background: isDark ? '#1e293b' : '#f1f5f9', border: `4px solid ${acc1}`, borderRadius: 999, padding: '24px 36px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 26 }}>
          <span style={{ fontSize: 46, fontWeight: 900, color: acc1 }}>{typed}|</span>
          <span style={{ background: acc1, color: '#fff', padding: '14px 38px', borderRadius: 999, fontSize: 30, fontWeight: 900, transform: `scale(${clickScale})` }}>Post</span>
        </div>
        <div style={{ background: acc2, color: '#fff', borderRadius: 26, padding: '28px 32px', fontSize: 30, fontWeight: 900, transform: `scale(${dmSpr})`, opacity: dmSpr }}>
          ✓ Link Sent to Your DM! Check Inbox Now 🚀
        </div>
      </div>
      {/* Animated SVG Mouse Cursor */}
      <svg width="64" height="64" viewBox="0 0 48 48" style={{ position: 'absolute', left: curX, top: curY, transform: `scale(${clickScale})`, filter: 'drop-shadow(0 8px 14px rgba(0,0,0,0.35))', opacity: p > 0.2 ? 1 : 0 }}>
        <path d="M8 4 L38 22 L24 26 L31 40 L25 43 L18 29 L8 37 Z" fill="#ffffff" stroke="#0f172a" strokeWidth="4" strokeLinejoin="round" />
      </svg>
    </div>
  );
};

export const SharedBrandOutro: React.FC<{
  props: ReelProps;
  t: number;
  sceneFrame: number;
  fps: number;
  acc1: string;
  acc2: string;
  isDark: boolean;
}> = ({ props, t, sceneFrame, fps, acc1, acc2, isDark }) => {
  const spr = spring({ frame: sceneFrame, fps, config: { damping: 12, stiffness: 170 } });
  return (
    <div style={{ width: 960, transform: `scale(${0.8 + 0.2 * spr}) translateY(${Math.sin(t * 2.4) * 8}px)` }}>
      <div style={{ background: isDark ? 'linear-gradient(155deg,#111827,#0b1120)' : '#ffffff', color: isDark ? '#fff' : '#0f172a', border: `5px solid ${acc1}`, borderRadius: 44, padding: '54px 44px', textAlign: 'center', boxShadow: '0 38px 100px rgba(0,0,0,0.42)' }}>
        <Img src={staticFile('founder_avatar.jpg')} style={{ width: 176, height: 176, borderRadius: '50%', objectFit: 'cover', border: `6px solid ${acc2}`, marginBottom: 18, boxShadow: '0 16px 40px rgba(16,185,129,0.4)' }} />
        <div style={{ display: 'inline-block', background: '#ff4d2e', color: '#fff', padding: '10px 28px', borderRadius: 14, fontSize: 26, fontWeight: 900, transform: 'rotate(-2deg)', marginBottom: 14 }}>YOUR BUSINESS GROWTH PARTNER</div>
        <div style={{ fontSize: 80, fontWeight: 900, lineHeight: 1.05 }}>{props.brandName}</div>
        <div style={{ fontSize: 26, opacity: 0.78, fontWeight: 800, margin: '12px 0 24px' }}>Websites • WhatsApp Auto • CRM • AI Voice • SEO • Apps</div>
        <div style={{ fontSize: 90, fontWeight: 900, color: acc1, letterSpacing: 2, marginBottom: 30, transform: `scale(${1 + 0.04 * Math.sin(t * 10)})` }}>{props.brandPhone}</div>
        <div style={{ display: 'flex', gap: 22 }}>
          <div style={{ flex: 1, background: '#16a34a', color: '#fff', padding: '26px 20px', borderRadius: 999, fontSize: 34, fontWeight: 900, boxShadow: '0 16px 36px rgba(22,163,74,0.4)' }}>WhatsApp Now</div>
          <div style={{ flex: 1, background: acc1, color: '#fff', padding: '26px 20px', borderRadius: 999, fontSize: 34, fontWeight: 900, boxShadow: '0 16px 36px rgba(37,99,235,0.4)' }}>Call Now</div>
        </div>
      </div>
    </div>
  );
};
