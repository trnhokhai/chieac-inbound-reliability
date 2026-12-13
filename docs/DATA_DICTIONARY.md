# Data dictionary (Week 1 draft)

**Audience:** spreadsheet users at nonprofit and community-serving essentials distribution organizations. **No personal or confidential data.** Every input row is traceable to original file and row number during later ingestion. Date format `YYYY-MM-DD`; quantities are *positive* numeric values; `product_code` + `unit_of_measure` jointly define the goods quantity dimension. No silent conversion between `case`, `each`, `lb` or products.

## A. Expected deliveries — `expected_deliveries.csv`

One row per planned **item line**, not per donor, delivery vehicle or entire donation drive.

| Column | Required | Allowed type / values | Validation & meaning |
|---|---|---|---|
| `expected_line_id` | Yes | Unique, nonblank text; e.g. `DL-001` | ID must not recur on another expected item row; receipts link exactly by this ID. |
| `source_name` | Yes | Nonsensitive short label | Use a generic organization/drive label, not donor names or contact data. |
| `source_type` | Yes | `donation`, `purchase` | Donation-first design; purchase is a compatible extension. |
| `commitment_status` | Yes | `pending`, `confirmed`, `canceled` | `pending` and `canceled` never become overdue or eligible for due-line metrics. |
| `expected_date` | For confirmed | Date `YYYY-MM-DD`; otherwise blank permitted | Needed to assess due/overdue/on-time. No fabricated dates. |
| `product_code` | Yes | Nonblank uppercase identifier | Product/size encoded when meaningful, e.g. `DIAPER-5`, `HYGIENE-KIT`. |
| `unit_of_measure` | Yes | Nonblank explicit unit; e.g. `each`, `case`, `lb` | Quantities never combined across different UOMs. |
| `expected_quantity` | Yes | Positive numeric | E for a planned line, within one product/UOM. |
| `notes` | No | Optional nonsensitive text | No private donor/person details. |

## B. Actual receipts — `actual_receipts.csv`

One row per distinct **physical receipt event**, including several receipts linked to the same expected line.

| Column | Required | Allowed type / values | Validation & meaning |
|---|---|---|---|
| `receipt_line_id` | Yes | Unique nonblank text | Duplicate IDs must not be counted twice, even if row data differs. |
| `expected_line_id` | Conditional | Known planned ID, or blank **only** for genuinely unsolicited goods | Nonblank unknown IDs are unresolved reference errors, **not** walk-in donations. |
| `receipt_date` | Yes | Date `YYYY-MM-DD` | Only records at or before the as-of date count in its snapshot. |
| `product_code` | Yes | Nonblank uppercase identifier | Must equal matched expected line's code exactly. |
| `unit_of_measure` | Yes | Explicit nonblank unit | Must equal matched line; no silent conversion. |
| `received_quantity` | Yes | Positive numeric | Physically received quantity for this event. |
| `receipt_reference` | No | Short local non-sensitive ID | Batch/shift reference; not personally identifying. |
| `notes` | No | Optional nonsensitive text | No private contact data. |
| `source_label` | No | Generic source label | Useful for unplanned goods; optional. |

## C. Reference as-of semantics

At review date `D` for confirmed line with expected amount `E`:

- `R(D)` = sum of valid, exactly matched receipt quantities dated **on or before** D; no duplicates or mismatched product/UOM.
- `outstanding(D)` = `max(E - R(D), 0)`.
- `over_received(D)` = `max(R(D) - E, 0)`; show separately, and credit only `min(E,R(D))` to fill metrics.
- Completion date = first receipt date that makes cumulative **valid** matched receipts ≥ E; later extras do not change it.
- Due line = confirmed line with a definite expected date ≤ D. Lines pending/canceled are visible but excluded from due-line KPI denominators.
- Due-line fill rate for a **single product + unit group** = `sum(min(E,R(D))) / sum(E)` across eligible due lines.
- On-time & complete (OTC) = `# eligible confirmed due lines completed by original expected date / # eligible confirmed due lines`. Display `n/N` and percentage; it is *not* a donor score or purchase-order OTIF metric.
- Overdue outstanding = `sum(outstanding(D))` of confirmed lines with expected date **strictly earlier** than D, grouped by product/UOM.

**No meaningful grand-total units across unlike goods.** Any aggregate across products must show clearly that it is a *count of lines* or a same-unit quantity, not a physically interchangeable unit total.

## D. Exception taxonomy (Week 2 implementation contract)

| Code | Description | Count toward confirmed receipts? | Staff response |
|---|---|---|---|
| `UNPLANNED_RECEIPT` | Blank `expected_line_id` for a genuine walk-in | No | Review and record as received goods, not a missed planned delivery. |
| `UNKNOWN_EXPECTED_ID` | Nonblank reference not found in expected lines | No | Correct reference or investigate; don't guess a match. |
| `DUPLICATE_RECEIPT_ID` | Reused `receipt_line_id` | No for duplicates | Correct ID/verify original event. |
| `PRODUCT_MISMATCH` | Receipt code differs from planned line | No | Review item labeling and record. |
| `UOM_MISMATCH` | Receipt UOM differs | No | Resolve units explicitly; never assume a conversion. |
| `INVALID_DATE_OR_QUANTITY` | Missing/malformed date or nonpositive quantity | No | Correct source row. |
| `FUTURE_RECEIPT` | Valid receipt occurs after snapshot date | Not yet | Retain for later snapshots; don't back-date the count. |
| `OVER_RECEIPT` | Valid receipts exceed plan | Credit cap at E | Review extra physical supply separately. |

Statuses such as `overdue partial` are **operational follow-ups**, not data errors. A pending pledge is **not** a late delivery. These are different categories in the interface.

## E. Privacy and intended limitations

Uploaded files to a public web host are processed on third-party infrastructure. Do not include names of beneficiaries or individual donors, addresses, emails, health/immigration data, confidential inventories or other sensitive records. Samples in this repo are **SYNTHETIC**. No real adoption, effectiveness, or field reliability is asserted.
