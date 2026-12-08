---
marp: true
title: David Solomon · Data & Workflow Automation Portfolio
description: Four projects that turn SEC filings, inboxes and spreadsheets into clean, checked data.
paginate: true
size: 16:9
style: |
  section { background: #0b1220; color: #e6edf7; font-family: Inter, "Helvetica Neue", Arial, sans-serif; padding: 56px 72px; }
  h1, h2 { color: #fff; } h1 { font-size: 58px; } h2 { font-size: 40px; margin-bottom: 8px; }
  strong { color: #2dd4bf; } em { color: #fbbf24; font-style: normal; }
  a { color: #2dd4bf; } p, li { font-size: 25px; line-height: 1.45; }
  .kick { color: #2dd4bf; font-size: 18px; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; }
  .dim { color: #8ea0bd; } .row { display: flex; gap: 36px; align-items: center; }
  .row img { border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,.45); }
  .stat { font-size: 64px; font-weight: 800; color: #4ade80; line-height: 1; }
  table { font-size: 21px; } th { background: #111a2e; color: #fff; } td { background: #0f1728; }
  section::after { color: #8ea0bd; }
  code { background: #111a2e; color: #e6edf7; }
---

<div class="kick">Portfolio · 2026</div>

# David Solomon
## Data & Workflow Automation · Analytics Engineering

<p class="dim">I turn messy sources (SEC filings, inboxes, company spreadsheets) into clean, checked data people can act on.</p>

**SQL · dbt · BigQuery · Python · Apps Script · Power Automate**

<p class="dim">Open to full-time (exclusive) · contract · part-time project work · US & EU client experience</p>

---

<div class="kick">What clients get</div>

## Manual workflows, turned into reliable pipelines

| You have… | I build… |
|---|---|
| Analysts copying numbers out of long filings | A daily extractor with a source link for every value |
| Relationship history stuck in inboxes | Reviewed, approved CRM import files |
| Several inboxes and missed requests | One prioritized checklist across all of them |
| Product data in spreadsheets with silent errors | A read-only checker that flags each bad record and why |

<p class="dim">Background: PE/VC and M&A research, then sole analyst at a US fintech. Now an independent contractor in data & workflow operations, with US and EU client experience.</p>

---

<div class="kick">Project 1 · SEC EDGAR</div>

## Public Filing Reader

<div class="row">
<img src="../assets/public-filing-reader/pfr-record-card.png" width="620" />
<div>

- Reads EDGAR **every morning** (edgartools)
- Extracts deals and *fairness opinions*: bank, fee, valuation methods, value ranges
- Parsers first, then an LLM that **must quote its source**
- Scored against hand-labeled filings

</div>
</div>

<p class="dim">Python · edgartools · GitHub Actions · Postgres · Streamlit · record shown is illustrative</p>

---

<div class="kick">Project 1 · How it works</div>

## One automated run, every value traceable

![w:1120](../assets/public-filing-reader/architecture.png)

<p class="dim">Raw extractor output is stored per version, so a new prompt is re-scored without re-fetching. Deals seen in several filings are merged into one record.</p>

---

<div class="kick">Project 2 · CRM data</div>

## mail2crm

<div class="row">
<img src="../assets/mail2crm/pipeline-approved.png" width="640" />
<div>

- **Export** read-only from Outlook, Gmail, IMAP, PST
- **Transform** into contacts, companies, activities, deal signals
- **Approve** the exact file (SHA-256 receipt)
- HubSpot · GoHighLevel · Salesforce

</div>
</div>

<p class="dim">Demo run: 8 synthetic emails → 5 contacts, 3 companies, 3 deal signals, 3 fields flagged for review</p>

---

<div class="kick">Project 2 · How it works</div>

## Nothing reaches the CRM without review

![w:1120](../assets/mail2crm/architecture.png)

<p class="dim">Newsletters, no-reply and internal staff are filtered out. Conflicting signature values are left blank, not guessed. Formula injection is neutralized.</p>

---

<div class="kick">Project 3 · Data quality</div>

## Spreadsheet Product Checker

<div class="row">
<img src="../assets/spreadsheet-product-checker/checker-flags.png" width="620" />
<div>

<div class="stat">98/101</div>
<p>planted errors caught</p>

- Precision **1.000**, recall **0.970**
- Infer the layout, confirm with Y/N
- Never modifies the sheet

</div>
</div>

<p class="dim">Python · DuckDB · Streamlit · regression gate in CI (precision ≥ 0.98, recall ≥ 0.95)</p>

---

<div class="kick">Project 4 · Inbox automation</div>

## inbox-watch

<div class="row">
<img src="../assets/inbox-watch/checklist-terminal.png" width="660" />
<div>

- Gmail · Outlook.com · Microsoft 365 · Yahoo · IMAP
- De-duplicates across inboxes
- **P1–P4** checklist with a source link per item
- The AI reads a sheet, never a mailbox

</div>
</div>

<p class="dim">Demo: 7 new emails across 3 inboxes → 4 actions; 1 cross-inbox duplicate and 2 automated emails skipped</p>

---

<div class="kick">How I work</div>

## Principles behind every project

- **Business problem first.** Start from a workflow someone does by hand today
- **Deterministic first, AI second.** LLMs only for fuzzy text, always with a quote
- **Measured accuracy.** Answer keys, precision/recall, regression gates
- **Read-only by default.** Sources are never modified
- **Human approval gates.** Nothing is imported or sent without an explicit yes

---

<div class="kick">Let's talk</div>

# Have a workflow that eats hours every week?

## I'll map it, automate it, and measure it.

Open to **full-time (exclusive) employment**, **contract** roles, or **part-time, flexible project-based** work. Experience with **US and EU clients**.

**github.com/blacknife45**

<p class="dim">Code for these projects is private. Walkthroughs and code reviews are available on request.</p>
