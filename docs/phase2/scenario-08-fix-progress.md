# Scenario 08 — fix progress

See [deviations and QA evidence](scenario-08-deviations.md).

Status: **NOT RUN**.

| Deviation ID | Status | Cause/decision | Change (paths/revision) | Regression test | Verification result | Next action/blocker |
|---|---|---|---|---|---|---|

## Dated change log

Reports initialized at Phase 2 entry; no fix or verification claimed.

- 2026-11-28T13:01:15+00:00: selected regression checks executed on backend ddf60e8, frontend f9c90c6. 76 run, 0 failing, 0 skipped. Full workflow remains in progress; see paired report for per-check evidence.

- 2026-11-28: local API regression batch and full browser suite executed; see paired report check table and full-checklist reconciliation. Scenario remains **PARTIAL / IN PROGRESS**, not accepted. Unrun scope requires subsequent execution; no unapproved limitation is labelled accepted.


No scenario-specific application fix required by executed checks so far. Shared harness/lifecycle fixes are tracked under SC03-D01 and SC10-D01; historical wide fix under SC05-D01. No acceptance claim for unrun rows.

| SC08-D01 | in progress | Explicit eligibility join omitted Bill.deleted_at | Pending app/payroll.py | tests/test_phase2_accounting.py | Deleted bill still grants salary3 on draft refresh | Exclude deleted bills; test restore, paid stability and MySQL |

- 2026-11-28 continuation: accounting/payment/payroll/zero-date checks above rerun; shared SC08-D01 and SC09-D01 fixed and locally retested. Four cases passed on each Docker engine; new payroll browser passes within43/1skip full run. See paired report; scenario still partial.

| SC08-D01 | verified locally | Excluded deleted bill from draft eligibility; restore requalifies; paid data untouched | app/payroll.py; tests/test_phase2_accounting.py; e2e/phase2-accounting.spec.js | Draft/paid/payment checks and browser | Both engines4/4, full browser43/1skip, payroll66/66 | Full discovery pending; no paid reconciliation |
| SC08-D02 | in progress | Lenient read helper reused for writes; no shape validation | Pending app/payroll.py | invalid_payroll_edit_payloads_reject_without_writes | salary garbage returned200 | Strict pre-mutation parsing; preserve omitted salary; retest engines |

2026-11-29 retest: SC08-D02 strict complete pre-assignment validation, preserve omitted
salary and reject foreign rows; SC09-D02 source unknown dates normalize only into new/
refreshed draft copies, paid legacy date readers/XLS normalize without writes.
Both verified: SQLite7 run/2 skips; Docker7/7 on each engine, payroll76/76,
frontend32/32+build, browser43 passed/1 skip. Original failures retained in deviation
report and phase2c-mysql.err. Cross-scenario cause owned only once per ID above.
No acceptance claim for NOT RUN/BLOCKED scope; full historical import next.
| SC08-D02 | verified | Lenient read parser used for edits | app/payroll.py | invalid payroll payload / partial edit regression and SC08 browser check | SQLite, both engines, browser passed | Full scenario remains partial |

Final full backend regression:1299 tests in579.773s, OK,344 opt-in skips; warnings-as-errors. Evidence phase2c-backend-final.err. Full suite included new boundary tests; final added malformed status/oversized ID cases also passed focused SQLite and final Docker rerun. No blanket scenario acceptance. All twenty reports archived; owned Docker/browser services cleaned up.
