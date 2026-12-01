import React from 'react';
import { spring } from 'remotion';
import { ReelProps, SceneSpec } from '../SadduMasterReel';
import { SharedBrandOutro, SharedCommentCard } from './SharedBlocks';

/** World 3 (Viral Reference #3 — Torn-Paper Blue Blueprint + AI Builder + Live WhatsApp Chat + 5-Step Workflow) */
export const BlueprintWhatsAppWorld: React.FC<{ props: ReelProps; sc: SceneSpec; idx: number; p: number; t: number; sceneFrame: number; fps: number }> = ({ props, sc, idx, p, t, sceneFrame, fps }) => {
  const spr = spring({ frame: sceneFrame, fps, config: { damping: 13, stiffness: 180 } });
  const items = sc.ui_items?.length ? sc.ui_items : ['Instant Reply', 'Auto Catalog', 'Booking & CRM'];
  const tilt = `perspective(1200px) rotateY(${Math.sin(t * 1.8) * 3}deg) translateY(${Math.sin(t * 2.3) * 8}px)`;

  if (idx === props.scenes.length - 1) return <SharedBrandOutro props={props} t={t} sceneFrame={sceneFrame} fps={fps} acc1="#2563eb" acc2="#16a34a" isDark={false} />;
  if (idx === props.scenes.length - 2) return <SharedCommentCard props={props} sc={sc} p={p} sceneFrame={sceneFrame} fps={fps} acc1="#2563eb" acc2="#16a34a" isDark={false} />;

  if (idx === 0) {
    const pct = Math.min(100, Math.round(p * 155));
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ background: '#ffffff', border: '3px solid #cbd5e1', borderRadius: 28, padding: '26px 34px', textAlign: 'center', marginBottom: 24, boxShadow: '0 18px 45px rgba(37,99,235,0.14)' }}>
          <div style={{ fontSize: 62, fontWeight: 900, lineHeight: 1.14 }}>{sc.headline}</div>
        </div>
        <div style={{ background: '#ffffff', border: '4px solid #2563eb', borderRadius: 40, padding: 44, boxShadow: '0 32px 80px rgba(37,99,235,0.22)' }}>
          <div style={{ fontSize: 24, fontWeight: 900, color: '#2563eb', marginBottom: 14 }}>✦ {props.brandName.toUpperCase()} AI BUILDER</div>
          <div style={{ background: '#f1f5f9', border: '2px solid #cbd5e1', borderRadius: 22, padding: '26px 30px', fontSize: 30, fontWeight: 700, color: '#334155', marginBottom: 24 }}>
            "Build {props.topic} for my business 24/7"
          </div>
          <div style={{ background: 'linear-gradient(90deg,#2563eb,#1d4ed8)', color: '#fff', borderRadius: 999, padding: 26, textAlign: 'center', fontSize: 36, fontWeight: 900, boxShadow: '0 16px 38px rgba(37,99,235,0.4)' }}>
            {pct < 98 ? `⚡ Building... ${pct}%` : '✓ Done in 1 Click!'}
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16, marginTop: 26 }}>
            {['🏪 Shops & Cafes', '🏥 Clinics & Salons', '🏢 Real Estate', '🛒 E-Commerce'].map((ind) => (
              <div key={ind} style={{ background: '#eff6ff', border: '2px solid #93c5fd', borderRadius: 20, padding: 20, fontSize: 26, fontWeight: 900, color: '#1d4ed8', textAlign: 'center' }}>{ind}</div>
            ))}
          </div>
        </div>
      </div>
    );
  }

  if (idx === 1 || idx === 2) {
    const m1 = spring({ frame: sceneFrame, fps, config: { damping: 14, stiffness: 190 } });
    const m2 = spring({ frame: Math.max(0, sceneFrame - 24), fps, config: { damping: 14, stiffness: 190 } });
    const m3 = spring({ frame: Math.max(0, sceneFrame - 48), fps, config: { damping: 14, stiffness: 190 } });
    return (
      <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
        <div style={{ fontSize: 62, fontWeight: 900, textAlign: 'center', marginBottom: 24 }}>{sc.headline}</div>
        <div style={{ background: '#ffffff', border: '4px solid #16a34a', borderRadius: 42, padding: 42, boxShadow: '0 32px 80px rgba(15,23,42,0.18)' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '2px solid #e2e8f0', paddingBottom: 18, marginBottom: 24 }}>
            <span style={{ fontSize: 30, fontWeight: 900, color: '#16a34a' }}>● {props.brandName} Live Bot</span>
            <span style={{ background: '#dcfce7', color: '#15803d', padding: '8px 20px', borderRadius: 999, fontSize: 22, fontWeight: 900 }}>⚡ IN 2 SEC</span>
          </div>
          <div style={{ background: '#f1f5f9', borderRadius: '28px 28px 28px 6px', padding: '24px 30px', fontSize: 30, fontWeight: 700, maxWidth: '82%', marginBottom: 20, transform: `scale(${m1})`, opacity: m1 }}>
            "Hi! Price, details aur booking slot bhejenge?"
          </div>
          <div style={{ background: '#2563eb', color: '#fff', borderRadius: '28px 28px 6px 28px', padding: '24px 30px', fontSize: 30, fontWeight: 800, maxWidth: '86%', marginLeft: 'auto', marginBottom: 22, transform: `scale(${m2})`, opacity: m2 }}>
            ⚡ Auto Reply: {items[0]} + Instant Booking Link!
          </div>
          <div style={{ background: '#ecfdf5', border: '3px solid #10b981', borderRadius: 22, padding: '22px 28px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', transform: `scale(${m3})`, opacity: m3 }}>
            <span style={{ fontSize: 28, fontWeight: 900, color: '#065f46' }}>✓ {items[1] || 'Lead Saved to CRM & Team Notified'}</span>
            <span style={{ background: '#10b981', color: '#fff', padding: '8px 18px', borderRadius: 999, fontSize: 20, fontWeight: 900 }}>LIVE</span>
          </div>
        </div>
      </div>
    );
  }

  // Scene 3: 5-Step Workflow Builder (TESTING -> PASSED)
  const steps = ['Understand Client Needs', 'Build Custom AI Workflow', 'Connect WhatsApp & IG', 'Test Every Step Live', '24/7 Automated Sales'];
  return (
    <div style={{ width: 960, transform: `${tilt} scale(${0.86 + 0.14 * spr})` }}>
      <div style={{ fontSize: 62, fontWeight: 900, textAlign: 'center', marginBottom: 22 }}>{sc.headline}</div>
      <div style={{ background: '#ffffff', border: '4px solid #2563eb', borderRadius: 40, padding: 36, boxShadow: '0 30px 80px rgba(37,99,235,0.2)' }}>
        {steps.map((st, k) => {
          const ss = spring({ frame: Math.max(0, sceneFrame - k * 6), fps, config: { damping: 14, stiffness: 200 } });
          return (
            <div key={st} style={{ display: 'flex', alignItems: 'center', gap: 18, background: '#f8fafc', border: '3px solid #2563eb', borderRadius: 22, padding: '20px 26px', marginBottom: 14, transform: `translateX(${(1 - ss) * -40}px)`, opacity: ss }}>
              <div style={{ width: 48, height: 48, borderRadius: '50%', background: '#2563eb', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 24, fontWeight: 900 }}>{k + 1}</div>
              <div style={{ flex: 1, fontSize: 28, fontWeight: 900 }}>{st}</div>
              <div style={{ background: '#16a34a', color: '#fff', padding: '8px 16px', borderRadius: 999, fontSize: 20, fontWeight: 900 }}>✓ PASSED</div>
            </div>
          );
        })}
      </div>
    </div>
  );
};
