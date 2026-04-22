# PAG Delivery Ops

Lightweight internal delivery-ops tool for Ajaia's **Patient Acquisition &
Growth Agent (PAG Agent)** engagement — an AI agent that engages inbound and
dormant leads via SMS, answers questions, and books appointments into provider
calendars for a hospital client.

This Streamlit app tracks launch readiness for the 8-week pilot: workstream
health, a RAID log, a launch-readiness checklist with a Go/No-Go gate, and a
weekly status generator.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Streamlit will open the app in your browser (default: http://localhost:8501).

## Tabs

- **Workstream Health** — 7 workstreams with owner, RAG status, % complete,
  last update, and notes. KPI tiles and a status filter at the top.
- **RAID Log** — Risks, Assumptions, Issues, Decisions with auto-computed
  `Score = Severity × Likelihood`. Sorted by score, filterable by type, rows
  highlighted when score ≥ 12 (yellow) or ≥ 15 (red).
- **Launch Readiness** — Grouped checklist (Compliance / Technical / Clinical /
  Ops) with per-category progress bars and a Go/No-Go gate panel evaluated
  against category-specific thresholds.
- **Weekly Status** — Form pre-filled with realistic Week-3 content; generates
  a formatted Markdown status update that can be previewed and downloaded.

## Data

All data in this prototype is **static seed data** defined in `data/seed.py` —
there is no database, no persistence, and no write-back. Any interaction with
the app (filters, form submissions) is ephemeral to the current session.

This is intentional: the tool exists to demonstrate what a real delivery-ops
surface would look like for this kind of engagement, not to store state.

## Next steps if productionized

- **Backing store**: move the seed data into Postgres (or Supabase) with
  row-level permissions, so Ajaia and the client see appropriate subsets.
- **Notion / Airtable sync**: bidirectional sync for the RAID log and
  readiness checklist so PMs can edit in their tool of choice and the app
  remains the aggregated view.
- **Auth**: SSO (Okta / Google Workspace) with role-based access — at minimum
  Ajaia Delivery vs. Client Stakeholder views.
- **Real-time EHR status**: replace the Integrations row's static % with a live
  health signal (sandbox reachability, last successful write, error rate) pulled
  from the integration layer.
- **Weekly status automation**: persist submitted status updates, email to the
  stakeholder list, and diff against the prior week.
- **Audit trail**: every checklist flip and RAID state change logged with
  actor + timestamp (required for HIPAA/compliance evidence).

## File layout

```
pag-delivery-ops/
├── app.py                # Streamlit app — 4 tabs, helpers
├── data/
│   ├── __init__.py
│   └── seed.py           # WORKSTREAMS, RAID, CHECKLIST, GATE_THRESHOLDS
├── requirements.txt
├── README.md
└── .gitignore
```
