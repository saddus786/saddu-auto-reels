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
import { PastelViralWorld } from './worlds/PastelViralWorld';
import { DarkNeonWorld } from './worlds/DarkNeonWorld';
import { BlueprintWhatsAppWorld } from './worlds/BlueprintWhatsAppWorld';
import { GoogleAndIsometricWorld } from './worlds/GoogleAndIsometricWorld';
import { DynamicStoryWorld, ThemePalette } from './worlds/DynamicStoryWorld';
import { WorkflowRadarWorld } from './worlds/WorkflowRadarWorld';
import { EditorialGrid3DWorld } from './worlds/EditorialGrid3DWorld';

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
  visual_module?: string;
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
  themeId?: string;
  accentPrimary: string;
  accentSecondary: string;
  durationInFrames: number;
  scenes: SceneSpec[];
}


const DYNAMIC_THEMES: Record<string, ThemePalette> = {
  pearl_royal_blue: {
    bg: 'radial-gradient(at 15% 15%, #dbeafe 0px, transparent 52%), radial-gradient(at 85% 80%, #e0e7ff 0px, transparent 55%), #ffffff',
    isDark: false, cardBg: '#ffffff', subCardBg: '#f8fafc', text: '#0f172a', muted: '#475569',
    acc1: '#2563eb', acc2: '#10b981', border: '#bfdbfe', wipeColors: ['#2563eb', '#10b981', '#1d4ed8', '#0ea5e9', '#2563eb'],
  },
  mint_saas_light: {
    bg: 'radial-gradient(at 20% 20%, #d1fae5 0px, transparent 52%), radial-gradient(at 85% 75%, #e0f2fe 0px, transparent 55%), #ffffff',
    isDark: false, cardBg: '#ffffff', subCardBg: '#f0fdf4', text: '#064e3b', muted: '#475569',
    acc1: '#059669', acc2: '#0284c7', border: '#a7f3d0', wipeColors: ['#059669', '#0284c7', '#10b981', '#0ea5e9', '#059669'],
  },
  lavender_creator: {
    bg: 'radial-gradient(at 15% 15%, #f3e8ff 0px, transparent 52%), radial-gradient(at 85% 80%, #fce7f3 0px, transparent 55%), #ffffff',
    isDark: false, cardBg: '#ffffff', subCardBg: '#faf5ff', text: '#1e1b4b', muted: '#64748b',
    acc1: '#7c3aed', acc2: '#ec4899', border: '#ddd6fe', wipeColors: ['#7c3aed', '#ec4899', '#2563eb', '#10b981', '#7c3aed'],
  },
  warm_editorial_sand: {
    bg: 'radial-gradient(at 20% 15%, #ffedd5 0px, transparent 52%), radial-gradient(at 80% 85%, #fef3c7 0px, transparent 55%), #fffbeb',
    isDark: false, cardBg: '#ffffff', subCardBg: '#fff7ed', text: '#1c1917', muted: '#57534e',
    acc1: '#ea580c', acc2: '#0d9488', border: '#fed7aa', wipeColors: ['#ea580c', '#0d9488', '#f59e0b', '#16a34a', '#ea580c'],
  },
  sky_blueprint_clean: {
    bg: 'linear-gradient(155deg, #f8fbff 0%, #e0f2fe 55%, #ede9fe 100%)',
    isDark: false, cardBg: '#ffffff', subCardBg: '#f0f9ff', text: '#0c4a6e', muted: '#475569',
    acc1: '#0284c7', acc2: '#16a34a', border: '#bae6fd', wipeColors: ['#0284c7', '#16a34a', '#2563eb', '#7c3aed', '#0284c7'],
  },
  rose_pastel_studio: {
    bg: 'radial-gradient(at 15% 20%, #ffe4e6 0px, transparent 52%), radial-gradient(at 85% 80%, #e0e7ff 0px, transparent 55%), #ffffff',
    isDark: false, cardBg: '#ffffff', subCardBg: '#fff1f2', text: '#0f172a', muted: '#475569',
    acc1: '#e11d48', acc2: '#4f46e5', border: '#fecdd3', wipeColors: ['#e11d48', '#4f46e5', '#10b981', '#f97316', '#e11d48'],
  },
  midnight_electric_cyan: {
    bg: 'radial-gradient(circle at 50% 25%, #0f2942 0%, #050a14 75%)',
    isDark: true, cardBg: '#0c1524', subCardBg: '#132035', text: '#ffffff', muted: '#94a3b8',
    acc1: '#06b6d4', acc2: '#10b981', border: '#1e3a5f', wipeColors: ['#06b6d4', '#10b981', '#3b82f6', '#06b6d4', '#0f172a'],
  },
  indigo_gold_luxury: {
    bg: 'radial-gradient(circle at 50% 25%, #1e1b4b 0%, #090817 75%)',
    isDark: true, cardBg: '#13112c', subCardBg: '#1d1a42', text: '#ffffff', muted: '#cbd5e1',
    acc1: '#f59e0b', acc2: '#10b981', border: '#3730a3', wipeColors: ['#f59e0b', '#7c3aed', '#10b981', '#f59e0b', '#1e1b4b'],
  },
};

