# Scenario 06 — fix progress

See [deviations and QA evidence](scenario-06-deviations.md).

Status: **NOT RUN**.

| Deviation ID | Status | Cause/decision | Change (paths/revision) | Regression test | Verification result | Next action/blocker |
|---|---|---|---|---|---|---|

## Dated change log

Reports initialized at Phase 2 entry; no fix or verification claimed.
| SC06-D01 | in progress — business decision | Full price ties have no legacy winner; initial newest-ID expectation unapproved | No production change | tests/test_phase2_workflows.py | Observed ID 94001 versus exploratory 94002 | Approve deterministic tie policy before changing monetary selection |

- 2026-11-28T13:02:32+00:00: selected regression checks executed on backend ddf60e8, frontend f9c90c6. 25 run, 0 failing, 0 skipped. Full workflow remains in progress; see paired report for per-check evidence.

- 2026-11-28: local API regression batch and full browser suite executed; see paired report check table and full-checklist reconciliation. Scenario remains **PARTIAL / IN PROGRESS**, not accepted. Unrun scope requires subsequent execution; no unapproved limitation is labelled accepted.
