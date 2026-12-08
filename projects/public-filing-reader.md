<div align="center">

# Public Filing Reader

**Turns new SEC filings into searchable deal records, including the fairness opinions behind M&A transactions, every day and with a source link for every value.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Neon-4169E1?logo=postgresql&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-daily%20cron-2088FF?logo=githubactions&logoColor=white)
![Status](https://img.shields.io/badge/status-in%20development-f59e0b)

<img src="../assets/public-filing-reader/pfr-explainer.gif" alt="Public Filing Reader explainer: problem, pipeline, fairness-opinion record, quality checks" width="820" />

<sub>32-second explainer · <a href="../assets/public-filing-reader/pfr-explainer.mp4">MP4 version</a> · deal shown is an illustrative example with fictional names</sub>

</div>

> [!NOTE]
> Source code is private. This page explains what the tool does and how it is built. A walkthrough is available on request.

---

## The business problem

When a public company agrees to be acquired, its board usually gets a **fairness opinion**: an investment bank's written view that the price is fair to shareholders. What researchers and deal teams actually need sits deep inside merger proxies (DEFM14A) and registration statements (S-4) that run to hundreds of pages: who advised, what the bank was paid (and how much depended on the deal closing), which valuation methods it used, and the value ranges it found.

That information is still copied out by hand. It is slow, it is inconsistent between analysts, and it is hard to trace a number back to its page.

## What it does

Every morning it reads SEC EDGAR's daily index, picks out the filings that matter, and turns them into structured records:

| Area | Fields captured |
|---|---|
| **Transaction** | Deal type, target, acquirer or issuer, value and currency; announced, signed and closed dates |
| **Fairness opinion** | Advising bank, opinion date, total fee and contingent fee, valuation methods (DCF, comparable companies, precedent transactions), implied value ranges |
| **Advisers** | Financial and legal advisers with their side (buy or sell) |
| **Private placements (Form D)** | Issuer, amount offered and sold, exemption, first-sale date, industry |
| **Provenance** | Form type, accession number, filing date and URL for every record |

<p align="center"><img src="../assets/public-filing-reader/pfr-record-card.png" alt="Fairness-opinion record (illustrative)" width="760" /></p>

## How it works

<p align="center"><img src="../assets/public-filing-reader/architecture.png" alt="Architecture: EDGAR to GitHub Actions to Postgres to Streamlit" width="900" /></p>

1. **Fetch.** A scheduled GitHub Actions job downloads only new filings of the forms in scope. It follows SEC fair-access rules: an identifying User-Agent and a capped request rate. Merger filings (DEFM14A, PREM14A, S-4, SC 14D9) are found and read through [edgartools](https://github.com/dgunning/edgartools), an open-source SEC library.
2. **Locate.** A fairness-opinion locator finds the "Opinion of <Bank>" sections and pulls quote-backed hints: adviser, fee, contingent fee, valuation methods and implied per-share ranges. It stops at the next major proxy section, so unrelated numbers never leak in.
3. **Route.** Structured forms (Form D, XBRL) go to deterministic parsers. Narrative filings (8-K, S-4, DEFM14A) go to an LLM extractor that must quote the passage each value comes from. A value without a matching quote is dropped.
4. **Decide.** Hit/skip rules from a written research methodology decide what counts as a reportable deal. The methodology comes from hands-on PE/VC and M&A research experience.
5. **Merge.** One deal appears in several filings (announcement 8-K, merger proxy, closing 8-K). They are linked to one transaction.
6. **Measure.** Every extractor version is scored against hand-labeled filings (precision and recall). Raw output is stored per version, so a new prompt can be re-scored without fetching anything again.

## Design decisions

| Decision | Why |
|---|---|
| Parsers before LLMs | Structured forms do not need a model, and code is cheaper, faster and fully repeatable |
| Quote-or-drop for LLM fields | Every number can be checked against the filing, so a model guess never reaches the database |
| Store raw extractor output | Lets prompt or parser changes be compared on the same filings |
| Public SEC data only | No scraping of paid news databases. Private cap tables are out of scope because they are not public |

## Status

| Milestone | State |
|---|---|
| EDGAR fetcher, storage schema, Form D parser, test suite | ✅ Built |
| Merger-filing discovery + fairness-opinion locator (edgartools) | ✅ Built, tested on synthetic proxy text |
| Validation against real filings | ⏳ Next |
| Hand-labeled accuracy harness | ⏳ In progress |
| Fairness-opinion LLM extractor (S-4, DEFM14A) | ⏳ In progress |
| Streamlit dashboard + public demo | Planned |

## Stack

Python · edgartools · GitHub Actions · PostgreSQL (Neon) · pytest · LLM extraction with quote checks · Streamlit

<sub>Visuals: explainer video built with <a href="https://www.remotion.dev">Remotion</a>; architecture diagram written in <a href="https://d2lang.com">D2</a>. Both are reproducible from scripts.</sub>
