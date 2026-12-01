import React from 'react';
import {
  AbsoluteFill,
  Audio,
  Img,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';

export interface IconItem {
  key: string;
  label: string;
  svg: string;
}

export interface SubChunk {
  text: string;
  start_s: number;
  end_s: number;
}

export interface SceneSpec {
  index: number;
  headline: string;
  ui_items: string[];
  icons: IconItem[];
  start_s: number;
  end_s: number;
  chunks: SubChunk[];
}

export interface ReelProps {
  brandName: string;
  brandPhone: string;
  brandHandle: string;
  topic: string;
  service: string;
  ctaKeyword: string;
  styleMode: string;
  accentPrimary: string;
  accentSecondary: string;
  durationInFrames: number;
  scenes: SceneSpec[];
}

const THEMES: Record<string, { bg: string; isDark: boolean; acc1: string; acc2: string; cardBg: string; txt: string }> = {
  google_search_radar: {
    bg: 'radial-gradient(circle at 50% 30%, #16398f 0%, #071333 78%)',
    isDark: true,
    acc1: '#3b82f6',
    acc2: '#10b981',
    cardBg: '#ffffff',
    txt: '#0f172a',
  },
  dark_neon_saas: {
    bg: 'radial-gradient(circle at 50% 25%, #3a0d12 0%, #07090f 72%)',
    isDark: true,
    acc1: '#ff4d4f',
    acc2: '#10b981',
    cardBg: '#0f131f',
    txt: '#ffffff',
  },
  blueprint_whatsapp: {
    bg: 'linear-gradient(160deg, #f3f7ff 0%, #dbeafe 100%)',
    isDark: false,
    acc1: '#2563eb',
    acc2: '#16a34a',
    cardBg: '#ffffff',
    txt: '#0f172a',
  },
  pastel_viral_mesh: {
    bg: 'radial-gradient(at 15% 15%, #fbcfe8 0px, transparent 50%), radial-gradient(at 85% 20%, #bfdbfe 0px, transparent 50%), radial-gradient(at 75% 80%, #a7f3d0 0px, transparent 55%), radial-gradient(at 20% 85%, #ddd6fe 0px, transparent 55%), #f8fafc',
    isDark: false,
    acc1: '#7c3aed',
    acc2: '#10b981',
    cardBg: '#ffffff',
    txt: '#0f172a',
  },
  infinite_canvas: {
    bg: 'radial-gradient(circle at 50% 40%, #111c3a 0%, #070c18 80%)',
    isDark: true,
    acc1: '#38bdf8',
    acc2: '#10b981',
    cardBg: '#111b31',
    txt: '#ffffff',
  },
};

const renderHighlightedText = (text: string) => {
  const parts = text.split(/(\*[^*]+\*)/g);
  return parts.map((part, i) => {
    if (part.startsWith('*') && part.endsWith('*')) {
      return (
        <span
          key={i}
          style={{
            color: '#fff',
            background: '#ff4d2e',
            WebkitTextStroke: '0px transparent',
            textShadow: 'none',
            padding: '2px 18px',
            borderRadius: 16,
            display: 'inline-block',
            boxShadow: '0 8px 22px rgba(255,77,46,0.45)',
          }}
        >
          {part.slice(1, -1)}
        </span>
      );
    }
    return <React.Fragment key={i}>{part}</React.Fragment>;
  });
};

export const SadduMasterReel: React.FC<ReelProps> = (props) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const theme = THEMES[props.styleMode] || THEMES.dark_neon_saas;
  const scenes = props.scenes || [];

  let idx = Math.max(0, scenes.length - 1);
  for (let i = 0; i < scenes.length; i++) {
    if (t >= scenes[i].start_s && t < scenes[i].end_s) {
      idx = i;
      break;
    }
  }
  const sc = scenes[idx] || {
    index: 0,
    headline: props.topic,
    ui_items: ['24/7 AI Automation', 'Zero Missed Leads', '3x Faster Growth'],
    icons: [],
    start_s: 0,
    end_s: 6,
    chunks: [],
  };

  const sceneFrame = Math.max(0, Math.round((t - sc.start_s) * fps));
  const sceneDur = Math.max(0.2, sc.end_s - sc.start_s);
  const p = Math.min(1, Math.max(0, (t - sc.start_s) / sceneDur));

  // Real Remotion spring physics!
  const cardSpring = spring({ frame: sceneFrame, fps, config: { damping: 13, stiffness: 170, mass: 0.75 } });
  const slamSpring = spring({ frame: Math.max(0, sceneFrame - 24), fps, config: { damping: 10, stiffness: 240, mass: 0.6 } });
  const floatY = Math.sin(t * 2.5) * 9;
  const tiltY = Math.sin(t * 1.9) * 3.5;

  // Live ringing call pill animation
  const ringRot = Math.sin(t * 24) * 16;
  const ringPhase = (t * 2.2) % 1;

  // Active subtitle chunk with Remotion spring bounce
  let activeSub = '';
  let chunkStartFrame = frame;
  for (const ch of sc.chunks || []) {
    if (t >= ch.start_s && t <= ch.end_s + 0.08) {
      activeSub = ch.text;
      chunkStartFrame = Math.round(ch.start_s * fps);
      break;
    }
  }
  const subSpring = spring({ frame: Math.max(0, frame - chunkStartFrame), fps, config: { damping: 14, stiffness: 260, mass: 0.5 } });

  // Animated progress bar
  const progressPct = interpolate(frame, [0, durationInFrames], [0, 100], { extrapolateRight: 'clamp' });
  const items = sc.ui_items && sc.ui_items.length ? sc.ui_items : ['Instant Reply', 'Auto CRM', '3x Sales'];

  const isOutro = idx === scenes.length - 1;
  const isEngage = idx === scenes.length - 2;

  return (
    <AbsoluteFill
      style={{
        background: theme.bg,
        color: theme.isDark ? '#ffffff' : '#0f172a',
        fontFamily: "'Noto Sans Devanagari', 'DejaVu Sans', system-ui, sans-serif",
        overflow: 'hidden',
      }}
    >
      <Audio src={staticFile('mix.wav')} />

      {/* Subtle Animated Dot Grid */}
      <AbsoluteFill
        style={{
          backgroundImage: `radial-gradient(${theme.isDark ? 'rgba(255,255,255,0.12)' : 'rgba(15,23,42,0.12)'} 2px, transparent 2px)`,
          backgroundSize: '36px 36px',
          transform: `translate(${Math.sin(t * 0.5) * 14}px, ${Math.cos(t * 0.5) * 14}px)`,
        }}
      />

      {/* Top Progress Bar */}
      <div
        style={{
          position: 'absolute',
          top: 0,
          left: 0,
          height: 10,
          width: `${progressPct}%`,
          background: `linear-gradient(90deg, ${theme.acc1}, #ff4d2e, ${theme.acc2})`,
          zIndex: 95,
        }}
      />

      {/* Top HUD: Founder Avatar (Left) + Animated Ringing Call Pill (Right) — ZERO 01/02/03 tags! */}
      <div
        style={{
          position: 'absolute',
          top: 84,
          left: 44,
          right: 44,
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          zIndex: 70,
        }}
      >
        <div
          style={{
            background: theme.isDark ? 'rgba(15,23,42,0.92)' : '#ffffff',
            color: theme.isDark ? '#ffffff' : '#0f172a',
            border: `2px solid ${theme.isDark ? 'rgba(255,255,255,0.18)' : 'rgba(15,23,42,0.12)'}`,
            padding: '10px 26px 10px 10px',
            borderRadius: 999,
            display: 'flex',
            alignItems: 'center',
            gap: 12,
            boxShadow: '0 14px 36px rgba(0,0,0,0.25)',
          }}
        >
          <Img
            src={staticFile('founder_avatar.jpg')}
            style={{ width: 54, height: 54, borderRadius: '50%', objectFit: 'cover', border: `3px solid ${theme.acc2}` }}
          />
          <div style={{ lineHeight: 1.15 }}>
            <div style={{ fontSize: 24, fontWeight: 900 }}>{props.brandName}</div>
            <div style={{ fontSize: 15, opacity: 0.72, fontWeight: 700 }}>{props.brandHandle}</div>
          </div>
        </div>

        <div
          style={{
            background: '#16a34a',
            color: '#fff',
            border: '2px solid #4ade80',
            padding: '12px 26px',
            borderRadius: 999,
            display: 'flex',
            alignItems: 'center',
            gap: 12,
            boxShadow: '0 14px 36px rgba(22,163,74,0.42)',
          }}
        >
          <span style={{ position: 'relative', display: 'inline-flex', width: 34, height: 34, alignItems: 'center', justifyContent: 'center' }}>
            <span
              style={{
                position: 'absolute',
                inset: -4,
                borderRadius: '50%',
                border: '3px solid #bbf7d0',
                transform: `scale(${0.85 + ringPhase * 0.85})`,
                opacity: 1 - ringPhase,
              }}
            />
            <svg width="26" height="26" viewBox="0 0 24 24" fill="#ffffff" style={{ transform: `rotate(${ringRot}deg)` }}>
              <path d="M6.62 10.79a15.05 15.05 0 006.59 6.59l2.2-2.2a1 1 0 011.01-.24 11.36 11.36 0 003.58.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.58a1 1 0 01-.25 1.01l-2.2 2.2z" />
            </svg>
          </span>
          <span style={{ fontSize: 26, fontWeight: 900, letterSpacing: 1 }}>{props.brandPhone}</span>
        </div>
      </div>

      {/* Main Full-Canvas Stage */}
      <div
        style={{
          position: 'absolute',
          top: 205,
          left: 44,
          right: 44,
          bottom: 325,
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          justifyContent: 'center',
          gap: 26,
          zIndex: 20,
        }}
      >
        {/* Voiceover-Synced Spring-Bouncing Brand SVG Icons */}
        {!isOutro && sc.icons && sc.icons.length > 0 && (
          <div style={{ display: 'flex', justifyContent: 'center', gap: 20 }}>
            {sc.icons.map((ic, k) => {
              const iSpr = spring({ frame: Math.max(0, sceneFrame - k * 5), fps, config: { damping: 12, stiffness: 210 } });
              return (
                <div
                  key={ic.key}
                  style={{
                    display: 'flex',
                    alignItems: 'center',
                    gap: 12,
                    background: 'rgba(15,23,42,0.9)',
                    color: '#fff',
                    border: '3px solid rgba(255,255,255,0.22)',
                    padding: '10px 22px 10px 12px',
                    borderRadius: 24,
                    boxShadow: '0 16px 38px rgba(0,0,0,0.32)',
                    transform: `scale(${iSpr}) translateY(${Math.sin(t * 3 + k) * 6}px)`,
                  }}
                >
                  <div style={{ width: 58, height: 58 }} dangerouslySetInnerHTML={{ __html: ic.svg }} />
                  <span style={{ fontSize: 24, fontWeight: 900 }}>{ic.label}</span>
                </div>
              );
            })}
          </div>
        )}

        {/* Headline */}
        {!isOutro && (
          <div
            style={{
              fontSize: 66,
              fontWeight: 900,
              textAlign: 'center',
              lineHeight: 1.12,
              transform: `scale(${0.88 + 0.12 * cardSpring})`,
            }}
          >
            {sc.headline}
          </div>
        )}

        {/* Scene Body (Full-Canvas Rich UI with Spring Physics) */}
        {isOutro ? (
          <div
            style={{
              width: 960,
              background: theme.cardBg,
              color: theme.txt,
              border: `5px solid ${theme.acc1}`,
              borderRadius: 44,
              padding: '54px 44px',
              textAlign: 'center',
              boxShadow: '0 36px 95px rgba(0,0,0,0.42)',
              transform: `scale(${0.8 + 0.2 * cardSpring}) translateY(${floatY}px)`,
            }}
          >
            <Img
              src={staticFile('founder_avatar.jpg')}
              style={{ width: 176, height: 176, borderRadius: '50%', objectFit: 'cover', border: `6px solid ${theme.acc2}`, marginBottom: 20 }}
            />
            <div style={{ display: 'inline-block', background: '#ff4d2e', color: '#fff', padding: '10px 28px', borderRadius: 14, fontSize: 26, fontWeight: 900, transform: 'rotate(-2deg)', marginBottom: 14 }}>
              YOUR BUSINESS GROWTH PARTNER
            </div>
            <div style={{ fontSize: 80, fontWeight: 900, lineHeight: 1.05 }}>{props.brandName}</div>
            <div style={{ fontSize: 26, opacity: 0.78, fontWeight: 800, margin: '12px 0 24px' }}>
              Websites • WhatsApp Auto • CRM • AI Voice • SEO • Apps
            </div>
            <div style={{ fontSize: 90, fontWeight: 900, color: theme.acc1, letterSpacing: 2, marginBottom: 30, transform: `scale(${1 + 0.04 * Math.sin(t * 10)})` }}>
              {props.brandPhone}
            </div>
            <div style={{ display: 'flex', gap: 22 }}>
              <div style={{ flex: 1, background: '#16a34a', color: '#fff', padding: '26px 20px', borderRadius: 999, fontSize: 34, fontWeight: 900 }}>WhatsApp Now</div>
              <div style={{ flex: 1, background: theme.acc1, color: '#fff', padding: '26px 20px', borderRadius: 999, fontSize: 34, fontWeight: 900 }}>Call Now</div>
            </div>
          </div>
        ) : isEngage ? (
          <div
            style={{
              width: 960,
              background: theme.cardBg,
              color: theme.txt,
              border: `4px solid ${theme.acc1}`,
              borderRadius: 42,
              padding: 46,
              boxShadow: '0 34px 90px rgba(0,0,0,0.34)',
              transform: `perspective(1200px) rotateY(${tiltY}deg) translateY(${floatY}px) scale(${0.86 + 0.14 * cardSpring})`,
            }}
          >
            <div style={{ display: 'flex', alignItems: 'center', gap: 18, marginBottom: 28 }}>
              <Img src={staticFile('founder_avatar.jpg')} style={{ width: 74, height: 74, borderRadius: '50%', objectFit: 'cover', border: `4px solid ${theme.acc2}` }} />
              <div>
                <div style={{ fontSize: 32, fontWeight: 900 }}>{props.brandName} ✓</div>
                <div style={{ fontSize: 22, opacity: 0.7, fontWeight: 700 }}>Instant Demo + Free Audit Link</div>
              </div>
            </div>
            <div style={{ background: theme.isDark ? '#1e293b' : '#f1f5f9', border: `4px solid ${theme.acc1}`, borderRadius: 999, padding: '24px 36px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 26 }}>
              <span style={{ fontSize: 46, fontWeight: 900, color: theme.acc1 }}>
                {props.ctaKeyword.slice(0, Math.ceil(props.ctaKeyword.length * Math.min(1, p * 2.4)))}
              </span>
              <span style={{ background: theme.acc1, color: '#fff', padding: '14px 38px', borderRadius: 999, fontSize: 30, fontWeight: 900 }}>Post</span>
            </div>
            <div
              style={{
                background: theme.acc2,
                color: '#fff',
                borderRadius: 26,
                padding: '28px 32px',
                fontSize: 30,
                fontWeight: 900,
                opacity: interpolate(p, [0.45, 0.65], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }),
                transform: `scale(${0.85 + 0.15 * slamSpring})`,
              }}
            >
              ✓ DM Sent! Check Inbox for {props.brandName} Setup Link 🚀
            </div>
          </div>
        ) : (
          <div
            style={{
              position: 'relative',
              width: 960,
              background: theme.cardBg,
              color: theme.txt,
              border: `4px solid ${idx === 1 ? '#ef4444' : theme.acc1}`,
              borderRadius: 42,
              padding: 46,
              boxShadow: '0 34px 90px rgba(0,0,0,0.34)',
              transform: `perspective(1200px) rotateY(${tiltY}deg) translateY(${floatY}px) scale(${0.86 + 0.14 * cardSpring})`,
            }}
          >
            {idx === 0 && (
              <div style={{ textAlign: 'center', marginBottom: 26 }}>
                <div style={{ fontSize: 128, fontWeight: 900, color: theme.acc1, lineHeight: 1 }}>
                  +{Math.round(300 * Math.min(1, p * 1.6))}%
                </div>
                <div style={{ fontSize: 28, fontWeight: 800, opacity: 0.78, marginTop: 8 }}>{props.topic.toUpperCase()}</div>
              </div>
            )}
            {idx === 3 && (
              <svg width="860" height="230" viewBox="0 0 860 230" style={{ marginBottom: 20 }}>
                <path d="M 30 200 Q 220 185, 430 115 T 830 25" stroke="rgba(148,163,184,0.28)" strokeWidth="12" fill="none" />
                <path
                  d="M 30 200 Q 220 185, 430 115 T 830 25"
                  stroke={theme.acc2}
                  strokeWidth="14"
                  fill="none"
                  strokeLinecap="round"
                  strokeDasharray="860"
                  strokeDashoffset={860 * (1 - Math.min(1, p * 1.5))}
                />
              </svg>
            )}
            {items.slice(0, 3).map((it, k) => {
              const rSpr = spring({ frame: Math.max(0, sceneFrame - k * 8), fps, config: { damping: 14, stiffness: 190 } });
              return (
                <div
                  key={k}
                  style={{
                    display: 'flex',
                    justifyContent: 'space-between',
                    alignItems: 'center',
                    background: theme.isDark ? 'rgba(255,255,255,0.06)' : '#f8fafc',
                    border: `3px solid ${idx === 1 ? '#ef4444' : theme.acc2}`,
                    borderRadius: 24,
                    padding: '26px 32px',
                    marginBottom: 18,
                    transform: `translateX(${(1 - rSpr) * -55}px)`,
                    opacity: rSpr,
                  }}
                >
                  <span style={{ fontSize: 34, fontWeight: 900 }}>{idx === 1 ? '⚠ ' : '⚡ '}{it}</span>
                  <span style={{ background: idx === 1 ? '#ef4444' : theme.acc2, color: '#fff', padding: '10px 22px', borderRadius: 999, fontSize: 22, fontWeight: 900 }}>
                    {idx === 1 ? 'LOSS' : 'AUTO ✓'}
                  </span>
                </div>
              );
            })}
            {idx === 1 && (
              <div
                style={{
                  position: 'absolute',
                  right: 36,
                  top: -26,
                  background: '#dc2626',
                  color: '#fff',
                  border: '6px solid #fff',
                  padding: '12px 36px',
                  borderRadius: 20,
                  fontSize: 40,
                  fontWeight: 900,
                  transform: `rotate(8deg) scale(${slamSpring})`,
                  boxShadow: '0 20px 50px rgba(220,38,38,0.45)',
                }}
              >
                STOP LOSS!
              </div>
            )}
          </div>
        )}
      </div>

      {/* Crisp Outlined Kinetic Subtitles */}
      {activeSub && (
        <div style={{ position: 'absolute', bottom: 135, left: 40, right: 40, textAlign: 'center', zIndex: 85 }}>
          <div
            style={{
              display: 'inline-block',
              maxWidth: 970,
              fontSize: 54,
              fontWeight: 900,
              lineHeight: 1.32,
              color: '#ffffff',
              WebkitTextStroke: '3px #000000',
              paintOrder: 'stroke fill',
              textShadow: '0 6px 0 #000000, 0 12px 28px rgba(0,0,0,0.52)',
              transform: `scale(${0.86 + 0.14 * subSpring})`,
            }}
          >
            {renderHighlightedText(activeSub)}
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};
