"""Record the mail2crm demo (Export -> Transform -> Approve Import) as MP4 + GIF.

Free stack: Playwright (Apache-2.0) + ffmpeg. All mail is synthetic.
Usage:  python record_demo.py --repo /path/to/mail2crm --out ../../assets/mail2crm
"""
from __future__ import annotations

import argparse, json, os, shutil, subprocess, sys, tempfile, time, urllib.request
from email.message import EmailMessage
from pathlib import Path

from playwright.sync_api import sync_playwright

OWNER = "dana.reyes@ourfirm.com"


def eml(sender, to, subject, body, date, cc=None, headers=None, attach=None):
    m = EmailMessage()
    m["From"], m["To"], m["Subject"], m["Date"] = sender, to, subject, date
    m["Message-ID"] = f"<{abs(hash((sender, subject, date)))}@demo.test>"
    if cc:
        m["Cc"] = cc
    for k, v in (headers or {}).items():
        m[k] = v
    m.set_content(body)
    if attach:
        m.add_attachment(attach[1], maintype="application", subtype="octet-stream", filename=attach[0])
    return bytes(m)


def sample_mail() -> list[bytes]:
    sig = lambda n, t, c, p, w: f"\n\n{n}\n{t}\n{c}\nM: {p}\n{w}\n"
    return [
        eml('"Marco Villanueva" <marco@northpeak-freight.com>', OWNER, "Re: Term sheet for fleet acquisition",
            "Hi Dana,\n\nAttached is the revised term sheet. We are comfortable at USD 4,500,000, subject to "
            "due diligence. Can we close by end of January?" + sig("Marco Villanueva", "Chief Financial Officer",
            "NorthPeak Freight Inc.", "+1 (312) 555-0142", "www.northpeak-freight.com"),
            "Tue, 03 Nov 2026 14:02:00 +0000", attach=("TermSheet_v2.pdf", b"%PDF-1.4 demo")),
        eml(f'"Dana Reyes" <{OWNER}>', '"Marco Villanueva" <marco@northpeak-freight.com>',
            "Term sheet for fleet acquisition", "Marco, thanks for the call. Proposal and NDA by Friday.\n\nDana",
            "Fri, 30 Oct 2026 15:00:00 +0000", cc='"Lena Ortiz" <lena.ortiz@northpeak-freight.com>'),
        eml('"Lena Ortiz" <lena.ortiz@northpeak-freight.com>', OWNER, "Data room access",
            "Hi Dana, granting data room access today." + sig("Lena Ortiz", "VP Corporate Development",
            "NorthPeak Freight Inc.", "+1 312 555 0199", "www.northpeak-freight.com"),
            "Wed, 04 Nov 2026 10:00:00 +0000"),
        eml('"Akira Tan" <akira.tan@bluegate-labs.io>', OWNER, "Proposal: analytics retainer",
            "Dana, sharing our proposal for the Q1 analytics retainer, USD 18,000 per month. LOI to follow."
            + sig("Akira Tan", "Managing Partner", "BlueGate Labs", "+65 8123 4567", "bluegate-labs.io"),
            "Thu, 05 Nov 2026 02:10:00 +0000"),
        eml('"Sofia Mendes" <sofia@corvo-health.com>', OWNER, "Intro call next week?",
            "Hi Dana, great meeting you at the summit. Open to a call next Tuesday?"
            + sig("Sofia Mendes", "Head of Strategy", "Corvo Health", "+1 646 555 0110", "corvo-health.com"),
            "Thu, 05 Nov 2026 16:45:00 +0000"),
        eml('"Priya Nair" <priya.nair@gmail.com>', OWNER, "Intro",
            "Hello Dana, I'm an independent broker with a logistics client exploring a sale. Happy to share a teaser.",
            "Fri, 06 Nov 2026 08:30:00 +0000"),
        eml('"Harbor Line Newsletter" <news@harborlinecapital.com>', OWNER, "Weekly market digest",
            "Rates moved. Unsubscribe here.", "Fri, 06 Nov 2026 09:00:00 +0000",
            headers={"List-Unsubscribe": "<mailto:unsub@harborlinecapital.com>"}),
        eml("no-reply@calendar.test", OWNER, "Invitation: sync", "Automated notice", "Fri, 06 Nov 2026 09:05:00 +0000"),
    ]


CAPTION_JS = """(t) => {
  let el = document.getElementById('__cap');
  if (!el) { el = document.createElement('div'); el.id='__cap';
    el.style.cssText='position:fixed;left:50%;bottom:28px;transform:translateX(-50%);z-index:99999;'+
    'background:rgba(15,23,42,.92);color:#fff;font:600 20px/1.35 system-ui,sans-serif;padding:12px 22px;'+
    'border-radius:12px;box-shadow:0 8px 30px rgba(0,0,0,.25);max-width:80%;text-align:center';
    document.body.appendChild(el); }
  el.textContent = t; }"""


