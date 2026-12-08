<div align="center">

# Spreadsheet Product Checker

**An ERP-style quality and analytics layer for companies that still run on Google Sheets or Excel. It learns how the sheet is laid out, flags bad records with reasons, and never changes the original file.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-analytics-FFF000?logo=duckdb&logoColor=black)
![Streamlit](https://img.shields.io/badge/Streamlit-app-FF4B4B?logo=streamlit&logoColor=white)
![Precision](https://img.shields.io/badge/precision-1.000-22c55e)
![Recall](https://img.shields.io/badge/recall-0.970-22c55e)

<img src="../assets/spreadsheet-product-checker/checker-explainer.gif" alt="Explainer: flagged rows, Y/N setup, measured results" width="820" />

<sub>27-second explainer · <a href="../assets/spreadsheet-product-checker/checker-explainer.mp4">MP4 version</a> · rows shown are illustrative</sub>

</div>

> [!NOTE]
> Source code is private. Results below are from the project's synthetic test dataset. A live app walkthrough is available on request.

---

## The business problem

Most small and mid-size companies still keep product and inventory data in spreadsheets, and a full ERP is expensive. Errors pile up quietly: duplicate SKUs, expiry dates earlier than manufacture dates, the same supplier spelled three ways, a cost typed ten times too high. Pivot tables don't catch any of these.

## What it does

<p align="center"><img src="../assets/spreadsheet-product-checker/checker-flags.png" alt="Flagged rows with reasons (illustrative)" width="760" /></p>

1. **Infer, then confirm.** The profiler finds the ID column and guesses each column's type and role from its values. For example, mostly past dates suggest a manufacture date and mostly future dates an expiry date. It then asks short Y/N questions and saves the answers as a per-company config.
2. **Check.** A rules engine flags each problem record with its reason.
3. **Analyze.** A DuckDB layer groups by any dimension (SKU, supplier, category) or date grain, going beyond the company's existing pivots.

| Check family | Examples |
|---|---|
| Identifiers | Duplicate, blank or malformed IDs |
| Dates | Expiry before manufacture, expired stock, impossible dates, DD/MM vs MM/DD ambiguity, Excel serial dates |
| Values | Cost outliers within the same supplier or category, mixed currencies or units |
| Consistency | Same SKU with different names, near-duplicate supplier names |

## Measured results

<p align="center"><img src="../assets/spreadsheet-product-checker/checker-results.png" alt="98 of 101 planted errors caught; precision 1.000, recall 0.970" width="760" /></p>

Tested on a synthetic 500-row product sheet with **101 planted errors** and an answer key:

| Metric | Result |
|---|---|
| Precision | **1.000** (no false alarms) |
| Recall | **0.970** (98 of 101 caught) |

The 3 misses were cost outliers just under the detection threshold. The threshold was deliberately left alone so it isn't tuned to this one dataset. A regression test fails the build if precision drops below 0.98 or recall below 0.95, and another test confirms the source file is never modified. A second random seed also passes.

## How it works

<p align="center"><img src="../assets/spreadsheet-product-checker/architecture.png" alt="Architecture: spreadsheet to profiler to confirmation to checks and analytics" width="900" /></p>

## Roadmap

- Live read-only Google Sheets connection (Excel 365 after)
- Snapshot comparison against the previous version of the sheet
- AI only for fuzzy cases (unusual headers, supplier-name clustering), with the rule-based result as the fallback
- Public demo on Streamlit Community Cloud

## Stack

Python · DuckDB · Streamlit · pytest · Google Sheets API (planned)

<sub>Visuals: explainer built with <a href="https://www.remotion.dev">Remotion</a>; diagram written in <a href="https://d2lang.com">D2</a>.</sub>
