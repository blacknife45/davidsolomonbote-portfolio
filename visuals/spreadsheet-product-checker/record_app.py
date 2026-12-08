"""Record the Spreadsheet Product Checker Streamlit app (Setup -> Checks -> Analytics) as MP4 + GIF.

Run this once the app code is in blacknife45/spreadsheet-product-checker.
Free stack: Streamlit + Playwright + ffmpeg. Data: the repo's synthetic 500-row sheet.
Usage: python record_app.py --repo /path/to/spreadsheet-product-checker --out ../../assets/spreadsheet-product-checker
"""
from __future__ import annotations

import argparse, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

CAP = """(t)=>{let e=document.getElementById('__cap');if(!e){e=document.createElement('div');e.id='__cap';
e.style.cssText='position:fixed;left:50%;bottom:28px;transform:translateX(-50%);z-index:99999;background:rgba(15,23,42,.92);'+
'color:#fff;font:600 20px system-ui;padding:12px 22px;border-radius:12px';document.body.appendChild(e)}e.textContent=t}"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--port", type=int, default=8531)
    a = ap.parse_args()
    out = Path(a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="spc-"))
    srv = subprocess.Popen([sys.executable, "-m", "streamlit", "run", "app.py", "--server.headless", "true",
                            "--server.port", str(a.port)], cwd=a.repo, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    url = f"http://localhost:{a.port}"
    try:
        for _ in range(60):
            try:
                urllib.request.urlopen(url + "/_stcore/health", timeout=1); break
            except Exception:
                time.sleep(0.5)
        with sync_playwright() as p:
            b = p.chromium.launch()
            ctx = b.new_context(viewport={"width": 1280, "height": 800}, record_video_dir=str(work),
                                record_video_size={"width": 1280, "height": 800})
            pg = ctx.new_page(); pg.goto(url); pg.wait_for_load_state("networkidle"); time.sleep(3)
            for tab, text in [("Setup", "Setup: the profiler proposes a column mapping, with evidence"),
                              ("Checks", "Checks: every flagged record, with the reason"),
                              ("Analytics", "Analytics: group by SKU, supplier or date grain (DuckDB)")]:
                pg.get_by_role("tab", name=tab).click(); time.sleep(1.5)
                pg.evaluate(CAP, text); time.sleep(2.5)
                for _ in range(4):
                    pg.mouse.wheel(0, 300); time.sleep(0.6)
                pg.screenshot(path=str(out / f"app-{tab.lower()}.png"))
                pg.mouse.wheel(0, -5000); time.sleep(0.5)
            vid = pg.video.path(); ctx.close(); b.close()
        mp4, gif = out / "checker-app-demo.mp4", out / "checker-app-demo.gif"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
                        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4)], check=True)
        vf = "fps=10,scale=960:-1:flags=lanczos"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-vf", vf + ",palettegen=stats_mode=diff", str(work / "p.png")], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-i", str(work / "p.png"), "-lavfi",
                        vf + "[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=5", str(gif)], check=True)
        print("wrote", mp4, gif)
    finally:
        srv.terminate()


if __name__ == "__main__":
    main()
