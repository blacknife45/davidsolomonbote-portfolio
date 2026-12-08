# Rebuilding the visuals

Every image and video in this portfolio is generated from a script, so each project can refresh its own visuals after a change. All tools are free. No scheduled workflow runs these; run them by hand when a project changes.

| Project | Visual | Tool (free) | Command |
|---|---|---|---|
| Public Filing Reader | 32 s explainer video + GIF | [Remotion](https://www.remotion.dev) (free for individuals) | `cd visuals/remotion && npm i && npx remotion render src/index.ts Explainer out/pfr-explainer.mp4` |
| Spreadsheet Product Checker | 27 s explainer video + GIF | Remotion | `npx remotion render src/index.ts Checker out/checker-explainer.mp4` |
| Spreadsheet Product Checker | Live app demo (after code push) | Playwright + Streamlit | `python visuals/spreadsheet-product-checker/record_app.py --repo ../spreadsheet-product-checker --out assets/spreadsheet-product-checker` |
| mail2crm | 42 s captioned app demo | [Playwright](https://playwright.dev) + ffmpeg | `python visuals/mail2crm/record_demo.py --repo ../mail2crm --out assets/mail2crm` |
| inbox-watch | Terminal recording (real CLI output) | Playwright + ffmpeg (VHS-style) | `python visuals/inbox-watch/record_terminal.py --out assets/inbox-watch` |
| All four | Architecture diagrams | [D2](https://d2lang.com) | `npx @d2lang/d2 visuals/<project>/architecture.d2 assets/<project>/architecture.svg` |
| Portfolio deck | HTML slides + PDF | [Marp](https://marp.app) | `npx @marp-team/marp-cli presentation/slides.md -o presentation/index.html --html` |

Convert an MP4 to a README-friendly GIF:

```bash
ffmpeg -i demo.mp4 -vf "fps=10,scale=960:-1:flags=lanczos,palettegen=stats_mode=diff" pal.png
ffmpeg -i demo.mp4 -i pal.png -lavfi "fps=10,scale=960:-1:flags=lanczos[x];[x][1:v]paletteuse=dither=bayer:bayer_scale=5" demo.gif
```

All demo data is synthetic. Company and people names are fictional.
