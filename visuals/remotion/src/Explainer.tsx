// Public Filing Reader explainer, rendered with Remotion (free for individuals).
// All deal data shown is an illustrative example with fictional company names.
import React from 'react';
import {AbsoluteFill, Sequence, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';

const C = {bg: '#0b1220', panel: '#111a2e', line: '#24304a', text: '#e6edf7', dim: '#8ea0bd', accent: '#2dd4bf', gold: '#fbbf24', blue: '#60a5fa'};
const font = 'Inter, "Helvetica Neue", Arial, sans-serif';

const fadeIn = (f: number, start = 0, len = 15) => interpolate(f, [start, start + len], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
const rise = (f: number, start = 0) => interpolate(f, [start, start + 18], [24, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

const Scene: React.FC<{children: React.ReactNode; dur: number}> = ({children, dur}) => {
  const f = useCurrentFrame();
  const out = interpolate(f, [dur - 12, dur], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{background: C.bg, fontFamily: font, color: C.text, opacity: out, padding: 72}}>{children}</AbsoluteFill>;
};

const Kicker: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame();
  return <div style={{color: C.accent, fontSize: 22, fontWeight: 700, letterSpacing: 3, textTransform: 'uppercase', opacity: fadeIn(f)}}>{text}</div>;
};

const Title: React.FC = () => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s = spring({frame: f, fps, config: {damping: 14}});
  return (
    <Scene dur={120}>
      <div style={{marginTop: 150}}>
        <Kicker text="Portfolio project · SEC EDGAR" />
        <div style={{fontSize: 84, fontWeight: 800, marginTop: 18, transform: `scale(${0.9 + 0.1 * s})`, transformOrigin: 'left'}}>Public Filing Reader</div>
        <div style={{fontSize: 34, color: C.dim, marginTop: 18, opacity: fadeIn(f, 20), transform: `translateY(${rise(f, 20)}px)`}}>
          Deal data and <span style={{color: C.gold}}>fairness opinions</span> from SEC filings, extracted every day.
        </div>
      </div>
    </Scene>
  );
};

const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const pages = Array.from({length: 9});
  return (
    <Scene dur={150}>
      <Kicker text="The problem" />
      <div style={{display: 'flex', marginTop: 40, gap: 60, alignItems: 'center'}}>
        <div style={{position: 'relative', width: 360, height: 420}}>
          {pages.map((_, i) => {
            const o = fadeIn(f, i * 4, 10);
            const hit = i === 6;
            return (
              <div key={i} style={{position: 'absolute', left: i * 18, top: i * 18, width: 220, height: 280, background: hit && f > 70 ? '#1f2a1a' : '#f5f7fb', border: `3px solid ${hit && f > 70 ? C.gold : '#cbd5e1'}`, borderRadius: 8, opacity: o, boxShadow: '0 6px 18px rgba(0,0,0,.35)', padding: 14}}>
                {Array.from({length: 9}).map((__, k) => <div key={k} style={{height: 8, marginBottom: 14, borderRadius: 4, background: hit && f > 70 && k > 2 && k < 6 ? C.gold : '#cbd5e1', width: `${60 + ((k * 37 + i * 13) % 40)}%`}} />)}
              </div>
            );
          })}
        </div>
        <div style={{flex: 1}}>
          <div style={{fontSize: 46, fontWeight: 800, lineHeight: 1.2, opacity: fadeIn(f, 10)}}>A merger proxy runs to hundreds of pages.</div>
          <div style={{fontSize: 32, color: C.dim, marginTop: 24, lineHeight: 1.4, opacity: fadeIn(f, 50)}}>
            The bank's fairness opinion (who advised, what it was paid, how it valued the deal) is buried inside.
          </div>
          <div style={{fontSize: 32, color: C.gold, marginTop: 24, fontWeight: 700, opacity: fadeIn(f, 85)}}>Analysts still copy it out by hand.</div>
        </div>
      </div>
    </Scene>
  );
};

const steps = [
  {t: 'SEC EDGAR', s: 'daily index', c: C.blue},
  {t: 'Fetch', s: 'rate-limited, polite', c: C.blue},
  {t: 'Route', s: 'Form D → parser\nS-4 / DEFM14A → LLM', c: C.accent},
  {t: 'Rules', s: 'hit / skip methodology', c: C.accent},
  {t: 'Postgres', s: 'deals + sources', c: C.gold},
  {t: 'Dashboard', s: 'Streamlit', c: C.gold},
];

const Pipeline: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Scene dur={180}>
      <Kicker text="How it works" />
      <div style={{fontSize: 44, fontWeight: 800, marginTop: 14}}>One automated run every morning</div>
      <div style={{display: 'flex', alignItems: 'center', marginTop: 90}}>
        {steps.map((st, i) => {
          const start = 10 + i * 18;
          const o = fadeIn(f, start);
          const pulse = f > 130 ? 0.5 + 0.5 * Math.sin((f - 130 - i * 4) / 4) : 0;
          return (
            <React.Fragment key={st.t}>
              <div style={{width: 160, minHeight: 150, background: C.panel, border: `2px solid ${st.c}`, borderRadius: 14, padding: 14, opacity: o, transform: `translateY(${rise(f, start)}px)`, boxShadow: `0 0 ${18 * pulse}px ${st.c}`}}>
                <div style={{fontSize: 24, fontWeight: 800, color: st.c}}>{st.t}</div>
                <div style={{fontSize: 17, color: C.dim, marginTop: 10, whiteSpace: 'pre-line', lineHeight: 1.35}}>{st.s}</div>
              </div>
              {i < steps.length - 1 && <div style={{width: 34, height: 4, background: C.line, opacity: fadeIn(f, start + 10), position: 'relative'}}><div style={{position: 'absolute', right: -2, top: -7, borderLeft: `12px solid ${C.line}`, borderTop: '9px solid transparent', borderBottom: '9px solid transparent'}} /></div>}
            </React.Fragment>
          );
        })}
      </div>
      <div style={{fontSize: 26, color: C.dim, marginTop: 70, opacity: fadeIn(f, 125)}}>Deterministic parsers first. The LLM only reads narrative text, and must quote its source.</div>
    </Scene>
  );
};

