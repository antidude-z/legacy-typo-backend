# Scenario 07 — fix progress

See [deviations and QA evidence](scenario-07-deviations.md).

Status: **NOT RUN**.

| Deviation ID | Status | Cause/decision | Change (paths/revision) | Regression test | Verification result | Next action/blocker |
|---|---|---|---|---|---|---|

## Dated change log

Reports initialized at Phase 2 entry; no fix or verification claimed.

- 2026-11-28T13:01:15+00:00: selected regression checks executed on backend ddf60e8, frontend f9c90c6. 22 run, 0 failing, 0 skipped. Full workflow remains in progress; see paired report for per-check evidence.

- 2026-11-28: local API regression batch and full browser suite executed; see paired report check table and full-checklist reconciliation. Scenario remains **PARTIAL / IN PROGRESS**, not accepted. Unrun scope requires subsequent execution; no unapproved limitation is labelled accepted.


No scenario-specific application fix required by executed checks so far. Shared harness/lifecycle fixes are tracked under SC03-D01 and SC10-D01; historical wide fix under SC05-D01. No acceptance claim for unrun rows.


- 2026-11-28 continuation: accounting/payment/payroll/zero-date checks above rerun; shared SC08-D01 and SC09-D01 fixed and locally retested. Four cases passed on each Docker engine; new payroll browser passes within43/1skip full run. See paired report; scenario still partial.

- 2026-11-30T17:06:09+00:00: selected regression checks executed on backend 5e39111, frontend af0270e. 29 run, 0 failing, 2 skipped. Full workflow remains in progress; see paired report for per-check evidence.

2026-11-30: representative remaining local checks rerun, original observations retained; see paired legacy-rule execution section for exact scope/results/limitations. Shared SC09-D04 historical save and SC08-D03 status UI fixes owned in09/08. All scenario batch regressions pass; full acceptance remains partial with explicit business/operational gates.

Final2026-11-30: backend1353 tests in618.844s OK363 opt-in skips, warnings-as-errors (phase2e-backend-complete.err). Final added wide numeric test after discovery passes focused and final Docker:34 run per engine, OK4 inherited SQLite zero-date skips; all MySQL-specific cases execute. Full browser46 passed/1 default opt-in skip in1.7m; explicit registration1/1 in11.3s (phase2e-registration). Frontend33/33/build passed. Final focused4/4 includes linked PDF/XLS/employee and historical/wide/negative-reopening checks. No services/QA containers remain. Exact price tie business decision still required; all scenarios retain partial/blocked acceptance rather than inventing a rule. Representative local gap checks executed; no exhaustive-combination claim.
