"""Offline inbox-watch demo: the real collector + checklist with synthetic mail (no credentials).

Writes demo/watch.yaml and demo/ledger.csv, then prints the same lines `inbox-watch run` prints.
After this, `inbox-watch checklist -c demo/watch.yaml` renders the real checklist.
"""
from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

from inbox_watch.collector import run
from inbox_watch.config import load_config
from inbox_watch.models import Message

HERE = Path(sys.argv[1] if len(sys.argv) > 1 else "demo").resolve()
HERE.mkdir(parents=True, exist_ok=True)
for f in ("ledger.csv", "state.json"):
    (HERE / f).unlink(missing_ok=True)

(HERE / "watch.yaml").write_text(f"""watch_name: "Client requests"
timezone: "Asia/Manila"
first_run_baseline_utc: "2026-12-01T00:00:00Z"
state_path: {HERE / 'state.json'}
accounts:
  - {{id: gmail-main, provider: gmail_api, address: "me@gmail.example", client_id_env: X, client_secret_env: X, refresh_token_env: X}}
  - {{id: hotmail, provider: microsoft, address: "me@hotmail.example", tenant: consumers, client_id: "00000000-0000-0000-0000-000000000000", refresh_token_env: X}}
  - {{id: yahoo, provider: imap, host: imap.mail.yahoo.com, port: 993, address: "me@yahoo.example", password_env: X}}
rules:
  - {{id: key-client, from_domains: ["northpeak.example"], priority: P1}}
  - {{id: partners, from_domains: ["bluegate.example", "corvo.example"], priority: P2}}
  - {{id: invoices, subject_keywords: ["invoice"], priority: P3}}
exclude:
  from_contains: ["noreply", "no-reply", "newsletter"]
ledger: {{type: csv, path: {HERE / 'ledger.csv'}}}
""")


def m(acct, pid, mid, sender, name, subject, body, day, hour):
    return Message(account_id=acct, provider_id=pid, message_id_header=mid, from_addr=sender, from_name=name,
                   to=["me@example"], subject=subject, body_text=body,
                   received_utc=datetime(2026, 12, day, hour, tzinfo=timezone.utc), link=f"https://mail.example/{acct}/{pid}")


MAIL = {
    "gmail-main": [
        m("gmail-main", "g1", "<nda@np>", "marco@northpeak.example", "Marco Villanueva", "NDA for signature",
          "Please sign and return the NDA today so we can open the data room.", 7, 1),
        m("gmail-main", "g2", "<digest@x>", "newsletter@markets.example", "Markets Weekly", "Weekly digest",
          "Rates moved.", 7, 2),
        m("gmail-main", "g3", "<prop@bg>", "akira@bluegate.example", "Akira Tan", "Proposal: analytics retainer",
          "Sharing our proposal; can you confirm scope by Thursday?", 6, 3),
    ],
    "hotmail": [
        m("hotmail", "h1", "<nda@np>", "marco@northpeak.example", "Marco Villanueva", "NDA for signature",
          "Please sign and return the NDA today so we can open the data room.", 7, 1),  # same email, 2nd inbox
        m("hotmail", "h2", "<call@corvo>", "sofia@corvo.example", "Sofia Mendes", "Intro call next week?",
          "Open to a call next Tuesday?", 6, 9),
    ],
    "yahoo": [
        m("yahoo", "y1", "<inv42@acc>", "billing@studio.example", "Studio Billing", "Invoice INV-0042",
          "Invoice INV-0042 is due Dec 15.", 5, 4),
        m("yahoo", "y2", "<noreply@cal>", "no-reply@calendar.example", "", "Invitation: sync", "Automated", 5, 5),
    ],
}


class Offline:
    def __init__(self, account):
        self.account = account

    def collect(self, checkpoint, baseline):
        return MAIL[self.account.id], {"marker": 1}


cfg = load_config(HERE / "watch.yaml")
result = run(cfg, adapter_factory=lambda account: Offline(account))
for a in result.accounts:
    status = f"FAILED {a.error}" if a.error else "ok"
    print(f"{a.account_id}: fetched {a.fetched}, new matches {a.matched}, duplicates {a.duplicates}, {status}")
print(f"Total new matches: {result.matched}")