const WORLD_BG: Record<string, { bg: string; isDark: boolean; acc1: string; acc2: string; wipeColors: string[] }> = {
  pastel_viral_mesh: {
    bg: 'radial-gradient(at 15% 15%, #fbcfe8 0px, transparent 50%), radial-gradient(at 85% 20%, #bfdbfe 0px, transparent 50%), radial-gradient(at 75% 80%, #a7f3d0 0px, transparent 55%), radial-gradient(at 20% 85%, #ddd6fe 0px, transparent 55%), #f8fafc',
    isDark: false,
    acc1: '#7c3aed',
    acc2: '#10b981',
    wipeColors: ['#2563eb', '#7c3aed', '#10b981', '#ec4899', '#2563eb'],
  },
  dark_neon_saas: {
    bg: 'radial-gradient(circle at 50% 25%, #3a0d12 0%, #07090f 72%)',
    isDark: true,
    acc1: '#ff4d4f',
    acc2: '#10b981',
    wipeColors: ['#ff4d4f', '#dc2626', '#10b981', '#ff4d4f', '#111827'],
  },
  blueprint_whatsapp: {
    bg: 'linear-gradient(160deg, #f3f7ff 0%, #dbeafe 100%)',
    isDark: false,
    acc1: '#2563eb',
    acc2: '#16a34a',
    wipeColors: ['#1d4ed8', '#16a34a', '#2563eb', '#0f296b', '#1d4ed8'],
  },
  google_search_radar: {
    bg: 'radial-gradient(circle at 50% 30%, #16398f 0%, #071333 78%)',
    isDark: true,
    acc1: '#3b82f6',
    acc2: '#10b981',
    wipeColors: ['#2563eb', '#ef4444', '#10b981', '#1d4ed8', '#2563eb'],
  },
  editorial_grid_3d: {
    bg: 'radial-gradient(at 20% 20%, #dbeafe 0px, transparent 52%), radial-gradient(at 80% 80%, #e0e7ff 0px, transparent 55%), #f8fafc',
    isDark: false,
    acc1: '#2563eb',
    acc2: '#10b981',
    wipeColors: ['#2563eb', '#0f172a', '#10b981', '#2563eb', '#f97316'],
  },
  workflow_radar_matrix: {
    bg: 'radial-gradient(at 15% 15%, #e0f2fe 0px, transparent 52%), radial-gradient(at 85% 80%, #fce7f3 0px, transparent 55%), #f8fafc',
    isDark: false,
    acc1: '#2563eb',
    acc2: '#10b981',
    wipeColors: ['#2563eb', '#10b981', '#0f172a', '#7c3aed', '#2563eb'],
  },
  isometric_invoice: {
    bg: 'radial-gradient(circle at 50% 30%, #172554 0%, #060b1d 80%)',
    isDark: true,
    acc1: '#3b82f6',
    acc2: '#10b981',
    wipeColors: ['#1d4ed8', '#dc2626', '#2563eb', '#10b981', '#1d4ed8'],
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
  const dynTheme = DYNAMIC_THEMES[props.themeId || 'pearl_royal_blue'] || DYNAMIC_THEMES.pearl_royal_blue;
  const world = props.styleMode === 'dynamic_storyboard' ? dynTheme : (WORLD_BG[props.styleMode] || dynTheme);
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
  const timeLeft = Math.max(0, sc.end_s - t);
  const exitAlpha = idx < scenes.length - 1 ? interpolate(timeLeft, [0, 0.16], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) : 1;
  const exitRise = idx < scenes.length - 1 ? interpolate(timeLeft, [0, 0.16], [-22, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) : 0;
  const sceneDur = Math.max(0.2, sc.end_s - sc.start_s);
  const p = Math.min(1, Math.max(0, (t - sc.start_s) / sceneDur));

  // Snappy 8-frame Color Wipe Transition between scenes (Viral Reference #1 signature!)
  const showWipe = idx > 0 && sceneFrame < 8;
  const wipeScale = showWipe ? interpolate(sceneFrame, [0, 3, 7], [0, 1.05, 0], { extrapolateRight: 'clamp' }) : 0;
  const wipeColor = world.wipeColors[idx % world.wipeColors.length];

  const ringRot = Math.sin(t * 24) * 16;
  const ringPhase = (t * 2.2) % 1;
  const progressPct = interpolate(frame, [0, durationInFrames], [0, 100], { extrapolateRight: 'clamp' });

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
  const isOutro = idx === scenes.length - 1;

  const renderWorldBody = () => {
    // For fast-cut middle beats (idx >= 3 and before Comment/Outro), always use script-matched DynamicStoryWorld so NO card ever repeats!
    const useDynamicMid = idx >= 3 && idx < scenes.length - 2;
    if (props.styleMode === 'dynamic_storyboard' || !WORLD_BG[props.styleMode] || useDynamicMid) {
      return <DynamicStoryWorld props={props} sc={sc} idx={idx} p={p} t={t} sceneFrame={sceneFrame} fps={fps} theme={dynTheme} headColor={world.isDark ? '#ffffff' : dynTheme.text} />;
    }
    if (props.styleMode === 'editorial_grid_3d') {
      return <EditorialGrid3DWorld props={props} sc={sc} idx={idx} p={p} t={t} sceneFrame={sceneFrame} fps={fps} />;
    }
    if (props.styleMode === 'workflow_radar_matrix') {
      return <WorkflowRadarWorld props={props} sc={sc} idx={idx} p={p} t={t} sceneFrame={sceneFrame} fps={fps} />;
    }
    if (props.styleMode === 'pastel_viral_mesh') {
      return <PastelViralWorld props={props} sc={sc} idx={idx} p={p} t={t} sceneFrame={sceneFrame} fps={fps} />;
    }
    if (props.styleMode === 'blueprint_whatsapp') {
      return <BlueprintWhatsAppWorld props={props} sc={sc} idx={idx} p={p} t={t} sceneFrame={sceneFrame} fps={fps} />;
    }
    if (props.styleMode === 'google_search_radar') {
      return <GoogleAndIsometricWorld props={props} sc={sc} idx={idx} p={p} t={t} sceneFrame={sceneFrame} fps={fps} mode="google" />;
    }
    if (props.styleMode === 'isometric_invoice') {
      return <GoogleAndIsometricWorld props={props} sc={sc} idx={idx} p={p} t={t} sceneFrame={sceneFrame} fps={fps} mode="isometric" />;
    }
    return <DarkNeonWorld props={props} sc={sc} idx={idx} p={p} t={t} sceneFrame={sceneFrame} fps={fps} />;
  };

  return (
    <AbsoluteFill
      style={{
        background: world.bg,
        color: world.isDark ? '#ffffff' : '#0f172a',
        fontFamily: "'Noto Sans Devanagari', 'DejaVu Sans', system-ui, sans-serif",
        overflow: 'hidden',
      }}
    >
      <Audio src={staticFile('mix.wav')} />

      {/* Blueprint Torn-Paper Borders when in blueprint_whatsapp world */}
      {props.styleMode === 'blueprint_whatsapp' && (
        <>
          <div style={{ position: 'absolute', top: 0, left: 0, right: 0, height: 64, background: '#1d4ed8', clipPath: 'polygon(0 0,100% 0,100% 55%,85% 95%,70% 45%,50% 90%,30% 45%,15% 95%,0 55%)', zIndex: 5 }} />
          <div style={{ position: 'absolute', bottom: 0, left: 0, right: 0, height: 76, background: '#0f296b', clipPath: 'polygon(0 45%,15% 5%,35% 55%,55% 10%,75% 55%,90% 10%,100% 45%,100% 100%,0 100%)', zIndex: 5 }} />
        </>
      )}

      {/* Drifting Soft Pastel Gradient Blobs (Tech Sakha Light Premium Look) */}
      {!world.isDark && (
        <>
          <div style={{ position: 'absolute', width: 640, height: 640, borderRadius: '50%', background: `radial-gradient(circle, ${world.acc1}22 0%, transparent 68%)`, left: `${-120 + Math.sin(t * 0.7) * 60}px`, top: `${120 + Math.cos(t * 0.6) * 50}px`, pointerEvents: 'none' }} />
          <div style={{ position: 'absolute', width: 680, height: 680, borderRadius: '50%', background: `radial-gradient(circle, ${world.acc2}22 0%, transparent 68%)`, right: `${-130 + Math.cos(t * 0.65) * 60}px`, bottom: `${160 + Math.sin(t * 0.55) * 55}px`, pointerEvents: 'none' }} />
        </>
      )}

      {/* Animated Subtle Dot Grid */}
      <AbsoluteFill
        style={{
          backgroundImage: `radial-gradient(${world.isDark ? 'rgba(255,255,255,0.12)' : 'rgba(15,23,42,0.12)'} 2px, transparent 2px)`,
          backgroundSize: '36px 36px',
          transform: `translate(${Math.sin(t * 0.5) * 12}px, ${Math.cos(t * 0.5) * 12}px)`,
        }}
      />

      {/* Top Progress Bar */}
      <div style={{ position: 'absolute', top: 0, left: 0, height: 10, width: `${progressPct}%`, background: `linear-gradient(90deg, ${world.acc1}, #ff4d2e, ${world.acc2})`, zIndex: 95 }} />

      {/* Top HUD: Founder Avatar (Left) + Animated Ringing Call Pill (Right) */}
      <div style={{ position: 'absolute', top: 112, left: 44, right: 44, display: 'flex', justifyContent: 'space-between', alignItems: 'center', zIndex: 70 }}>
        <div style={{ background: world.isDark ? 'rgba(15,23,42,0.92)' : '#ffffff', color: world.isDark ? '#ffffff' : '#0f172a', border: `2px solid ${world.isDark ? 'rgba(255,255,255,0.18)' : 'rgba(15,23,42,0.12)'}`, padding: '10px 26px 10px 10px', borderRadius: 999, display: 'flex', alignItems: 'center', gap: 12, boxShadow: '0 14px 36px rgba(0,0,0,0.25)' }}>
          <Img src={staticFile('founder_avatar.jpg')} style={{ width: 54, height: 54, borderRadius: '50%', objectFit: 'cover', border: `3px solid ${world.acc2}` }} />
          <div style={{ lineHeight: 1.15 }}>
            <div style={{ fontSize: 24, fontWeight: 900 }}>{props.brandName}</div>
            <div style={{ fontSize: 15, opacity: 0.72, fontWeight: 700 }}>{props.brandHandle}</div>
          </div>
        </div>
        <div style={{ background: '#16a34a', color: '#fff', border: '2px solid #4ade80', padding: '12px 26px', borderRadius: 999, display: 'flex', alignItems: 'center', gap: 12, boxShadow: '0 14px 36px rgba(22,163,74,0.42)' }}>
          <span style={{ position: 'relative', display: 'inline-flex', width: 34, height: 34, alignItems: 'center', justifyContent: 'center' }}>
            <span style={{ position: 'absolute', inset: -4, borderRadius: '50%', border: '3px solid #bbf7d0', transform: `scale(${0.85 + ringPhase * 0.85})`, opacity: 1 - ringPhase }} />
            <svg width="26" height="26" viewBox="0 0 24 24" fill="#ffffff" style={{ transform: `rotate(${ringRot}deg)` }}>
              <path d="M6.62 10.79a15.05 15.05 0 006.59 6.59l2.2-2.2a1 1 0 011.01-.24 11.36 11.36 0 003.58.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.58a1 1 0 01-.25 1.01l-2.2 2.2z" />
            </svg>
          </span>
          <span style={{ fontSize: 26, fontWeight: 900, letterSpacing: 1 }}>{props.brandPhone}</span>
        </div>
      </div>

      {/* Main Stage (with smooth Tech-Sakha exit fade + 20px rise) */}
      <div style={{ position: 'absolute', top: 215, left: 44, right: 44, bottom: 295, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 22, zIndex: 20, opacity: exitAlpha, transform: `translateY(${exitRise}px)` }}>
        {!isOutro && sc.icons && sc.icons.length > 0 && (
          <div style={{ display: 'flex', justifyContent: 'center', gap: 18 }}>
            {sc.icons.map((ic, k) => {
              const iSpr = spring({ frame: Math.max(0, sceneFrame - k * 5), fps, config: { damping: 12, stiffness: 210 } });
              return (
                <div key={ic.key} style={{ display: 'flex', alignItems: 'center', gap: 12, background: 'rgba(15,23,42,0.9)', color: '#fff', border: '3px solid rgba(255,255,255,0.22)', padding: '10px 22px 10px 12px', borderRadius: 24, boxShadow: '0 16px 38px rgba(0,0,0,0.32)', transform: `scale(${iSpr}) translateY(${Math.sin(t * 3 + k) * 6}px)` }}>
                  <div style={{ width: 56, height: 56 }} dangerouslySetInnerHTML={{ __html: ic.svg }} />
                  <span style={{ fontSize: 23, fontWeight: 900 }}>{ic.label}</span>
                </div>
              );
            })}
          </div>
        )}
        {renderWorldBody()}
      </div>

      {/* Snappy Color Wipe Transition Flash */}
      {showWipe && (
        <AbsoluteFill style={{ background: wipeColor, opacity: wipeScale, zIndex: 92, pointerEvents: 'none' }} />
      )}

      {/* Outlined Kinetic Subtitles */}
      {activeSub && (
        <div style={{ position: 'absolute', bottom: 185, left: 40, right: 40, textAlign: 'center', zIndex: 85 }}>
          <div style={{ display: 'inline-block', maxWidth: 970, fontSize: 54, fontWeight: 900, lineHeight: 1.32, color: '#ffffff', WebkitTextStroke: '3px #000000', paintOrder: 'stroke fill', textShadow: '0 6px 0 #000000, 0 12px 28px rgba(0,0,0,0.52)', transform: `scale(${0.86 + 0.14 * subSpring})` }}>
            {renderHighlightedText(activeSub)}
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};
