# Decision log — Week 1 reviewed baseline

**Dec 12, 2026; prepared from ChiEAC Project Brief v2.4.** CP1.1–CP1.3 were accepted by the project owner in conversation as a design baseline. This is **not** a claim of external nonprofit validation or ChiEAC/Benjamin's formal project approval.

| ID | Decision | Reason / trade-off | Status |
|---|---|---|---|
| D01 | Primary user: nonprofit/community essentials receiving teams; community members benefit indirectly | Realistic volunteer workflow; no beneficiary portal | Approved internally (design) |
| D02 | Separate lightweight inbound tool, not an extension of Supply Bank Allocator | Focused release, no risk to deployed forecast/allocation workflow | Approved internally (design) |
| D03 | Free/public/noncommercial, synthetic Demo Mode and downloadable templates | Accessible community use without accounts or fees | Fixed project requirement |
| D04 | Two files: expected item lines + actual receipt events | Can track partial batches without ERP; clear provenance | Approved internally (design) |
| D05 | Match only exact `expected_line_id`; never infer from name/date | Prevent silent mismatches or manufactured receipts | Fixed correctness rule |
| D06 | Separate unsolicited walk-ins (blank ID) from unknown ID errors (nonblank) | Preserve real incoming donations while protecting metrics | Fixed correctness rule |
| D07 | As-of date, product+unit group, confirmed due only for KPIs | Prevent double counting and meaningless mixed-unit totals | Fixed correctness rule |
| D08 | No logins, saved database, donor contact tracking, food safety workflows, or predictive AI | Keeps community utility and privacy in scope | Fixed MVP boundary |
| D09 | Written illustrated user guide, no video requirement | Volunteer-friendly and maintainable handoff | Fixed release requirement |
| D10 | Require a working no-fee public release and documented maintainer transfer | Complete public delivery; no indefinite fellow-hosted dependency | Fixed release gate |
| D11 | Defer source repository legal ownership and open-source license selection until ChiEAC review | An unapproved license could create accidental legal commitment | **Open decision** |
| D12 | Remote repository creation and user validation pending; prepare local ZIP first | Avoid representing an uncreated repo or non-existent interview as complete | **Open step** |

A material scope change should record **what changed, why, effect on tests/acceptance/timeline, reviewer**. Do not silently broaden the app.
