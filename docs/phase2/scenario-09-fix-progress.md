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
| SC09-D02 | in progress | Raw source zero DATE copied to payroll; readers assume date | Pending app/payroll.py | mysql_zero_dates_flow_into_payroll_and_paid_exports | Owned MySQL error reproduced | Normalize copied unknown dates; read paid dates safely |

2026-11-29 retest: SC08-D02 strict complete pre-assignment validation, preserve omitted
salary and reject foreign rows; SC09-D02 source unknown dates normalize only into new/
refreshed draft copies, paid legacy date readers/XLS normalize without writes.
Both verified: SQLite7 run/2 skips; Docker7/7 on each engine, payroll76/76,
frontend32/32+build, browser43 passed/1 skip. Original failures retained in deviation
report and phase2c-mysql.err. Cross-scenario cause owned only once per ID above.
No acceptance claim for NOT RUN/BLOCKED scope; full historical import next.
| SC09-D02 | verified | Raw zero DATE propagation and date-method assumptions | app/payroll.py | mysql_zero_dates_flow_into_payroll_and_paid_exports | Both engines7/7; paid read/export snapshots unchanged | Full historical import NOT RUN |

Final full backend regression:1299 tests in579.773s, OK,344 opt-in skips; warnings-as-errors. Evidence phase2c-backend-final.err. Full suite included new boundary tests; final added malformed status/oversized ID cases also passed focused SQLite and final Docker rerun. No blanket scenario acceptance. All twenty reports archived; owned Docker/browser services cleaned up.
| SC09-D03 | in progress | Historical suite predates F21 and parent scoping, uses mocked auth/global lifespan | tests/test_mysql_runtime.py; new local fullclone harness | Original11 tests/2 failures | Import reconciliation passes; historical tests drift | Correct fixture selection and explicit rejection invariants; real-session retest |
| SC09-D03 | verified locally | Historical acceptance fixture drift; no application safety change | scripts/mysql_local_fullclone_qa.py; tests/test_mysql_runtime.py; README.md | Full original import/upgrade/real-session historical suite |54 source tables preserved;11/11 no skips | Full scenario remains partial; combined workflows next |

Final regression 2026-11-29: backend1302 tests in590.929s, OK344 opt-in skips, warnings-as-errors (phase2d-backend.err). Focused final23/23; historical full-clone11/11 no skips; browser43 passed/1 opt-in skip; frontend32/32 and build passed. Full backend started before final fixture-scope tweaks; final full-clone includes those. Credential-free source-count/digest/engine/test evidence retained in docs/phase2/historical-import-evidence.json. All20 report pairs' files archived byte-identically, owned Docker/browser services stopped. Local-only increment; Phase2 still partial.
| SC09-D04 | in progress | New-record validators reused for unchanged imported values | Pending orders.py/main.py | HistoricalLimitsTests |422 reproduced | Validate changed values only, preserve exact storage |

- 2026-11-30T17:07:19+00:00: selected regression checks executed on backend 5e39111, frontend af0270e. 16 run, 0 failing, 0 skipped. Full workflow remains in progress; see paired report for per-check evidence.

2026-11-30: representative remaining local checks rerun, original observations retained; see paired legacy-rule execution section for exact scope/results/limitations. Shared SC09-D04 historical save and SC08-D03 status UI fixes owned in09/08. All scenario batch regressions pass; full acceptance remains partial with explicit business/operational gates.

| SC09-D04 | verified locally | Full-form unchanged history erroneously revalidated | app/main.py; app/orders.py | HistoricalLimitsTests, both MySQL engines | unchanged negative/overlength/malformed values preserved; changed invalid422 | More historical field combinations remain possible |

Final2026-11-30: backend1353 tests in618.844s OK363 opt-in skips, warnings-as-errors (phase2e-backend-complete.err). Final added wide numeric test after discovery passes focused and final Docker:34 run per engine, OK4 inherited SQLite zero-date skips; all MySQL-specific cases execute. Full browser46 passed/1 default opt-in skip in1.7m; explicit registration1/1 in11.3s (phase2e-registration). Frontend33/33/build passed. Final focused4/4 includes linked PDF/XLS/employee and historical/wide/negative-reopening checks. No services/QA containers remain. Exact price tie business decision still required; all scenarios retain partial/blocked acceptance rather than inventing a rule. Representative local gap checks executed; no exhaustive-combination claim.
