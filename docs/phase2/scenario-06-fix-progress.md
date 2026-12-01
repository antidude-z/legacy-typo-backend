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

- 2026-11-30T17:05:57+00:00: selected regression checks executed on backend 5e39111, frontend af0270e. 25 run, 0 failing, 0 skipped. Full workflow remains in progress; see paired report for per-check evidence.

2026-11-30: representative remaining local checks rerun, original observations retained; see paired legacy-rule execution section for exact scope/results/limitations. Shared SC09-D04 historical save and SC08-D03 status UI fixes owned in09/08. All scenario batch regressions pass; full acceptance remains partial with explicit business/operational gates.

Final2026-11-30: backend1353 tests in618.844s OK363 opt-in skips, warnings-as-errors (phase2e-backend-complete.err). Final added wide numeric test after discovery passes focused and final Docker:34 run per engine, OK4 inherited SQLite zero-date skips; all MySQL-specific cases execute. Full browser46 passed/1 default opt-in skip in1.7m; explicit registration1/1 in11.3s (phase2e-registration). Frontend33/33/build passed. Final focused4/4 includes linked PDF/XLS/employee and historical/wide/negative-reopening checks. No services/QA containers remain. Exact price tie business decision still required; all scenarios retain partial/blocked acceptance rather than inventing a rule. Representative local gap checks executed; no exhaustive-combination claim.
| SC06-D01 | in progress — user approved | Highest price-row ID wins exact threshold/date tie | Pending orders.resolve_price | test_equal_threshold_date_ties_choose_highest_id | pre-fix94001 instead of94002 reproduced | Add ID DESC third key; SQLite and engines retest |

- 2026-11-30T17:45:02+00:00: selected regression checks executed on backend 9e5dbc0, frontend eae951c. 26 run, 0 failing, 0 skipped. Full workflow remains in progress; see paired report for per-check evidence.
| SC06-D01 | verified locally — user-approved rule | Highest ID after legacy threshold/date ordering | app/orders.py resolve_price; README; legacy-business-rules.md | PriceTieTests; exact-tie scenario; P2T both engines | SQLite/MySQL agree; existing snapshot9 remains paper90 after catalog11 | No tie-policy blocker; production approvals separate |

SC06-D01 final retest: backend1359 tests in621.098s OK365 explicit opt-in skips (phase2f-backend.err); scenario06 26/26; additional currency/economy/deduction neighbors41/41. Latest API+preview assertions pass SQLite and P2T1/1 InnoDB1/1 MyISAM, no skips (phase2f-ties-complete.err). Browser46passed/1 default opt-in skip, frontend33/33 and build passed; historical11/11, source unchanged, container removed. Credential-free evidence updated in docs/phase2/historical-import-evidence.json. No production changes. Earlier exact-tie blockers superseded solely by explicit user policy approval.

- 2026-12-01T07:04:41+00:00: selected regression checks executed on backend b275beb, frontend eae951c. 26 run, 0 failing, 0 skipped. Full workflow remains in progress; see paired report for per-check evidence.

- 2026-12-01T07:05:06+00:00: selected regression checks executed on backend b275beb, frontend eae951c. 26 run, 0 failing, 0 skipped. Full workflow remains in progress; see paired report for per-check evidence.
