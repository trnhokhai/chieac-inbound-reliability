# Inbound Delivery & Supply Reliability Tracker

**ChiEAC Project #2 — Week 1 discovery baseline (prepared December 12, 2026)**

A proposed **free, public, noncommercial** decision-support tool for nonprofits and community-serving organizations distributing essential goods. Receiving volunteers and operations coordinators will compare expected incoming supplies with physical receipt events, see which confirmed lines require attention, and export a concise follow-up list. The application is **not built yet**; these files are Week 1 planning and test artifacts.

## Intended users and decisions

- **Receiving volunteer:** Was this planned? What actually arrived? Does the receiving record need correction?
- **Operations/program coordinator:** Which *confirmed* planned inbound deliveries are incomplete or overdue as of the review date? Which items need follow-up?
- **Community program lead:** Which supply reliability measures can be stated accurately, and which data are missing or uncertain?

This tool is a lightweight inbound-reconciliation companion, **not** a warehouse management system, donor CRM, or household-intake app. Community members receiving goods benefit indirectly and should not enter personal data here.

## Five-step workflow

1. Open public synthetic Demo Mode **or** download two simple CSV/XLSX templates.
2. Record expected supply line IDs and separately record physical receipt event IDs (including unplanned arrivals).
3. Upload files and review rejected, duplicated, unmatched, and unplanned records.
4. Select an as-of date to review fulfilled, incomplete, overdue, and unexpected receipts. A pending pledge is **not** confirmed supply.
5. Download the follow-up list; staff verifies issues and decides what to do offline. No automated donor messages.

## Start here

Open `START_HERE.txt` for the Windows copy steps (no PowerShell required) and `docs/WEEK1_PROGRESS.md` for the checkpoint status. The first three checkpoints were accepted as a **design baseline**; technical foundation and external review are **not yet complete**.

## Week 1 artifacts

- `docs/WEEK1_DISCOVERY.md` — audience, task stories, in/out scope, review questions.
- `docs/DATA_DICTIONARY.md` — fields, data types, validation and reconciliation semantics.
- `docs/DECISIONS.md` — explicit choices and remaining open decisions.
- `docs/ACCEPTANCE_CASES.md` — fixtures and Week 2–6 test matrix.
- `data/templates/*.csv` — editable headers with no personal information.
- `data/sample/*.csv` — **SYNTHETIC ONLY**, fixed 750 / 550 / 200 example plus distinct unexpected and unresolved receipts.
- `data/sample/reference_expected.json` — independent reference results for later software tests.
- `scripts/check_week1_fixture.py` — standard-library independent check of the fixed sample arithmetic. It is **not** the production reconciliation engine.

## Check the reference case (optional)

```bash
python scripts/check_week1_fixture.py
```

Expected: **750 confirmed planned; 550 valid matched received; 200 outstanding; due-line fill 73.33%; on-time complete 1/2 (50%)** at `2027-01-08`, for product `DIAPER-5`, unit `each`. The pending 800-unit pledge is excluded; an unsolicited receipt and unknown-ID receipt remain visible but do not alter these totals.

## Planned app (not implemented yet)

Week 2: CSV/XLSX ingestion and quality rules. Week 3: reconciliation and statuses. Week 4: metrics/action queue. Week 5: Streamlit UI and illustrated guide draft. Week 6: free public release, QA, written guide and handoff. Week 7: fixes-only buffer.

Suggested technical stack: Python, pandas, openpyxl, Streamlit, pytest. No paid hosting, authentication, persistent database, third-party data feeds or sensitive personal records in the first release. Week 1 checks use Python standard library only.

## Privacy and evidence boundaries

Never upload beneficiary names, contact details, health data, confidential donor details, or internal nonpublic inventory files to a public app. User uploads, if implemented, are processed on a third-party host; document this in the released app. Synthetic examples **are not verified field results or real-world nonprofit adoption**.

## Stewardship / project status

Prepared for the ChiEAC fellowship as an initial implementation baseline. Product scope and source stewardship remain subject to ChiEAC/Benjamin's review. **No deployment, production-ready application, field pilot, validated user study, or open-source license approval is claimed.** Confirm repository ownership, license and public hosting account with ChiEAC before public release. The fellow's indefinite hosting/support is not assumed.
