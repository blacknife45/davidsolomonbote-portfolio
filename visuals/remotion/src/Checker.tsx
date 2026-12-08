// Spreadsheet Product Checker explainer (Remotion). Figures are the measured synthetic-test results.
import React from 'react';
import {AbsoluteFill, Sequence, interpolate, useCurrentFrame} from 'remotion';

const C = {bg: '#0b1220', panel: '#111a2e', line: '#24304a', text: '#e6edf7', dim: '#8ea0bd', accent: '#2dd4bf', gold: '#fbbf24', red: '#f87171', green: '#4ade80'};
const font = 'Inter, "Helvetica Neue", Arial, sans-serif';
const fi = (f: number, s = 0, l = 15) => interpolate(f, [s, s + l], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

const Scene: React.FC<{dur: number; children: React.ReactNode}> = ({dur, children}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{background: C.bg, color: C.text, fontFamily: font, padding: 72, opacity: interpolate(f, [dur - 12, dur], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}}>{children}</AbsoluteFill>;
};
const Kick: React.FC<{t: string}> = ({t}) => <div style={{color: C.accent, fontSize: 22, fontWeight: 700, letterSpacing: 3, textTransform: 'uppercase'}}>{t}</div>;

const Title: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Scene dur={105}>
      <div style={{marginTop: 150}}>
        <Kick t="Portfolio project · Data quality" />
        <div style={{fontSize: 78, fontWeight: 800, marginTop: 16}}>Spreadsheet Product Checker</div>
        <div style={{fontSize: 32, color: C.dim, marginTop: 18, opacity: fi(f, 18)}}>An ERP-style quality layer for companies that run on <span style={{color: C.gold}}>spreadsheets</span>, without changing the sheet.</div>
      </div>
    </Scene>
  );
};

const rows = [
  ['SKU-1001', 'Rice 5kg', 'AgriCo', '2026-03-02', '2027-03-02', '210.00', ''],
  ['SKU-1002', 'Rice 5kg', 'Agri Co.', '2026-04-11', '2026-01-09', '205.00', 'expiry before mfg'],
  ['SKU-1003', 'Cooking oil 1L', 'SunPress', '2026-05-20', '2027-11-20', '1,980.00', 'cost 10× group'],
  ['SKU-1003', 'Coconut oil 1L', 'SunPress', '2026-06-01', '2027-12-01', '198.00', 'duplicate ID'],
  ['SKU-1005', 'Sugar 1kg', 'AgriCo', '2026-07-15', '2028-07-15', '82.50', ''],
  ['', 'Salt 500g', 'SaltWorks', '13/08/2026', '2028-08-13', '25.00', 'blank ID · DD/MM'],
];
const hdr = ['SKU', 'Product', 'Supplier', 'Manufactured', 'Expiry', 'Cost', ''];

const Sheet: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Scene dur={210}>
      <Kick t="What it catches" />
      <div style={{fontSize: 40, fontWeight: 800, marginTop: 10}}>Reads the sheet read-only, then flags what's wrong and why</div>
      <div style={{marginTop: 34, background: '#f8fafc', borderRadius: 12, overflow: 'hidden', color: '#0f172a', fontSize: 19}}>
        <div style={{display: 'flex', background: '#e2e8f0', fontWeight: 700}}>{hdr.map((h, i) => <div key={i} style={{flex: i === 6 ? 1.6 : 1, padding: '10px 12px'}}>{h}</div>)}</div>
        {rows.map((r, ri) => {
          const flagAt = 40 + ri * 18;
          const bad = r[6] !== '';
          const on = bad && f > flagAt;
          return (
            <div key={ri} style={{display: 'flex', borderTop: '1px solid #e2e8f0', background: on ? '#fef2f2' : 'white'}}>
              {r.slice(0, 6).map((c, ci) => <div key={ci} style={{flex: 1, padding: '10px 12px'}}>{c}</div>)}
              <div style={{flex: 1.6, padding: '10px 12px', color: C.red, fontWeight: 700, opacity: bad ? fi(f, flagAt) : 0}}>⚠ {r[6]}</div>
            </div>
          );
        })}
      </div>
      <div style={{marginTop: 22, fontSize: 18, color: C.dim}}>Illustrative rows. Same check types as the test suite.</div>
    </Scene>
  );
};

