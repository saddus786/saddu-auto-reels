import React from 'react';
import { Composition } from 'remotion';
import { SadduMasterReel, ReelProps } from './SadduMasterReel';

const defaultProps: ReelProps = {
  brandName: 'Saddu.com',
  brandPhone: '9953646502',
  brandHandle: '@saddu.com',
  topic: 'AI Business Automation',
  service: 'WhatsApp & CRM Automation',
  ctaKeyword: 'AUTO',
  styleMode: 'dark_neon_saas',
  accentPrimary: '#2563eb',
  accentSecondary: '#10b981',
  durationInFrames: 900,
  scenes: [],
};

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="SadduMasterReel"
      component={SadduMasterReel}
      durationInFrames={900}
      fps={30}
      width={1080}
      height={1920}
      defaultProps={defaultProps}
      calculateMetadata={({ props }) => ({
        durationInFrames: Math.max(90, props.durationInFrames || 900),
        fps: 30,
        width: 1080,
        height: 1920,
      })}
    />
  );
};
