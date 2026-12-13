# Week 1 — Community receiving discovery and scope

**Status: Draft for review, December 12, 2026.** Source: ChiEAC Project Brief v2.4, Week 1 (Dec 7–13). The project is community-serving, free/public by design. No external nonprofit has yet confirmed this exact workflow.

## 1. Receiving-shift scenario

A small essentials distribution program receives donated diaper and hygiene supplies. A coordinator tracks confirmed commitments in a shared spreadsheet. A volunteer records physical arrivals in a second sheet, sometimes in installments or without prior notice. At shift change, the coordinator wants to find incomplete confirmed deliveries, correct questionable records and follow up on outstanding supplies. A pledge with status `pending` is not inventory or an overdue obligation. A walk-in donation is received supply but **not** proof a promised line was fulfilled.

## 2. Primary user roles and decisions

| Role | Question at receiving time | Required product behavior |
|---|---|---|
| Receiving volunteer | What actually arrived, including surprise drop-offs? | Simple receipt template; traceable receipt ID/date/product/UOM/quantity; unplanned intake stays visible. |
| Operations/program coordinator | Which confirmed expected lines are partial, overdue, or data errors? | As-of reconciliation and a follow-up queue with original references. |
| Nonprofit/program lead | How much of confirmed due supply was received on time? | Defined, auditable KPI by product+unit; explicit exclusions; no false overall total of unlike units. |

People receiving aid are **indirect beneficiaries**, not system users. Never collect their individual details.

## 3. Five-step user journey

1. **Start:** Public demo and downloadable spreadsheet templates. Plain-language privacy note.
2. **Prepare:** Enter one stable `expected_line_id` for each planned *item line* and a unique `receipt_line_id` for each arrival event. One planned line can have multiple receipt events.
3. **Validate:** Reject/quarantine duplicate IDs, bad quantities and unresolvable references; show source row and repair suggestion. Preserve unplanned donations separately.
4. **Review:** Set an as-of date. See confirmed vs pending supply, outstanding units and reasoned follow-up by line. No silent matching by donor name/date.
5. **Export:** Download reconciliation and actionable issues to continue work in the team's existing offline processes.

## 4. Scope lock

### Must deliver

- CSV and XLSX uploads, downloadable templates, complete synthetic demo and clear repair feedback.
- Exact-ID matching, split receipts and complete/late/incomplete states by as-of date.
- Separate review of genuinely unplanned receipts (blank expected ID) and unresolved reference errors (nonblank unknown ID).
- Explainable due-line fill and on-time-complete measures with the eligible denominator and exclusions.
- Follow-up queue and downloadable CSV, no automated messages.
- Usable free public Streamlit release, regression tests, clear privacy notice, illustrated written user guide, and handoff.

### Deliberately excluded

Full inventory/stock ledger, customer/household intake, food safety/expiration workflows, vendor ratings, donor contact management, donations/payment collection, ERP API integrations, login, saved user data, ML/AI predictions, commercial deployments.

## 5. Reality check against existing tools

Tools such as Human Essentials already support inventory and distribution management for essentials banks. Our separate intended job is to **compare scheduled inbound items with actual receipt events and create a reliable follow-up list for teams using spreadsheets**. The distinction is a *design hypothesis*, not a verified unmet market need. Validate it with a nonprofit receiving volunteer/coordinator if feasible; document feedback truthfully.

## 6. Questions for the first real nonprofit reviewer (optional; do not invent answers)

1. Do you record promised incoming donations separately from physically received items? In what format?
2. Can donations arrive in multiple batches or without prior notice? How are they recorded?
3. Which follow-up decision currently takes the most manual effort?
4. Can a volunteer produce one stable line ID and one receipt event ID in Excel without an ERP?
5. Would a CSV follow-up export be useful, or would staff need a simpler printable view?

If no reviewer replies during Week 1, retain the assumptions and mark user validation **open**, not passed.

## 7. Week 1 acceptance review

| Requirement | Evidence | Status |
|---|---|---|
| Identifiable primary users and 5-step flow | This document | Ready for review |
| Planned + unplanned data contracts | Data dictionary and templates | Prepared |
| 750 / 550 / 200 confirmed arithmetic | Fixed synthetic fixture plus reference checker | Checked programmatically |
| Narrow scope with explicit exclusions | Section 4 and decision log | Proposed/locked internally |
| Nontechnical reviewer understands journey | Reviewer notes | **Pending external/nontechnical review** |
| Benjamin scope feedback, if provided | Email response / decision record | **Pending; no response inferred** |
| Remote GitHub repository created | Repository URL | **Pending: local repo skeleton prepared only** |

**Gate decision:** Design package ready to review and import into a new repo. Do not claim full Week 1 gate passed until the reviewer / remote repository steps are actually completed or explicitly deferred with a recorded reason.