def caption(page, text, hold=2.2):
    page.evaluate(CAPTION_JS, text)
    time.sleep(hold)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--port", type=int, default=8799)
    a = ap.parse_args()
    out = Path(a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="m2c-demo-"))
    inbox = work / "imports" / "Inbox"; inbox.mkdir(parents=True)
    for i, raw in enumerate(sample_mail()):
        (inbox / f"{i:02d}.eml").write_bytes(raw)
    cfg = json.loads((Path(a.repo) / "examples" / "job.folder.json").read_text())
    cfg["sources"][0].update(name="demo-inbox", path=str(work / "imports"), owner_addresses=[OWNER])
    cfg["transform"]["internal_domains"] = ["ourfirm.com"]
    (work / "job.json").write_text(json.dumps(cfg))
    env = {**os.environ, "MAIL2CRM_HOME": str(work / "home")}
    env.pop("MAIL2CRM_UI_TOKEN", None)
    subprocess.run(["mail2crm", "add", "Demo inbox", "--config", str(work / "job.json")], env=env, check=True)
    srv = subprocess.Popen(["mail2crm", "serve", "--port", str(a.port)], env=env,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = f"http://127.0.0.1:{a.port}"
    try:
        for _ in range(60):
            try:
                urllib.request.urlopen(base + "/healthz", timeout=1); break
            except Exception:
                time.sleep(0.5)
        with sync_playwright() as p:
            b = p.chromium.launch()
            ctx = b.new_context(viewport={"width": 1280, "height": 800},
                                record_video_dir=str(work / "video"), record_video_size={"width": 1280, "height": 800})
            pg = ctx.new_page()
            pg.goto(base + "/"); pg.wait_for_load_state("networkidle")
            caption(pg, "mail2crm: turn a company inbox into CRM-ready records", 3)
            caption(pg, "1 · Export: read-only pull from Outlook, Gmail, IMAP or PST")
            pg.fill("#limit", "20"); time.sleep(0.6)
            pg.click("button.btn.dark:text-is('Export')"); time.sleep(0.8)
            pg.check("#export-confirm input[name=approved]"); time.sleep(0.6)
            pg.click("#export-confirm button.dark"); pg.wait_for_load_state("networkidle"); time.sleep(1.5)
            pg.goto(base + "/"); pg.wait_for_load_state("networkidle")
            caption(pg, "Archived and de-duplicated. Newsletters and no-reply mail are skipped later")
            caption(pg, "2 · Transform: pick a CRM format (HubSpot, GoHighLevel, Salesforce)")
            pg.select_option("#crm", index=1); time.sleep(0.8)
            pg.click("#transform-form button.dark"); pg.wait_for_load_state("networkidle"); time.sleep(1.5)
            pg.goto(base + "/"); pg.wait_for_load_state("networkidle")
            caption(pg, "Contacts, titles and phones parsed from signatures, plus a review queue", 3)
            caption(pg, "3 · Import: a person approves the exact file (SHA-256 receipt)")
            pg.click("button.btn.dark:text-is('Approve Import')"); time.sleep(0.8)
            pg.fill("#destination", "CRM sandbox"); pg.fill("#operator", "Demo operator")
            pg.check("#import-confirm input[name=approved]"); time.sleep(0.8)
            pg.click("#import-confirm button.dark"); pg.wait_for_load_state("networkidle"); time.sleep(1.5)
            caption(pg, "Nothing reaches the CRM without approval")
            run = pg.evaluate("() => [...document.querySelectorAll('a')].map(a => a.getAttribute('href')).filter(h => /^\\/runs\\/\\d+$/.test(h||''))[0]")
            pg.goto(base + run); pg.wait_for_load_state("networkidle")
            caption(pg, "Run report: entities found and a file for each CRM", 2.5)
            for _ in range(6):
                pg.mouse.wheel(0, 260); time.sleep(0.5)
            caption(pg, "mail2crm · Python · FastAPI · SQLite · Docker", 3)
            pg.screenshot(path=str(out / "run-report-demo.png"), full_page=False)
            vid = pg.video.path(); ctx.close(); b.close()
        mp4 = out / "mail2crm-demo.mp4"; gif = out / "mail2crm-demo.gif"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-c:v", "libx264", "-preset", "veryfast",
                        "-crf", "26", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4)], check=True)
        pal = work / "pal.png"
        vf = "fps=10,scale=960:-1:flags=lanczos"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-vf", vf + ",palettegen=stats_mode=diff", str(pal)], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-i", str(pal), "-lavfi",
                        vf + "[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=5", str(gif)], check=True)
        print("wrote", mp4, gif)
    finally:
        srv.terminate()
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
