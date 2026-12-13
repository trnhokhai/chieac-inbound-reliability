# Acceptance cases and test plan

The **reference fixture** below is defined by the approved working **Project Brief v2.4**, not by the implementation. Week 1 only prepares samples and independently checks arithmetic. Week 2–6 must test the implementation against these expectations.

## Reference fixture: as-of 2027-01-08, all planned figures DIAPER-5 / each

| Planned ID | Status | Due | Valid receipt events | Expected output |
|---|---|---|---|---|
| DL-001 | confirmed | Jan 5 | 200 on Jan 4 + 100 on Jan 7 | Received 300, outstanding 200, partial overdue, not OTC |
| DL-002 | confirmed | Jan 7 | 250 on Jan 7 | Received 250, outstanding 0, completed on time, OTC success |
| DL-003 | pending | blank | none | Exclude 800 pledge from confirmed totals and denominators |
| no planned ID | n/a | n/a | WALK-001 35 HYGIENE-KIT / each on Jan 8 | Unplanned review; outside planned reconciliation |
| unknown planned ID | n/a | n/a | BADREF-001 references DL-999 on Jan 6 | Unknown expected ID; quarantine outside confirmed totals |

Expected confirmed due: **2 lines**, **750 planned DIAPER-5 each**, **550 valid matched received**, **200 outstanding**, due-line fill **550/750 = 73.33%**, OTC **1/2 = 50%**. No contribution from pending 800, walk-in 35, or unknown-ID 40.

## Future test matrix

| ID | Case / condition | Acceptance behavior | Target week |
|---|---|---|---|
| T01 | Correct sample as-of Jan 8 | 750/550/200, fill 73.33%, OTC 1/2; correct state by ID | W3–4 |
| T02 | Split receipts / out-of-order CSV lines | Sum events by ID, determine first completion date chronologically | W3 |
| T03 | Receipt duplicated by receipt ID | Count once at most; issue visible | W2–3 |
| T04 | Unknown nonblank expected ID | Quarantine; distinct from blank unplanned ID | W2–3 |
| T05 | Walk-in with blank expected ID | Retain in receipt review, exclude planned denominators | W2–3 |
| T06 | Matched receipt with wrong product/UOM | Quarantine; no guessed conversion | W2–3 |
| T07 | Receipt dated after as-of | Not counted early; retained for later review | W3 |
| T08 | Pending/canceled expected line | Visible, never overdue or eligible for OTC | W3–4 |
| T09 | Confirmed due today but incomplete | Due today, not overdue until next date | W3 |
| T10 | Completion on due date vs after | OTC true only on/before due date; distinguish late completed | W3–4 |
| T11 | Over-received E=100, R=130 | Outstanding 0, excess 30 visible; fill capped at 100 | W3–4 |
| T12 | Mixed products or `case`/`each`/`lb` | No meaningless summed quantities across groups | W2–4 |
| T13 | Zero eligible due lines | Rate N/A, denominator 0 stated | W4 |
| T14 | Missing/invalid date, duplicate expected ID, invalid qty | Clear row-level issue; not included silently | W2 |
| T15 | Input CSV/XLSX and blank/small files | Clear feedback; correct source row references | W2–5 |
| T16 | Same model in app vs export | Identical status, source refs, as-of date and units | W4–5 |
| T17 | One-click demo, public URL, mobile, export | End-to-end real hosted smoke test passes | W5–6 |
| T18 | User guide with screenshots, reproducible local test | Nontechnical instructions, new maintainer can reproduce sample | W5–6 |

## Week 1 gate status

- Fixed numerical fixture: **pass via independent stdlib checker**, if run successfully in this package.
- Data contract and template draft: **prepared**; integration validation pending Week 2.
- Nontechnical workflow review: **not performed yet**. No claim of external user approval.
- Public URL/production: **not built yet**.
