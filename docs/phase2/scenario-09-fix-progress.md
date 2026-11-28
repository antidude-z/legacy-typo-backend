# Scenario 09 — fix progress

See [deviations and QA evidence](scenario-09-deviations.md).

Status: **NOT RUN**.

| Deviation ID | Status | Cause/decision | Change (paths/revision) | Regression test | Verification result | Next action/blocker |
|---|---|---|---|---|---|---|

## Dated change log

Reports initialized at Phase 2 entry; no fix or verification claimed.

- 2026-11-28T13:01:15+00:00: selected regression checks executed on backend ddf60e8, frontend f9c90c6. 16 run, 0 failing, 0 skipped. Full workflow remains in progress; see paired report for per-check evidence.

- 2026-11-28: local API regression batch and full browser suite executed; see paired report check table and full-checklist reconciliation. Scenario remains **PARTIAL / IN PROGRESS**, not accepted. Unrun scope requires subsequent execution; no unapproved limitation is labelled accepted.


No scenario-specific application fix required by executed checks so far. Shared harness/lifecycle fixes are tracked under SC03-D01 and SC10-D01; historical wide fix under SC05-D01. No acceptance claim for unrun rows.

| SC09-D01 | in progress | Accounting readers assume every MySQL DATE is Python date | Pending accounting_bills.py/accounting_payments.py | test_mysql_zero_dates_render_without_mutation | Docker InnoDB reproduced AttributeError | Normalize display only; preserve historical bytes; both-engine retest |

- 2026-11-28 continuation: accounting/payment/payroll/zero-date checks above rerun; shared SC08-D01 and SC09-D01 fixed and locally retested. Four cases passed on each Docker engine; new payroll browser passes within43/1skip full run. See paired report; scenario still partial.

| SC09-D01 | verified locally | Display-only legacy_date normalization for bill/payment list/detail/search | app/accounting_bills.py; app/accounting_payments.py | Owned zero-date MySQL test, all four paths |4/4 on each engine; exact table values unchanged | Full historical import still unrun |