const fields: [string, string][] = [
  ['Target', 'Harbor Pine Foods, Inc.'],
  ['Acquirer', 'Meridian Consumer Group'],
  ['Financial adviser', 'Northgate Securities LLC'],
  ['Opinion fee', '$4.2M, $3.5M contingent on closing'],
  ['Valuation methods', 'DCF · Comparable companies · Precedent transactions'],
  ['Implied value / share', '$27.10 – $33.40  vs  offer $31.00'],
  ['Source', 'DEFM14A · accession no. · page ref'],
];

const Record: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Scene dur={210}>
      <Kicker text="What comes out" />
      <div style={{display: 'flex', gap: 48, marginTop: 24}}>
        <div style={{width: 760, background: C.panel, border: `2px solid ${C.line}`, borderRadius: 16, padding: 30}}>
          <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
            <div style={{fontSize: 28, fontWeight: 800}}>Fairness-opinion record</div>
            <div style={{fontSize: 16, color: C.bg, background: C.gold, padding: '4px 12px', borderRadius: 999, fontWeight: 700}}>Illustrative example</div>
          </div>
          {fields.map(([k, v], i) => {
            const st = 15 + i * 20;
            return (
              <div key={k} style={{display: 'flex', borderTop: `1px solid ${C.line}`, padding: '13px 0', marginTop: i === 0 ? 18 : 0, opacity: fadeIn(f, st), transform: `translateX(${interpolate(f, [st, st + 15], [-20, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}px)`}}>
                <div style={{width: 250, color: C.dim, fontSize: 21}}>{k}</div>
                <div style={{flex: 1, fontSize: 21, fontWeight: 600}}>{v}</div>
                <div style={{color: C.accent, fontSize: 20, fontWeight: 800, opacity: fadeIn(f, st + 12)}}>✓ quoted</div>
              </div>
            );
          })}
        </div>
        <div style={{flex: 1, paddingTop: 40}}>
          <div style={{fontSize: 34, fontWeight: 800, lineHeight: 1.25, opacity: fadeIn(f, 150)}}>Every value links back to the exact filing.</div>
          <div style={{fontSize: 24, color: C.dim, marginTop: 20, lineHeight: 1.4, opacity: fadeIn(f, 165)}}>Searchable across deals, advisers and dates.</div>
        </div>
      </div>
    </Scene>
  );
};

const Quality: React.FC = () => {
  const f = useCurrentFrame();
  const items = [
    ['Measured, not eyeballed', 'Extractors scored against hand-labeled filings (precision / recall).'],
    ['Re-scorable', 'Raw output stored per extractor version, so a new prompt is tested without re-fetching.'],
    ['Merged deals', 'Announcement 8-K, proxy and closing 8-K linked into one transaction.'],
  ];
  return (
    <Scene dur={165}>
      <Kicker text="Built to be trusted" />
      <div style={{marginTop: 40}}>
        {items.map(([h, d], i) => (
          <div key={h} style={{display: 'flex', gap: 24, marginBottom: 38, opacity: fadeIn(f, 10 + i * 30), transform: `translateY(${rise(f, 10 + i * 30)}px)`}}>
            <div style={{width: 54, height: 54, borderRadius: 27, background: C.accent, color: C.bg, fontSize: 28, fontWeight: 800, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{i + 1}</div>
            <div>
              <div style={{fontSize: 36, fontWeight: 800}}>{h}</div>
              <div style={{fontSize: 24, color: C.dim, marginTop: 6}}>{d}</div>
            </div>
          </div>
        ))}
      </div>
    </Scene>
  );
};

const Outro: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Scene dur={135}>
      <div style={{marginTop: 120, textAlign: 'center'}}>
        <div style={{fontSize: 60, fontWeight: 800, opacity: fadeIn(f)}}>Public Filing Reader</div>
        <div style={{fontSize: 26, color: C.dim, marginTop: 20, opacity: fadeIn(f, 12)}}>Python · GitHub Actions · PostgreSQL · LLM extraction · Streamlit</div>
        <div style={{fontSize: 30, marginTop: 70, opacity: fadeIn(f, 30)}}>David Solomon · Data &amp; Workflow Automation</div>
        <div style={{fontSize: 26, color: C.accent, marginTop: 12, opacity: fadeIn(f, 40)}}>github.com/blacknife45</div>
      </div>
    </Scene>
  );
};

const scenes: [React.FC, number][] = [[Title, 120], [Problem, 150], [Pipeline, 180], [Record, 210], [Quality, 165], [Outro, 135]];
export const TOTAL = scenes.reduce((a, [, d]) => a + d, 0);

export const Explainer: React.FC = () => {
  let at = 0;
  return (
    <AbsoluteFill style={{background: C.bg}}>
      {scenes.map(([S, d], i) => {
        const from = at;
        at += d;
        return <Sequence key={i} from={from} durationInFrames={d}><S /></Sequence>;
      })}
    </AbsoluteFill>
  );
};
