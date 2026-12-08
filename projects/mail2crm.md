<div align="center">

# mail2crm

**Turns a company's inbox into clean, approved CRM records (contacts, companies, activity history and deal signals) ready for HubSpot, GoHighLevel or Salesforce.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-dashboard-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)
![Version](https://img.shields.io/badge/version-0.2-10b981)

<img src="../assets/mail2crm/mail2crm-demo.gif" alt="mail2crm demo: Export, Transform, Approve Import, run report" width="820" />

<sub>42-second demo of the real app on synthetic mail · <a href="../assets/mail2crm/mail2crm-demo.mp4">MP4 version</a></sub>

</div>

> [!NOTE]
> Source code is private. Everything shown runs on synthetic, fictional mail. A walkthrough is available on request.

---

## The business problem

Small firms keep their real relationship history in inboxes, not in their CRM. Moving it over by hand is slow and error-prone. Bulk "sync" tools have the opposite problem: they flood the CRM with newsletters, internal staff, no-reply senders and duplicates, and nobody checks the data before it lands.

## What it does

mail2crm reads mailboxes **read-only**, keeps an archive of everything it pulled, and builds import files that a person reviews and approves before anything reaches the CRM. It runs as three steps on one page:

| Step | What happens |
|---|---|
| **1 · Export** | Pulls only new mail since the last run (Microsoft Graph delta links, Gmail history, IMAP UIDs). Nothing is marked as read. |
| **2 · Transform** | Builds CRM entities with rules, with no AI required, then writes a review queue of anything uncertain. |
| **3 · Import** | Download the file, or approve it. Approval records the destination and the file's SHA-256, and a changed file must be approved again. |

In the demo run, 8 synthetic emails became **5 contact candidates, 3 companies, 7 activities and 3 deal signals**, with **3 fields flagged for review**. The newsletter and the no-reply calendar notice were filtered out.

## How it works

<p align="center"><img src="../assets/mail2crm/architecture.png" alt="Architecture: sources to archive to transform to approval to CRM files" width="900" /></p>

## The analysis it provides

| Output | What it tells you |
|---|---|
| **Contacts** | External people only, with name, title, phone, mobile, company and LinkedIn parsed from email signatures |
| **Engagement history** | First and last contacted, inbound vs outbound counts, last subject |
| **Companies** | Grouped by email domain, with contact counts and first/last contact |
| **Activities** | One timeline entry per email, linked to the contact |
| **Deal signals** | Emails that mention LOIs, term sheets, proposals or amounts, with the triggering quote |
| **Data-quality review** | Missing fields, odd name splits, and conflicting signature values. Conflicts are left blank, not guessed |
| **Opportunities & tasks** *(optional AI)* | Suggested deals and follow-ups, each backed by a word-for-word quote from the email |

## The transformation

| Canonical entity | HubSpot | GoHighLevel | Salesforce |
|---|---|---|---|
| Contacts + companies | Contacts & Companies (one file, linked by domain) | Contacts (tags + source) | Leads, or Accounts + Contacts |
| Activities | Notes, linked by email | n/a | n/a |
| Opportunities | Deals | Opportunities | Opportunities (Data Loader) |

Column mappings live in a config file, so another CRM (Pipedrive, Zoho, Attio) is added without code changes. Files are protected against spreadsheet-formula injection, saved as UTF-8 with BOM for Excel, and byte-identical when re-run on the same archive.

<p align="center"><img src="../assets/mail2crm/run-report-demo.png" alt="Run report with per-CRM files" width="760" /></p>

## Ways to run it

One-click web dashboard · command line · schedules (cron, Windows Task Scheduler, GitHub Actions) · HTTP API for n8n, Make or Zapier · Docker

## Stack

Python · FastAPI · SQLite · Microsoft Graph · Gmail API · IMAP · Docker · pytest · optional local (Ollama) or hosted LLMs

<sub>Visuals: demo recorded with <a href="https://playwright.dev">Playwright</a> + ffmpeg from a script that seeds synthetic mail; diagram written in <a href="https://d2lang.com">D2</a>.</sub>
