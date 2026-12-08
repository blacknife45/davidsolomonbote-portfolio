<div align="center">

# David Solomon

### Data & Workflow Automation · Analytics Engineering

I turn messy sources (SEC filings, inboxes, company spreadsheets) into clean, checked data people can act on.<br/>
Background in PE/VC and M&A research. Based in the Philippines, with experience working remotely for **US and EU clients**.

**Open to:** full-time (exclusive) employment · contract roles · part-time, flexible project-based work

![SQL](https://img.shields.io/badge/SQL-dbt%20·%20BigQuery-4285F4?logo=googlebigquery&logoColor=white)
![Python](https://img.shields.io/badge/Python-pipelines%20·%20apps-3776AB?logo=python&logoColor=white)
![Automation](https://img.shields.io/badge/Automation-Apps%20Script%20·%20Power%20Automate-10b981)
![Open to](https://img.shields.io/badge/Open%20to-full--time%20·%20contract%20·%20part--time-f59e0b)

**[▶ View the portfolio presentation](https://blacknife45.github.io/davidsolomonbote-portfolio/presentation/)**

</div>

---

## Projects

<table>
<tr>
<td width="50%" valign="top">

### [Public Filing Reader](projects/public-filing-reader.md)
<a href="projects/public-filing-reader.md"><img src="assets/public-filing-reader/pfr-explainer.gif" alt="Public Filing Reader" /></a>

Daily extraction of SEC deal data, including **fairness opinions** (bank, fee, valuation methods, value ranges), with a source link for every value.

`Python` `edgartools` `GitHub Actions` `Postgres` `LLM` `Streamlit`

</td>
<td width="50%" valign="top">

### [mail2crm](projects/mail2crm.md)
<a href="projects/mail2crm.md"><img src="assets/mail2crm/mail2crm-demo.gif" alt="mail2crm" /></a>

Inbox → approved CRM records for HubSpot, GoHighLevel and Salesforce. Read-only export, rule-based transform, human approval gate.

`Python` `FastAPI` `Microsoft Graph` `Gmail API` `Docker`

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [Spreadsheet Product Checker](projects/spreadsheet-product-checker.md)
<a href="projects/spreadsheet-product-checker.md"><img src="assets/spreadsheet-product-checker/checker-explainer.gif" alt="Spreadsheet Product Checker" /></a>

ERP-style data quality for companies on spreadsheets. **98 of 101** planted errors caught, zero false alarms.

`Python` `DuckDB` `Streamlit` `pytest`

</td>
<td width="50%" valign="top">

### [inbox-watch](projects/inbox-watch.md)
<a href="projects/inbox-watch.md"><img src="assets/inbox-watch/inbox-watch-demo.gif" alt="inbox-watch" /></a>

Many inboxes → one prioritized checklist (P1–P4) with a link to every email. The AI never touches mailbox credentials.

`Python` `Gmail API` `Graph` `IMAP` `Google Sheets`

</td>
</tr>
</table>

---

## How I build

| Principle | In practice |
|---|---|
| **Business problem first** | Every project starts from a workflow someone does by hand today |
| **Deterministic first, AI second** | Rules and parsers handle structured data. LLMs only handle fuzzy text, and must quote their source |
| **Measured accuracy** | Extractors are scored against labeled or planted-error answer keys, with regression gates in CI |
| **Read-only by default** | Mailboxes, filings and spreadsheets are never modified |
| **Human approval gates** | Nothing is imported, sent or merged without an explicit approve step |

> Source code for these projects is private. The pages above explain each one; walkthroughs and code reviews are available on request.

## Work with me

Available for **full-time (exclusive) employment**, **contract** roles, or **part-time, flexible project-based** contracts. I've worked with **US and EU clients** across fintech, private markets research and operations.

GitHub [@blacknife45](https://github.com/blacknife45) · [Portfolio deck](https://blacknife45.github.io/davidsolomonbote-portfolio/presentation/) · [PDF](presentation/portfolio.pdf)
