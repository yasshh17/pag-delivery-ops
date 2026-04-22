"""Seed data for the PAG Delivery Ops prototype.

Everything here is module-level constants — no logic, no mutation.
The app reads these once per rerun and derives everything else from them.
"""

# ---------------------------------------------------------------------------
# Workstreams — 7 streams tracked for the 8-week pilot.
# ---------------------------------------------------------------------------
WORKSTREAMS = [
    {
        "name": "Discovery & Workflow Mapping",
        "owner": "Ajaia SA / Client Ops Mgr",
        "status": "🟢",
        "pct": 80,
        "last_update": "2026-04-21",
        "notes": "Last clinician interview Wed; current-state map in review",
    },
    {
        "name": "Compliance, Legal & Privacy",
        "owner": "Ajaia QA Lead / Client Legal",
        "status": "🟡",
        "pct": 40,
        "last_update": "2026-04-20",
        "notes": "TCPA consent flow pending legal sign-off",
    },
    {
        "name": "Data & System Integrations",
        "owner": "Ajaia Integration Eng / Client IT",
        "status": "🟡",
        "pct": 30,
        "last_update": "2026-04-21",
        "notes": "Athena sandbox ETA Friday; write-path not yet tested",
    },
    {
        "name": "Conversation Design & KB",
        "owner": "Ajaia ConvDes / Clinical SME",
        "status": "🟢",
        "pct": 55,
        "last_update": "2026-04-19",
        "notes": "Intent taxonomy v1 approved (38 intents, 6 red-flag paths)",
    },
    {
        "name": "QA, Safety & Clinical Review",
        "owner": "Ajaia QA / Medical Director",
        "status": "🔴",
        "pct": 10,
        "last_update": "2026-04-18",
        "notes": "Medical Director not yet assigned — blocker",
    },
    {
        "name": "Change Mgmt & Training",
        "owner": "Ajaia Delivery Lead / Client Ops",
        "status": "🟢",
        "pct": 25,
        "last_update": "2026-04-20",
        "notes": "Training calendar drafted; SOPs in progress",
    },
    {
        "name": "Pilot Ops & Monitoring",
        "owner": "Ajaia Delivery Lead",
        "status": "🟢",
        "pct": 20,
        "last_update": "2026-04-21",
        "notes": "KPI dashboard scoped; on-call rota pending",
    },
]