const Confirm: React.FC = () => {
  const f = useCurrentFrame();
  const qs = [['Column A holds the unique product ID?', 'Y'], ['Column D is the manufacture date? (mostly past dates)', 'Y'], ['Column E is the expiry date? (mostly future dates)', 'Y'], ['Column F is unit cost in PHP?', 'Y']];
  return (
    <Scene dur={165}>
      <Kick t="Setup in a minute" />
      <div style={{fontSize: 40, fontWeight: 800, marginTop: 10}}>Infer the layout, then confirm with quick Y/N questions</div>
      <div style={{marginTop: 40}}>
        {qs.map(([q, a], i) => (
          <div key={q} style={{display: 'flex', alignItems: 'center', gap: 18, marginBottom: 20, opacity: fi(f, 15 + i * 22)}}>
            <div style={{flex: 1, background: C.panel, border: `1px solid ${C.line}`, borderRadius: 12, padding: '16px 20px', fontSize: 24}}>{q}</div>
            <div style={{width: 64, height: 56, borderRadius: 12, background: C.accent, color: C.bg, fontWeight: 800, fontSize: 26, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: fi(f, 28 + i * 22)}}>{a}</div>
          </div>
        ))}
      </div>
      <div style={{fontSize: 24, color: C.dim, opacity: fi(f, 115)}}>Answers are saved as a per-company config, so the next run needs no setup.</div>
    </Scene>
  );
};

const Results: React.FC = () => {
  const f = useCurrentFrame();
  const caught = Math.round(interpolate(f, [20, 80], [0, 98], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  const bar = (v: number, max: number, col: string, s: number) => <div style={{height: 34, width: `${interpolate(f, [s, s + 40], [0, (v / max) * 100], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})}%`, background: col, borderRadius: 8}} />;
  return (
    <Scene dur={210}>
      <Kick t="Measured, not eyeballed" />
      <div style={{fontSize: 40, fontWeight: 800, marginTop: 10}}>Tested on 500 rows with 101 planted errors</div>
      <div style={{display: 'flex', gap: 60, marginTop: 50}}>
        <div style={{width: 380}}>
          <div style={{fontSize: 120, fontWeight: 800, color: C.green, lineHeight: 1}}>{caught}<span style={{fontSize: 50, color: C.dim}}>/101</span></div>
          <div style={{fontSize: 26, color: C.dim, marginTop: 10}}>planted errors caught</div>
        </div>
        <div style={{flex: 1}}>
          <div style={{fontSize: 24, marginBottom: 8}}>Precision <b style={{color: C.green}}>1.000</b> · no false alarms</div>
          {bar(1, 1, C.green, 40)}
          <div style={{fontSize: 24, margin: '26px 0 8px'}}>Recall <b style={{color: C.green}}>0.970</b></div>
          {bar(0.97, 1, C.accent, 60)}
          <div style={{fontSize: 21, color: C.dim, marginTop: 28, lineHeight: 1.45, opacity: fi(f, 110)}}>The 3 misses were cost outliers just under the 3× threshold. The threshold was left alone so it isn't tuned to the test data, and a regression gate keeps precision ≥ 0.98 and recall ≥ 0.95.</div>
        </div>
      </div>
    </Scene>
  );
};

const Outro: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Scene dur={120}>
      <div style={{marginTop: 130, textAlign: 'center'}}>
        <div style={{fontSize: 56, fontWeight: 800, opacity: fi(f)}}>Spreadsheet Product Checker</div>
        <div style={{fontSize: 26, color: C.dim, marginTop: 18, opacity: fi(f, 10)}}>Python · DuckDB · Streamlit · pytest</div>
        <div style={{fontSize: 30, marginTop: 70, opacity: fi(f, 25)}}>David Solomon · Data &amp; Workflow Automation</div>
        <div style={{fontSize: 26, color: C.accent, marginTop: 12, opacity: fi(f, 35)}}>github.com/blacknife45</div>
      </div>
    </Scene>
  );
};

const scenes: [React.FC, number][] = [[Title, 105], [Sheet, 210], [Confirm, 165], [Results, 210], [Outro, 120]];
export const CHECKER_TOTAL = scenes.reduce((a, [, d]) => a + d, 0);
export const Checker: React.FC = () => {
  let at = 0;
  return <AbsoluteFill style={{background: C.bg}}>{scenes.map(([S, d], i) => { const from = at; at += d; return <Sequence key={i} from={from} durationInFrames={d}><S /></Sequence>; })}</AbsoluteFill>;
};
