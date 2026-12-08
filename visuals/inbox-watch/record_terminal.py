"""Record a VHS-style terminal demo of inbox-watch (real CLI output, synthetic mail) as MP4 + GIF.

Free stack: Playwright + ffmpeg (the same approach VHS uses: a browser terminal recorded frame by frame).
Usage: python record_terminal.py --out ../../assets/inbox-watch
"""
from __future__ import annotations

import argparse, html, json, subprocess, sys, tempfile, time
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent

PAGE = """<!doctype html><html><head><meta charset="utf-8"><style>
body{margin:0;background:#0b1220;display:flex;align-items:center;justify-content:center;height:100vh;font-family:'DejaVu Sans Mono','Menlo',monospace}
.win{width:1180px;height:690px;background:#11151c;border-radius:14px;box-shadow:0 20px 60px rgba(0,0,0,.5);overflow:hidden;border:1px solid #263041}
.bar{height:38px;background:#1a2130;display:flex;align-items:center;padding:0 16px;gap:8px;color:#8ea0bd;font:600 14px system-ui}
.dot{width:13px;height:13px;border-radius:50%}
#t{padding:18px 22px;color:#d6deeb;font-size:17px;line-height:1.5;white-space:pre-wrap;height:620px;overflow:hidden}
.p{color:#2dd4bf}.c{color:#fff}.dim{color:#8ea0bd}.h{color:#fff;font-weight:700}.p1{color:#f87171;font-weight:700}
.p2{color:#fbbf24;font-weight:700}.p3{color:#60a5fa;font-weight:700}.ok{color:#4ade80}.dup{color:#fbbf24}.cur{background:#2dd4bf;color:#11151c}
</style></head><body><div class="win"><div class="bar"><span class="dot" style="background:#ff5f57"></span>
<span class="dot" style="background:#febc2e"></span><span class="dot" style="background:#28c840"></span>
<span style="margin-left:12px">inbox-watch: Gmail + Outlook.com + Yahoo → one checklist</span></div><div id="t"></div></div>
<script>
const steps = __STEPS__;
const t = document.getElementById('t');
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function go(){
  for (const s of steps){
    if (s.clear){ t.innerHTML=''; continue; }
    if (s.cmd){
      const line=document.createElement('div'); line.innerHTML='<span class="p">$ </span>'; t.appendChild(line);
      const c=document.createElement('span'); c.className='c'; line.appendChild(c);
      const cur=document.createElement('span'); cur.className='cur'; cur.textContent=' '; line.appendChild(cur);
      for (const ch of s.cmd){ c.textContent+=ch; await sleep(45); }
      await sleep(450); cur.remove();
    }
    if (s.out){ for (const l of s.out){ const d=document.createElement('div'); d.innerHTML=l; t.appendChild(d); t.scrollTop=t.scrollHeight; await sleep(s.speed||110); } }
    if (s.wait) await sleep(s.wait);
  }
  window.__done = true;
}
go();
</script></body></html>"""


def colour(line: str) -> str:
    e = html.escape(line)
    if line.startswith("# ") or line.startswith("## "):
        e = f'<span class="h">{e}</span>'
    e = e.replace("[P1]", '<span class="p1">[P1]</span>').replace("[P2]", '<span class="p2">[P2]</span>')
    e = e.replace("[P3]", '<span class="p3">[P3]</span>')
    e = e.replace(", ok", ', <span class="ok">ok</span>')
    if "duplicates 1" in line:
        e = e.replace("duplicates 1", '<span class="dup">duplicates 1</span>')
    if line.startswith("Priority levels") or line.startswith("Updated"):
        e = f'<span class="dim">{e}</span>'
    return e or "&nbsp;"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="iw-demo-"))
    run_out = subprocess.run([sys.executable, str(HERE / "demo_offline.py"), str(work / "demo")],
                             capture_output=True, text=True, check=True).stdout.splitlines()
    chk = subprocess.run(["inbox-watch", "checklist", "-c", str(work / "demo" / "watch.yaml")],
                         capture_output=True, text=True, check=True).stdout.splitlines()
    chk = [l.replace(" To change one, edit the item's `priority` cell in the ledger or tell the reviewer, e.g. \"set S3 to P1\".", "") for l in chk]
    steps = [
        {"out": ['<span class="dim"># 3 inboxes, 7 new emails. Collect only what needs action:</span>'], "wait": 600},
        {"cmd": "inbox-watch run -c watch.yaml", "out": [colour(l) for l in run_out], "speed": 420, "wait": 900},
        {"out": ['<span class="dim"># newsletter + no-reply skipped · the NDA sent to 2 inboxes counted once</span>'], "wait": 2200},
        {"cmd": "inbox-watch checklist -c watch.yaml", "out": [colour(l) for l in chk], "speed": 140, "wait": 5000},
    ]
    page = PAGE.replace("__STEPS__", json.dumps(steps))
    (work / "term.html").write_text(page, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 760}, record_video_dir=str(work / "v"),
                            record_video_size={"width": 1280, "height": 760})
        pg = ctx.new_page(); pg.goto((work / "term.html").as_uri())
        pg.wait_for_function("window.__done === true", timeout=120000)
        pg.screenshot(path=str(out / "checklist-terminal.png"))
        vid = pg.video.path(); ctx.close(); b.close()
    mp4, gif = out / "inbox-watch-demo.mp4", out / "inbox-watch-demo.gif"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4)], check=True)
    vf = "fps=12,scale=960:-1:flags=lanczos"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-vf", vf + ",palettegen=stats_mode=diff", str(work / "pal.png")], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-i", str(work / "pal.png"), "-lavfi",
                    vf + "[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=5", str(gif)], check=True)
    print("wrote", mp4, gif)


if __name__ == "__main__":
    main()
