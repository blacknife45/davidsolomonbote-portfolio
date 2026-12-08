<div align="center">

# inbox-watch

**Collects the emails that need action from several inboxes (Gmail, Outlook.com/Hotmail, Microsoft 365, Yahoo or any IMAP account) into one ledger, and turns them into a single prioritized checklist that links back to every email.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Providers](https://img.shields.io/badge/Gmail%20·%20Outlook%20·%20Yahoo%20·%20IMAP-supported-6366f1)
![CI](https://img.shields.io/badge/CI-passing-22c55e?logo=githubactions&logoColor=white)

<img src="../assets/inbox-watch/inbox-watch-demo.gif" alt="Terminal demo: collect from three inboxes, then render the P1–P4 checklist" width="820" />

<sub>Real CLI output on synthetic mail · <a href="../assets/inbox-watch/inbox-watch-demo.mp4">MP4 version</a></sub>

</div>

> [!NOTE]
> Source code is private. The demo runs the real collector and checklist offline, with synthetic messages instead of live sign-ins.

---

## The business problem

People who work across several clients or roles juggle several inboxes, and urgent requests get buried. Asking an AI assistant to "search my inbox" breaks down quickly: every provider searches differently, late-arriving or relabelled mail gets missed, the same email sent to two addresses shows up twice, and the AI ends up close to mailbox passwords.

## What it does

It splits the job in two:

- A small **collector** does the mechanical work: sign-in, finding new mail, applying your rules, removing duplicates. It writes one row per actionable email to a ledger (a Google Sheet, or a CSV for testing).
- An **AI reviewer**, or the built-in `checklist` command, reads only the ledger and produces the checklist. It never holds mailbox credentials.

In the demo, **7 new emails across 3 inboxes** became **4 checklist items**. The NDA sent to two inboxes counted once, and the newsletter and no-reply notice were skipped.

<p align="center"><img src="../assets/inbox-watch/checklist-terminal.png" alt="Rendered checklist with P1–P3 items and a Sources list" width="820" /></p>

## How it works

<p align="center"><img src="../assets/inbox-watch/architecture.png" alt="Architecture: inboxes to collector to ledger to AI reviewer to checklist" width="900" /></p>

## Design decisions

| Problem | Approach |
|---|---|
| Each provider has its own search, IDs and sign-in | One adapter per provider, one shared message model |
| Time-window searches miss late or relabelled mail | Native change markers: Gmail history IDs, Microsoft Graph delta links, IMAP UIDs |
| Same email in two inboxes | Stable de-duplication key plus the `Message-ID` header |
| One broken inbox blocks the rest | A checkpoint per account, so a failure retries next run without stopping the others |
| Credentials near AI prompts | Secrets stay in the scheduler's secret store. The AI reads only the sheet |
| Reviewing changes the mailbox | Read-only scopes, so nothing is marked as read |
| Priorities change | Each rule sets a starting level (P1–P4). You can override it in the ledger or by telling the reviewer, and the change is kept on later runs |

## Stack

Python · Gmail API · Microsoft Graph · IMAP · Google Sheets · GitHub Actions · pytest

<sub>Visuals: terminal recording built with <a href="https://playwright.dev">Playwright</a> from real CLI output (the VHS approach); diagram written in <a href="https://d2lang.com">D2</a>.</sub>