# ---------------------------------------------------------------------------
# RAID log — Risks, Assumptions, Issues, Decisions.
# Score (severity * likelihood) is computed in the app, not stored here.
# ---------------------------------------------------------------------------
RAID = [
    # ---- Risks ----
    {
        "type": "Risk", "id": "R-01",
        "title": "TCPA consent flow undefined",
        "severity": 5, "likelihood": 4,
        "owner": "Compliance", "status": "Open",
        "mitigation": "Draft opt-in; legal review Wk 3; double opt-in for dormant leads",
        "date_raised": "2026-04-01",
    },
    {
        "type": "Risk", "id": "R-02",
        "title": "EHR slot-write race conditions",
        "severity": 4, "likelihood": 3,
        "owner": "Integration", "status": "Open",
        "mitigation": "Hold-and-confirm 2-phase booking with 10-min TTL",
        "date_raised": "2026-04-01",
    },
    {
        "type": "Risk", "id": "R-03",
        "title": "Agent hallucinates clinical guidance",
        "severity": 5, "likelihood": 3,
        "owner": "ConvDes", "status": "Open",
        "mitigation": "Hard scope ('cannot give medical advice'); response filter; escalation",
        "date_raised": "2026-04-01",
    },
    {
        "type": "Risk", "id": "R-04",
        "title": "Emergency-escalation gap (patient reports urgent symptoms)",
        "severity": 5, "likelihood": 2,
        "owner": "Clinical + ConvDes", "status": "Open",
        "mitigation": "Red-flag intent detection; 911 message; human handoff <60s",
        "date_raised": "2026-04-01",
    },
    {
        "type": "Risk", "id": "R-05",
        "title": "Lead list hygiene — wrong numbers, opted-out",
        "severity": 4, "likelihood": 4,
        "owner": "Client CRM Admin", "status": "Open",
        "mitigation": "Pre-flight validation; suppression list enforced pre-send",
        "date_raised": "2026-04-01",
    },
    {
        "type": "Risk", "id": "R-06",
        "title": "Clinician/front-desk resistance",
        "severity": 3, "likelihood": 4,
        "owner": "Change Mgmt", "status": "Open",
        "mitigation": "Co-design sessions; shadow mode Wk 1 of pilot",
        "date_raised": "2026-04-01",
    },
    # ---- Assumptions ----
    {
        "type": "Assumption", "id": "A-01",
        "title": "Athena sandbox available by Wk 2",
        "severity": 3, "likelihood": 3,
        "owner": "Client IT", "status": "Open",
        "mitigation": "Escalate Wk 2 Friday if not delivered",
        "date_raised": "2026-04-01",
    },
    {
        "type": "Assumption", "id": "A-02",
        "title": "English-only pilot scope approved",
        "severity": 2, "likelihood": 2,
        "owner": "Client Ops", "status": "Open",
        "mitigation": "Confirmed verbally; need written sign-off",
        "date_raised": "2026-04-01",
    },
    # ---- Issues ----
    {
        "type": "Issue", "id": "I-01",
        "title": "Medical Director not assigned to QA review",
        "severity": 4, "likelihood": 5,
        "owner": "Client COO", "status": "Open",
        "mitigation": "Raised Wk 1; owner commits by Wk 2",
        "date_raised": "2026-04-01",
    },
    {
        "type": "Issue", "id": "I-02",
        "title": "CRM API rate limits unclear",
        "severity": 3, "likelihood": 3,
        "owner": "Client IT", "status": "Open",
        "mitigation": "Request documentation; throttle integration layer",
        "date_raised": "2026-04-01",
    },
    # ---- Decisions ----
    {
        "type": "Decision", "id": "D-01",
        "title": "SMS-only vs SMS+voice for pilot",
        "severity": 3, "likelihood": 3,
        "owner": "Client + Ajaia", "status": "Pending",
        "mitigation": "Recommend SMS-only (TCPA voice complexity); decision Wk 2",
        "date_raised": "2026-04-01",
    },
    {
        "type": "Decision", "id": "D-02",
        "title": "Pilot specialty scope (Primary Care vs Primary Care + ENT)",
        "severity": 3, "likelihood": 3,
        "owner": "Client", "status": "Pending",
        "mitigation": "Recommend Primary Care only for pilot",
        "date_raised": "2026-04-01",
    },
]


# ---------------------------------------------------------------------------
# Launch-readiness checklist, grouped by gate category.
# Each entry is (item_label, done_bool).
# ---------------------------------------------------------------------------
CHECKLIST = {
    "Compliance": [
        ("BAA executed with model provider", True),
        ("TCPA consent flow documented & approved", False),
        ("HIPAA risk assessment complete", False),
        ("Data-flow diagram reviewed by Privacy Officer", False),
        ("PHI minimization patterns agreed", False),
    ],
    "Technical": [
        ("EHR sandbox connectivity verified (read)", True),
        ("Booking write-back tested with 50 synthetic leads", False),
        ("Hold-and-confirm flow tested end-to-end", False),
        ("Human-handoff path tested <60s", False),
        ("Audit trail + logging verified", False),
        ("Kill-switch / rollback tested in sandbox", False),
    ],
    "Clinical": [
        ("Red-flag intent list approved by Medical Director", False),
        ("Agent responses sampled and reviewed for safety", False),
        ("Escalation paths validated by clinical SME", False),
    ],
    "Ops": [
        ("Front-desk SOP for handoffs documented", True),
        ("On-call rotation for pilot defined", False),
        ("Daily ops report template finalized", False),
        ("KPI dashboard live", False),
    ],
}


# ---------------------------------------------------------------------------
# Go/No-Go gate thresholds (percent complete required per category).
# Clinical is 100 because patient safety is non-negotiable.
# ---------------------------------------------------------------------------
GATE_THRESHOLDS = {
    "Compliance": 100,
    "Technical": 80,
    "Clinical": 100,
    "Ops": 75,
}
