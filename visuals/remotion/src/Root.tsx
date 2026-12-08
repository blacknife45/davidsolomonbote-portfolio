import React from 'react';
import {Composition} from 'remotion';
import {Explainer, TOTAL} from './Explainer';
import {Checker, CHECKER_TOTAL} from './Checker';

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Explainer" component={Explainer} durationInFrames={TOTAL} fps={30} width={1280} height={720} />
    <Composition id="Checker" component={Checker} durationInFrames={CHECKER_TOTAL} fps={30} width={1280} height={720} />
  </>
);
