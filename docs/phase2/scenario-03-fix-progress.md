# Scenario 03 — fix progress

See [deviations and QA evidence](scenario-03-deviations.md).

Status: **NOT RUN**.

| Deviation ID | Status | Cause/decision | Change (paths/revision) | Regression test | Verification result | Next action/blocker |
|---|---|---|---|---|---|---|

## Dated change log

Reports initialized at Phase 2 entry; no fix or verification claimed.
| SC03-D01 | in progress | Repository renamed; default browser cwd stale | Pending frontend/playwright.config.js | Default npm run test:e2e | Not yet retested | Correct path and run default harness |

- 2026-11-28T13:02:32+00:00: selected regression checks executed on backend ddf60e8, frontend f9c90c6. 179 run, 0 failing, 0 skipped. Full workflow remains in progress; see paired report for per-check evidence.

- 2026-11-28: local API regression batch and full browser suite executed; see paired report check table and full-checklist reconciliation. Scenario remains **PARTIAL / IN PROGRESS**, not accepted. Unrun scope requires subsequent execution; no unapproved limitation is labelled accepted.

| SC03-D01 | verified | Stale backend path in default Playwright startup | rework/legacy-typo-frontend/playwright.config.js | Full default browser suite | 42 passed / 1 opt-in skip; startup/fixture now works without manual services | No further harness-path action |

- 2026-11-30T17:02:44+00:00: selected regression checks executed on backend 5e39111, frontend af0270e. 179 run, 0 failing, 0 skipped. Full workflow remains in progress; see paired report for per-check evidence.

2026-11-30: representative remaining local checks rerun, original observations retained; see paired legacy-rule execution section for exact scope/results/limitations. Shared SC09-D04 historical save and SC08-D03 status UI fixes owned in09/08. All scenario batch regressions pass; full acceptance remains partial with explicit business/operational gates.

Final2026-11-30: backend1353 tests in618.844s OK363 opt-in skips, warnings-as-errors (phase2e-backend-complete.err). Final added wide numeric test after discovery passes focused and final Docker:34 run per engine, OK4 inherited SQLite zero-date skips; all MySQL-specific cases execute. Full browser46 passed/1 default opt-in skip in1.7m; explicit registration1/1 in11.3s (phase2e-registration). Frontend33/33/build passed. Final focused4/4 includes linked PDF/XLS/employee and historical/wide/negative-reopening checks. No services/QA containers remain. Exact price tie business decision still required; all scenarios retain partial/blocked acceptance rather than inventing a rule. Representative local gap checks executed; no exhaustive-combination claim.
