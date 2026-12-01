import React from 'react';
import { interpolate, spring } from 'remotion';
import { ReelProps, SceneSpec } from '../SadduMasterReel';
import { SharedBrandOutro, SharedCommentCard } from './SharedBlocks';

export interface ThemePalette {
  bg: string;
  isDark: boolean;
  cardBg: string;
  subCardBg: string;
  text: string;
  muted: string;
  acc1: string;
  acc2: string;
  border: string;
  wipeColors: string[];
}

interface DynamicProps {
  props: ReelProps;
  sc: SceneSpec;
  idx: number;
  p: number;
  t: number;
  sceneFrame: number;
  fps: number;
  theme: ThemePalette;
  headColor?: string;
}

/**
 * DynamicStoryWorld v14:
 * 12 bespoke, script-matched interactive visual modules with continuous micro-animations,
 * 5 rotating kinetic camera transitions, and 8 dynamic light/dark themes so NO two Reels
 * ever look like the same static template!
 */
export const DynamicStoryWorld: React.FC<DynamicProps> = ({ props, sc, idx, p, t, sceneFrame, fps, theme, headColor }) => {
  const spr = spring({ frame: sceneFrame, fps, config: { damping: 12, stiffness: 190 } });
  const slam = spring({ frame: Math.max(0, sceneFrame - 18), fps, config: { damping: 9, stiffness: 260 } });
  const items = sc.ui_items?.length ? sc.ui_items : ['Auto Follow-up', 'Smart Pipeline', '3X Conversions'];
  const mod = sc.visual_module || 'unified_hub_orbit';

  // 5 rotating kinetic scene-entry cuts + subtle continuous camera motion (zero static feel!)
  const camScale = 1 + p * 0.032;
  const floatY = Math.sin(t * 2.6 + idx) * 7;
  let entryTransform = `scale(${(0.84 + 0.16 * spr) * camScale}) translateY(${floatY}px)`;
  const cutType = idx % 5;
  if (cutType === 1) {
    entryTransform = `translateX(${(1 - spr) * 180}px) scale(${camScale}) translateY(${floatY}px)`;
  } else if (cutType === 2) {
    entryTransform = `translateX(${(1 - spr) * -180}px) scale(${camScale}) translateY(${floatY}px)`;
  } else if (cutType === 3) {
    entryTransform = `perspective(1200px) rotateY(${(1 - spr) * 28 + Math.sin(t * 1.8) * 2.5}deg) scale(${camScale})`;
  } else if (cutType === 4) {
    entryTransform = `translateY(${(1 - spr) * 120 + floatY}px) scale(${(0.9 + 0.1 * spr) * camScale})`;
  }

  const cardStyle: React.CSSProperties = {
    background: theme.cardBg,
    border: `3.5px solid ${theme.border}`,
    borderRadius: 42,
    padding: 40,
    boxShadow: theme.isDark ? '0 34px 90px rgba(0,0,0,0.52)' : '0 30px 80px rgba(15,23,42,0.13)',
    position: 'relative',
    overflow: 'hidden',
  };

  const headStyle: React.CSSProperties = {
    fontSize: 60,
    fontWeight: 900,
    textAlign: 'center',
    marginBottom: 22,
    lineHeight: 1.12,
    color: headColor || theme.text,
  };

  if (idx === props.scenes.length - 1 || mod === 'brand_outro_card') {
    return <SharedBrandOutro props={props} t={t} sceneFrame={sceneFrame} fps={fps} acc1={theme.acc1} acc2={theme.acc2} isDark={theme.isDark} />;
  }
  if (mod === 'comment_dm_funnel') {
    return <SharedCommentCard props={props} sc={sc} p={p} sceneFrame={sceneFrame} fps={fps} acc1={theme.acc1} acc2={theme.acc2} isDark={theme.isDark} />;
  }

  // MODULE 1: Missed Leads / Unanswered Alerts Flood
  if (mod === 'missed_leads_inbox') {
    const alerts = [
      { title: items[0] || 'Missed Client Call', sub: '2 hrs ago • No Follow-up', badge: 'LOST' },
      { title: items[1] || 'Unread WhatsApp Lead', sub: '4 hrs ago • Staff Busy', badge: 'COLD' },
      { title: items[2] || 'Sales Team Unmanaged', sub: 'Zero Tracking • Chaos', badge: 'ALERT' },
    ];
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={{ ...cardStyle, borderColor: '#ef4444' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 22 }}>
            <span style={{ fontSize: 30, fontWeight: 900, color: '#ef4444' }}>🔴 Live Lead Leakage Monitor</span>
            <span style={{ background: '#fee2e2', color: '#dc2626', padding: '8px 20px', borderRadius: 999, fontSize: 22, fontWeight: 900 }}>-{Math.round(68 * Math.min(1, p * 1.6))}% SALES</span>
          </div>
          {alerts.map((a, k) => {
            const rs = spring({ frame: Math.max(0, sceneFrame - k * 8), fps, config: { damping: 12, stiffness: 210 } });
            return (
              <div key={k} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: theme.isDark ? '#1f1215' : '#fef2f2', border: '2.5px solid #fca5a5', borderRadius: 24, padding: '22px 26px', marginBottom: 16, transform: `translateX(${(1 - rs) * -70}px) scale(${0.92 + 0.08 * rs})`, opacity: rs }}>
                <div>
                  <div style={{ fontSize: 30, fontWeight: 900, color: theme.isDark ? '#fecaca' : '#991b1b' }}>⚠ {a.title}</div>
                  <div style={{ fontSize: 20, fontWeight: 700, color: theme.muted, marginTop: 4 }}>{a.sub}</div>
                </div>
                <span style={{ background: '#ef4444', color: '#fff', padding: '10px 20px', borderRadius: 14, fontSize: 20, fontWeight: 900 }}>{a.badge}</span>
              </div>
            );
          })}
          <div style={{ position: 'absolute', right: 34, bottom: 26, transform: `rotate(-8deg) scale(${slam})`, opacity: slam, background: '#dc2626', color: '#fff', border: '5px solid #fff', padding: '12px 30px', borderRadius: 20, fontSize: 36, fontWeight: 900, boxShadow: '0 20px 50px rgba(220,38,38,0.45)' }}>
            REVENUE LEAK!
          </div>
        </div>
      </div>
    );
  }

  // MODULE 2: Live Animated 3-Column CRM Kanban Sales Pipeline
  if (mod === 'crm_kanban_pipeline') {
    const moveProg = interpolate(p, [0.15, 0.78], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
    const cols = [
      { name: 'NEW LEADS', color: '#3b82f6', count: 14, cards: [items[0] || 'Hot Inquiry', 'Web Lead #42'] },
      { name: 'FOLLOW-UP', color: '#f59e0b', count: 9, cards: [items[1] || 'WhatsApp Auto', 'Call Scheduled'] },
      { name: 'DEAL WON', color: '#10b981', count: Math.round(6 + 12 * moveProg), cards: [items[2] || 'Auto Closed ✓', '₹85,000 Paid'] },
    ];
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={cardStyle}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 22 }}>
            <span style={{ fontSize: 30, fontWeight: 900, color: theme.acc1 }}>📊 {props.brandName} {props.service} Engine</span>
            <span style={{ background: '#10b981', color: '#fff', padding: '8px 20px', borderRadius: 999, fontSize: 22, fontWeight: 900 }}>LIVE SYNC ●</span>
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3,1fr)', gap: 16 }}>
            {cols.map((col, ci) => (
              <div key={col.name} style={{ background: theme.subCardBg, borderRadius: 24, padding: 18, borderTop: `7px solid ${col.color}` }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 14 }}>
                  <span style={{ fontSize: 19, fontWeight: 900, color: col.color }}>{col.name}</span>
                  <span style={{ background: col.color, color: '#fff', borderRadius: 999, padding: '2px 12px', fontSize: 18, fontWeight: 900 }}>{col.count}</span>
                </div>
                {col.cards.map((c, k) => {
                  const cs = spring({ frame: Math.max(0, sceneFrame - (ci * 6 + k * 5)), fps, config: { damping: 12, stiffness: 210 } });
                  return (
                    <div key={k} style={{ background: theme.cardBg, border: `2px solid ${theme.border}`, borderRadius: 16, padding: '16px 14px', marginBottom: 12, fontSize: 21, fontWeight: 900, color: theme.text, transform: `scale(${cs})`, boxShadow: '0 8px 20px rgba(0,0,0,0.06)' }}>
                      {c}
                    </div>
                  );
                })}
              </div>
            ))}
          </div>
          {/* Flying Deal Card moving across pipeline */}
          <div style={{ marginTop: 18, background: `linear-gradient(90deg, ${theme.acc1}, ${theme.acc2})`, color: '#fff', borderRadius: 20, padding: '16px 24px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: 24, fontWeight: 900 }}>
            <span>🚀 Lead → Auto Follow-up → Deal Closed</span>
            <span>+3X SPEED</span>
          </div>
        </div>
      </div>
    );
  }

  // MODULE 3: Live WhatsApp Auto-Followup Conversation
  if (mod === 'whatsapp_live_chat') {
    const showReply = p > 0.32;
    const showBooked = p > 0.65;
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={{ ...cardStyle, borderColor: '#16a34a', padding: 0 }}>
          <div style={{ background: '#075e54', color: '#fff', padding: '24px 34px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <div>
              <div style={{ fontSize: 30, fontWeight: 900 }}>Saddu AI WhatsApp Agent ✓</div>
              <div style={{ fontSize: 20, color: '#86efac', fontWeight: 700 }}>● Online • Replies in 2 seconds</div>
            </div>
            <span style={{ background: '#22c55e', padding: '8px 18px', borderRadius: 999, fontSize: 20, fontWeight: 900 }}>24/7 AUTO</span>
          </div>
          <div style={{ padding: 34, display: 'flex', flexDirection: 'column', gap: 18, background: theme.isDark ? '#0b141a' : '#efeae2' }}>
            <div style={{ alignSelf: 'flex-start', maxWidth: '80%', background: theme.isDark ? '#202c33' : '#ffffff', color: theme.isDark ? '#fff' : '#0f172a', padding: '20px 26px', borderRadius: '24px 24px 24px 6px', fontSize: 26, fontWeight: 800, boxShadow: '0 8px 20px rgba(0,0,0,0.08)' }}>
              Hi, {items[0] || 'CRM & Automation'} ki details aur pricing chahiye?
            </div>
            {showReply ? (
              <div style={{ alignSelf: 'flex-end', maxWidth: '84%', background: '#dcfce7', color: '#064e3b', padding: '20px 26px', borderRadius: '24px 24px 6px 24px', fontSize: 26, fontWeight: 900, border: '2px solid #86efac', transform: `scale(${spring({ frame: Math.max(0, sceneFrame - 24), fps, config: { damping: 12, stiffness: 220 } })})` }}>
                ⚡ Instant Reply (2s): Namaste! Ye raha live demo + catalog. Kya main aapka free call schedule kar doon?
              </div>
            ) : (
              <div style={{ alignSelf: 'flex-end', background: '#dcfce7', color: '#15803d', padding: '14px 26px', borderRadius: 999, fontSize: 24, fontWeight: 900 }}>
                AI typing...
              </div>
            )}
            {showBooked && (
              <div style={{ alignSelf: 'center', background: '#16a34a', color: '#fff', padding: '16px 32px', borderRadius: 999, fontSize: 26, fontWeight: 900, boxShadow: '0 14px 30px rgba(22,163,74,0.35)' }}>
                ✅ Follow-up + Call Reminder Auto-Saved in CRM!
              </div>
            )}
          </div>
        </div>
      </div>
    );
  }

  // MODULE 4: Unified 360° Business Hub (Customers + Leads + Sales + Team -> 1 Platform)
  if (mod === 'unified_hub_orbit') {
    const nodes = [
      { label: items[0] || 'All Customers', icon: '👥', col: '#2563eb' },
      { label: items[1] || 'Auto Leads', icon: '🎯', col: '#10b981' },
      { label: items[2] || 'Sales Team', icon: '💼', col: '#7c3aed' },
      { label: 'WhatsApp + Calls', icon: '📲', col: '#f97316' },
    ];
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={cardStyle}>
          <div style={{ display: 'flex', justifyContent: 'center', marginBottom: 26 }}>
            <div style={{ background: `linear-gradient(135deg, ${theme.acc1}, ${theme.acc2})`, color: '#fff', padding: '24px 48px', borderRadius: 32, textAlign: 'center', boxShadow: '0 22px 50px rgba(37,99,235,0.35)', transform: `scale(${0.95 + Math.sin(t * 4) * 0.04})` }}>
              <div style={{ fontSize: 22, fontWeight: 800, opacity: 0.9 }}>ALL-IN-ONE PLATFORM</div>
              <div style={{ fontSize: 40, fontWeight: 900, marginTop: 4 }}>{props.brandName} {props.service}</div>
            </div>
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2,1fr)', gap: 18 }}>
            {nodes.map((n, k) => {
              const ns = spring({ frame: Math.max(0, sceneFrame - k * 6), fps, config: { damping: 12, stiffness: 200 } });
              return (
                <div key={k} style={{ background: theme.subCardBg, border: `3px solid ${n.col}`, borderRadius: 26, padding: '24px 22px', display: 'flex', alignItems: 'center', gap: 16, transform: `scale(${ns})` }}>
                  <div style={{ width: 64, height: 64, borderRadius: 20, background: n.col, color: '#fff', fontSize: 32, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>{n.icon}</div>
                  <div>
                    <div style={{ fontSize: 26, fontWeight: 900, color: theme.text }}>{n.label}</div>
                    <div style={{ fontSize: 19, fontWeight: 800, color: '#10b981', marginTop: 4 }}>● Synced Live</div>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    );
  }

  // MODULE 5: Call Reminder & Smart Team Task Manager
  if (mod === 'call_reminder_board') {
    const tasks = [
      { t: items[0] || 'Auto Call Reminder • 11:00 AM', who: 'Sales Team', done: p > 0.2 },
      { t: items[1] || 'WhatsApp Follow-up Sent', who: 'AI Bot', done: p > 0.45 },
      { t: items[2] || 'Hot Lead Assigned & Tracked', who: 'Smart CRM', done: p > 0.7 },
    ];
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={cardStyle}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 22 }}>
            <span style={{ fontSize: 30, fontWeight: 900, color: theme.acc1 }}>🔔 Smart Tasks & Call Reminders</span>
            <span style={{ background: theme.acc2, color: '#fff', padding: '8px 20px', borderRadius: 999, fontSize: 22, fontWeight: 900 }}>TEAM ON AUTOPILOT</span>
          </div>
          {tasks.map((tk, k) => {
            const rs = spring({ frame: Math.max(0, sceneFrame - k * 8), fps, config: { damping: 13, stiffness: 200 } });
            return (
              <div key={k} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: tk.done ? (theme.isDark ? '#0b261c' : '#ecfdf5') : theme.subCardBg, border: `2.5px solid ${tk.done ? '#10b981' : theme.border}`, borderRadius: 24, padding: '24px 28px', marginBottom: 16, transform: `translateY(${(1 - rs) * 40}px)`, opacity: rs }}>
                <div>
                  <div style={{ fontSize: 29, fontWeight: 900, color: theme.text }}>{tk.t}</div>
                  <div style={{ fontSize: 20, fontWeight: 700, color: theme.muted, marginTop: 4 }}>Assigned: {tk.who}</div>
                </div>
                <div style={{ width: 52, height: 52, borderRadius: '50%', background: tk.done ? '#10b981' : '#cbd5e1', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 28, fontWeight: 900 }}>
                  {tk.done ? '✓' : '…'}
                </div>
              </div>
            );
          })}
        </div>
      </div>
    );
  }

  // MODULE 6: Before vs After Split Comparison
  if (mod === 'before_after_battle') {
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 22 }}>
          <div style={{ background: theme.isDark ? '#1e1014' : '#fef2f2', border: '3.5px solid #ef4444', borderRadius: 36, padding: 34 }}>
            <div style={{ fontSize: 30, fontWeight: 900, color: '#ef4444', marginBottom: 22 }}>❌ OLD MANUAL WAY</div>
            {['Missed Leads Daily', 'Forgotten Follow-ups', 'Excel & Staff Chaos'].map((x, k) => (
              <div key={k} style={{ background: theme.isDark ? '#2a151a' : '#ffffff', borderRadius: 18, padding: '18px 20px', marginBottom: 14, fontSize: 24, fontWeight: 800, color: theme.isDark ? '#fecaca' : '#991b1b' }}>✕ {x}</div>
            ))}
          </div>
          <div style={{ background: theme.isDark ? '#0a251c' : '#ecfdf5', border: '3.5px solid #10b981', borderRadius: 36, padding: 34, transform: `scale(${0.92 + 0.08 * slam})`, boxShadow: '0 24px 60px rgba(16,185,129,0.28)' }}>
            <div style={{ fontSize: 30, fontWeight: 900, color: '#10b981', marginBottom: 22 }}>✅ SADDU.COM AI</div>
            {items.slice(0, 3).map((x, k) => (
              <div key={k} style={{ background: theme.isDark ? '#113327' : '#ffffff', borderRadius: 18, padding: '18px 20px', marginBottom: 14, fontSize: 24, fontWeight: 900, color: theme.isDark ? '#bbf7d0' : '#065f46' }}>✓ {x}</div>
            ))}
          </div>
        </div>
      </div>
    );
  }

  // MODULE 7: Google Search NOT FOUND -> #1 Ranked Flip
  if (mod === 'google_search_flip') {
    const ranked = p > 0.5;
    const qText = `Best ${props.service} near me`;
    const typed = qText.slice(0, Math.max(4, Math.floor(qText.length * Math.min(1, p * 2.2))));
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={cardStyle}>
          <div style={{ background: theme.subCardBg, border: `3px solid ${theme.border}`, borderRadius: 999, padding: '20px 30px', fontSize: 30, fontWeight: 800, color: theme.text, marginBottom: 26, display: 'flex', alignItems: 'center', gap: 14 }}>
            <span>🔍</span><span>{typed}</span><span style={{ color: theme.acc1 }}>|</span>
          </div>
          <div style={{ background: ranked ? (theme.isDark ? '#0b261c' : '#ecfdf5') : (theme.isDark ? '#241215' : '#fef2f2'), border: `4px solid ${ranked ? '#10b981' : '#ef4444'}`, borderRadius: 30, padding: 34, textAlign: 'center' }}>
            <div style={{ fontSize: 24, fontWeight: 900, color: ranked ? '#10b981' : '#ef4444', letterSpacing: 2 }}>
              {ranked ? '🏆 GOOGLE & AI SEARCH #1' : '⚠️ CURRENT VISIBILITY'}
            </div>
            <div style={{ fontSize: 56, fontWeight: 900, color: theme.text, margin: '12px 0' }}>
              {ranked ? `${props.brandName} Client #1 ✓` : 'YOUR BUSINESS: NOT FOUND'}
            </div>
            <div style={{ fontSize: 25, fontWeight: 800, color: theme.muted }}>
              {ranked ? 'Direct Google Calls + Website Leads Daily!' : 'Customers are calling your top competitor instead'}
            </div>
          </div>
        </div>
      </div>
    );
  }

  // MODULE 8: Live AI Voice Call Agent Waveform
  if (mod === 'ai_voice_call') {
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={{ ...cardStyle, borderColor: theme.acc2, textAlign: 'center' }}>
          <div style={{ display: 'inline-block', background: '#10b981', color: '#fff', padding: '10px 26px', borderRadius: 999, fontSize: 24, fontWeight: 900, marginBottom: 20 }}>
            📞 AI VOICE AGENT • LIVE CALL (00:{String(Math.floor(p * 18) + 2).padStart(2, '0')})
          </div>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, height: 120, marginBottom: 26 }}>
            {Array.from({ length: 24 }).map((_, i) => (
              <div key={i} style={{ width: 16, borderRadius: 10, background: i % 2 === 0 ? theme.acc1 : theme.acc2, height: `${24 + Math.abs(Math.sin(t * 9 + i * 0.55)) * 88}px` }} />
            ))}
          </div>
          <div style={{ display: 'flex', gap: 16 }}>
            {items.slice(0, 3).map((it, k) => (
              <div key={k} style={{ flex: 1, background: theme.subCardBg, border: `2px solid ${theme.acc2}`, borderRadius: 20, padding: '20px 14px', fontSize: 23, fontWeight: 900, color: theme.text }}>✓ {it}</div>
            ))}
          </div>
        </div>
      </div>
    );
  }

  // MODULE 9: Cost Slash Invoice Stamp
  if (mod === 'cost_slash_invoice') {
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={{ ...cardStyle, borderColor: '#ef4444' }}>
          {[
            { l: 'Manual Staff & Receptionist', v: 'Rs. 45,000 / mo' },
            { l: 'Wasted Ads & Missed Follow-ups', v: 'Rs. 30,000 / mo' },
          ].map((row, k) => (
            <div key={k} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: theme.isDark ? '#1f1215' : '#fef2f2', border: '2px solid #fca5a5', borderRadius: 22, padding: '24px 28px', marginBottom: 16, fontFamily: "'Noto Sans','DejaVu Sans',sans-serif" }}>
              <span style={{ fontSize: 27, fontWeight: 900, color: theme.text }}>{row.l}</span>
              <span style={{ fontSize: 30, fontWeight: 900, color: '#ef4444', textDecoration: p > 0.45 ? 'line-through' : 'none' }}>{row.v}</span>
            </div>
          ))}
          <div style={{ background: '#10b981', color: '#fff', borderRadius: 26, padding: '26px 32px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', transform: `scale(${0.9 + 0.1 * slam})` }}>
            <span style={{ fontSize: 30, fontWeight: 900 }}>⚡ {props.brandName} 24/7 AI System</span>
            <span style={{ fontSize: 32, fontWeight: 900 }}>SAVE 70%+ ✓</span>
          </div>
        </div>
      </div>
    );
  }

  // MODULE 12: Custom Android & iOS Mobile App Storefront + Direct Order & Push Notification
  if (mod === 'mobile_app_storefront') {
    const pushPop = spring({ frame: Math.max(0, sceneFrame - 14), fps, config: { damping: 11, stiffness: 220 } });
    const orderPop = spring({ frame: Math.max(0, sceneFrame - 24), fps, config: { damping: 12, stiffness: 210 } });
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={{ ...cardStyle, borderColor: theme.acc1 }}>
          <div style={{ display: 'flex', gap: 24, alignItems: 'center' }}>
            {/* Animated Smartphone App Frame */}
            <div style={{ width: 340, background: '#0f172a', borderRadius: 42, padding: 14, boxShadow: '0 24px 50px rgba(15,23,42,0.28)', flexShrink: 0 }}>
              <div style={{ background: '#ffffff', borderRadius: 30, padding: '22px 18px', color: '#0f172a' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 14 }}>
                  <span style={{ fontSize: 18, fontWeight: 900, color: theme.acc1 }}>📱 YOUR BRAND APP</span>
                  <span style={{ background: '#dcfce7', color: '#15803d', padding: '4px 10px', borderRadius: 999, fontSize: 14, fontWeight: 900 }}>iOS &amp; Android</span>
                </div>
                <div style={{ background: `linear-gradient(135deg, ${theme.acc1}, ${theme.acc2})`, color: '#fff', borderRadius: 18, padding: 16, marginBottom: 12, transform: `scale(${pushPop})` }}>
                  <div style={{ fontSize: 14, fontWeight: 800, opacity: 0.9 }}>🔔 PUSH NOTIFICATION</div>
                  <div style={{ fontSize: 19, fontWeight: 900, marginTop: 4 }}>20% Repeat Buyer Offer!</div>
                </div>
                <div style={{ background: '#f8fafc', border: '2px solid #e2e8f0', borderRadius: 16, padding: 14, marginBottom: 12 }}>
                  <div style={{ fontSize: 16, fontWeight: 900 }}>Direct In-App Checkout</div>
                  <div style={{ fontSize: 14, color: '#10b981', fontWeight: 800, marginTop: 2 }}>0% Marketplace Commission ✓</div>
                </div>
                <div style={{ background: '#16a34a', color: '#fff', borderRadius: 14, padding: '12px 10px', textAlign: 'center', fontSize: 18, fontWeight: 900, transform: `scale(${orderPop})` }}>
                  Order Placed Direct ✓
                </div>
              </div>
            </div>
            {/* Right-side App Growth Features */}
            <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 16 }}>
              {items.slice(0, 3).map((it, k) => {
                const rs = spring({ frame: Math.max(0, sceneFrame - k * 7), fps, config: { damping: 12, stiffness: 200 } });
                return (
                  <div key={k} style={{ background: theme.subCardBg, border: `2.5px solid ${theme.border}`, borderRadius: 22, padding: '20px 22px', transform: `translateX(${(1 - rs) * 40}px)`, opacity: rs }}>
                    <div style={{ fontSize: 26, fontWeight: 900, color: theme.text }}>🚀 {it}</div>
                    <div style={{ fontSize: 18, fontWeight: 700, color: '#10b981', marginTop: 4 }}>● 100% Customer Data &amp; Margin Yours</div>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      </div>
    );
  }

  // MODULE 10 (Tech Sakha Style): A + B = C Transformation Equation Card
  if (mod === 'equation_cards') {
    const stepA = spring({ frame: Math.max(0, sceneFrame - 4), fps, config: { damping: 12, stiffness: 210 } });
    const stepB = spring({ frame: Math.max(0, sceneFrame - 12), fps, config: { damping: 12, stiffness: 210 } });
    const stepC = spring({ frame: Math.max(0, sceneFrame - 20), fps, config: { damping: 10, stiffness: 240 } });
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={cardStyle}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 12, marginBottom: 26 }}>
            <div style={{ flex: 1, background: theme.subCardBg, border: `3px solid ${theme.acc1}`, borderRadius: 26, padding: '26px 14px', textAlign: 'center', transform: `scale(${stepA})` }}>
              <div style={{ fontSize: 38 }}>🤖</div>
              <div style={{ fontSize: 23, fontWeight: 900, color: theme.text, marginTop: 8 }}>{items[0] || 'WhatsApp AI'}</div>
            </div>
            <div style={{ fontSize: 44, fontWeight: 900, color: theme.acc1 }}>+</div>
            <div style={{ flex: 1, background: theme.subCardBg, border: `3px solid ${theme.acc2}`, borderRadius: 26, padding: '26px 14px', textAlign: 'center', transform: `scale(${stepB})` }}>
              <div style={{ fontSize: 38 }}>📊</div>
              <div style={{ fontSize: 23, fontWeight: 900, color: theme.text, marginTop: 8 }}>{items[1] || 'Smart CRM'}</div>
            </div>
            <div style={{ fontSize: 44, fontWeight: 900, color: '#10b981' }}>=</div>
            <div style={{ flex: 1.15, background: `linear-gradient(135deg, ${theme.acc1}, ${theme.acc2})`, color: '#fff', borderRadius: 26, padding: '26px 14px', textAlign: 'center', transform: `scale(${stepC})`, boxShadow: '0 20px 44px rgba(16,185,129,0.32)' }}>
              <div style={{ fontSize: 38 }}>🚀</div>
              <div style={{ fontSize: 24, fontWeight: 900, marginTop: 8 }}>{items[2] || '3X Sales!'}</div>
            </div>
          </div>
          <div style={{ background: theme.isDark ? '#0b261c' : '#ecfdf5', border: '2.5px solid #10b981', borderRadius: 22, padding: '20px 26px', textAlign: 'center', fontSize: 26, fontWeight: 900, color: theme.isDark ? '#bbf7d0' : '#065f46' }}>
            ✓ Sab Kaam Autopilot Par — Zero Manual Follow-up!
          </div>
        </div>
      </div>
    );
  }

  // MODULE 11 (Tech Sakha Style): 3-Node Animated Process Flow with Moving Cursor
  if (mod === 'process_flow_nodes') {
    const nodes = [
      { n: '01', label: items[0] || 'Inquiry Captured', sub: 'IndiaMART / WhatsApp / Web' },
      { n: '02', label: items[1] || '2-Sec AI Reply', sub: 'Catalog + Quotation Sent' },
      { n: '03', label: items[2] || 'CRM Deal Closed', sub: 'Auto Reminder + Team Sync' },
    ];
    const cursorX = interpolate(p, [0.1, 0.9], [140, 740], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
    return (
      <div style={{ width: 960, transform: entryTransform }}>
        <div style={headStyle}>{sc.headline}</div>
        <div style={cardStyle}>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3,1fr)', gap: 18, position: 'relative', marginBottom: 24 }}>
            {nodes.map((nd, k) => {
              const active = p >= k * 0.28;
              const ns = spring({ frame: Math.max(0, sceneFrame - k * 8), fps, config: { damping: 12, stiffness: 200 } });
              return (
                <div key={nd.n} style={{ background: active ? (theme.isDark ? '#142640' : '#eff6ff') : theme.subCardBg, border: `3px solid ${active ? theme.acc1 : theme.border}`, borderRadius: 26, padding: '26px 18px', textAlign: 'center', transform: `scale(${ns})` }}>
                  <div style={{ display: 'inline-block', background: active ? theme.acc1 : '#94a3b8', color: '#fff', borderRadius: 999, padding: '6px 18px', fontSize: 20, fontWeight: 900, marginBottom: 12 }}>STEP {nd.n}</div>
                  <div style={{ fontSize: 25, fontWeight: 900, color: theme.text, lineHeight: 1.2 }}>{nd.label}</div>
                  <div style={{ fontSize: 18, fontWeight: 700, color: theme.muted, marginTop: 8 }}>{nd.sub}</div>
                </div>
              );
            })}
            {/* Animated Cursor gliding across steps */}
            <div style={{ position: 'absolute', left: cursorX, bottom: -14, fontSize: 40, filter: 'drop-shadow(0 6px 12px rgba(0,0,0,0.25))', pointerEvents: 'none' }}>👆</div>
          </div>
          <div style={{ height: 12, background: theme.subCardBg, borderRadius: 999, overflow: 'hidden' }}>
            <div style={{ height: '100%', width: `${Math.min(100, Math.round(p * 120))}%`, background: `linear-gradient(90deg, ${theme.acc1}, ${theme.acc2})`, borderRadius: 999 }} />
          </div>
        </div>
      </div>
    );
  }

  // DEFAULT MODULE 10: Revenue Surge Laser Scanner + Upward Growth Chart
  const laserX = interpolate(p, [0, 1], [30, 830]);
  return (
    <div style={{ width: 960, transform: entryTransform }}>
      <div style={headStyle}>{sc.headline}</div>
      <div style={cardStyle}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 }}>
          <span style={{ fontSize: 30, fontWeight: 900, color: theme.acc1 }}>📈 Live Business Growth Engine</span>
          <span style={{ background: '#10b981', color: '#fff', padding: '8px 22px', borderRadius: 999, fontSize: 24, fontWeight: 900 }}>+{Math.round(300 * Math.min(1, p * 1.4))}% ROI</span>
        </div>
        <svg width="860" height="210" viewBox="0 0 860 210">
          <path d="M 20 185 Q 240 165, 440 95 T 840 20" stroke={theme.border} strokeWidth="12" fill="none" />
          <path d="M 20 185 Q 240 165, 440 95 T 840 20" stroke={theme.acc1} strokeWidth="14" fill="none" strokeLinecap="round" strokeDasharray="860" strokeDashoffset={860 * (1 - Math.min(1, p * 1.4))} />
        </svg>
        <div style={{ display: 'flex', gap: 14, marginTop: 18 }}>
          {items.slice(0, 3).map((it, k) => (
            <div key={k} style={{ flex: 1, background: theme.subCardBg, border: `2px solid ${theme.acc2}`, borderRadius: 20, padding: '18px 12px', textAlign: 'center', fontSize: 23, fontWeight: 900, color: theme.text }}>✓ {it}</div>
          ))}
        </div>
        <div style={{ position: 'absolute', top: 0, bottom: 0, left: laserX, width: 6, background: '#ef4444', boxShadow: '0 0 22px #ef4444' }} />
      </div>
    </div>
  );
};
