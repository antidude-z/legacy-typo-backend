# Scenario 09 — Historical records and orphans

## Run and scope

Status: **NOT RUN**. Local Phase 2 only. Synthetic disposable SQLite fixtures;
guarded separately owned MySQL tests and browser workflows recorded when executed.
No VM/working-database access. See workspace scenarios.md for the full checklist.

## Check results

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Full scenario checklist | scenarios.md scenario 09 | All listed workflow/role/artifact/invariant checks | Pending execution and coverage reconciliation | NOT RUN | No Phase 1 result counted as a Phase 2 run |

## Deviation register

Not yet assessed; an unrun check is not evidence of no deviations.

## Retest and outcome

Status: **NOT RUN**. Business approval, physical print, TLS/SMTP and historical
full-clone acceptance are not inferred from local automation.

### Execution 2026-11-28T13:01:15+00:00

backend ddf60e8, frontend f9c90c6. Disposable fixtures only.

The following are individually rerun regression checks selected for this scenario.
They do not establish that every full-workflow step has been executed.

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| `tests.test_orphan_preservation.OrphanPreservationTests.test_bill_preserves_old_missing_parents_but_rejects_new_orphans` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_orphan_preservation.OrphanPreservationTests.test_customer_preserves_missing_group_without_accepting_new_orphans` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_orphan_preservation.OrphanPreservationTests.test_order_and_blank_reads_and_unrelated_edit_preserve_ids` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_calculation_snapshot.CalculationSnapshotTests.test_calculation_response_and_report_adapter_keep_every_component` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_calculation_snapshot.CalculationSnapshotTests.test_legacy_and_early_snapshots_are_read_without_mutation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_calculation_snapshot.CalculationSnapshotTests.test_material_adapter_keeps_afterprint_units_and_compilation_once` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_calculation_snapshot.CalculationSnapshotTests.test_v2_print_iterations_are_not_reduced_to_the_last_run` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_php_serialization.PhpSerializationTests.test_non_finite_values_are_rejected` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_php_serialization.PhpSerializationTests.test_objects_references_truncated_and_oversized_arrays_rejected` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_php_serialization.PhpSerializationTests.test_safe_roundtrip_with_russian_text_and_nested_arrays` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_php_serialization.PhpSerializationTests.test_scalar_array_and_utf8_byte_lengths` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_historical_audit.HistoricalAuditTests.test_audit_is_read_only_and_reports_calc_details` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_historical_audit.HistoricalAuditTests.test_audit_reports_customer_payer_associations_without_mutating_them` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_historical_audit.HistoricalAuditTests.test_audit_reports_payroll_snapshots_and_eligibility_integrity` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_validate_import.ImportValidationTests.test_clean_import_is_valid` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_validate_import.ImportValidationTests.test_foreign_key_violation_is_reported` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |

Tests run: 16; failures: 0; errors: 0; skips: 0.

Scenario status: **IN PROGRESS** pending full checklist coverage reconciliation.

## Full checklist reconciliation — local Phase 2

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Orphan reads/unrelated edits/new invalid references | Synthetic SQLite missing parents remain unchanged; newly assigned bad IDs rejected | scenarios.md scenario 09 | Synthetic SQLite missing parents remain unchanged; newly assigned bad IDs rejected | PASS | phase2-sc09.err; named test sources; separate browser evidence below |
| PHP/current snapshot and safe parsing | Serialization/snapshot/historical audit tests; no mass rewrite | scenarios.md scenario 09 | Serialization/snapshot/historical audit tests; no mass rewrite | PASS | phase2-sc09.err; named test sources; separate browser evidence below |
| Imported full historical MySQL workflow | VM-oriented full-clone orchestrator not run; local full dump import harness still needed | scenarios.md scenario 09 | VM-oriented full-clone orchestrator not run; local full dump import harness still needed | NOT RUN | phase2-sc09.err; named test sources; separate browser evidence below |
| Historical out-of-limit unrelated-edit policy coverage | Not all fields outside current validation limits exercised | scenarios.md scenario 09 | Not all fields outside current validation limits exercised | NOT RUN | phase2-sc09.err; named test sources; separate browser evidence below |

**Outcome: PARTIAL / IN PROGRESS**, not scenario acceptance. Executed checks above are evidence, not substitutes for unrun scope. No unexpected shared-data mutation observed. No working DB/VM was used.

### Browser execution evidence — 2026-11-28

Default local Playwright harness after SC03-D01/SC10-D01 fixes: **42 passed, one opt-in registration skip in 1.4m**. Relevant executed workflows: orphan selector-preservation workflow. Evidence: phase2-browser-final.txt / phase2-browser-final.err; source under rework/legacy-typo-frontend/e2e. One skipped generic-registration test requires explicit owned opt-in fixture; registration API checks ran under SC01. Browser result covers named portions only, not every scenario step. Synthetic browser-e2e.db only; working DB/VM not accessed.


### Deviation assessment for executed checks
No additional confirmed application deviations observed in this scenario's executed checks. Shared fixes SC03-D01 (harness) and SC10-D01 (confirmation test) are recorded once in their owner pairs; SC05-D01 applies to historical wide recalculation also relevant to SC09. This is not a claim about NOT RUN/BLOCKED rows. Retain outstanding checklist and business decisions above.


### Final regression evidence for this increment
Full backend:1265 tests in560.196s, OK,333 opt-in skips (phase2-backend.err). Final field-by-field historical-dimension test was added after discovery started and passed in focused22-test rerun. Frontend32/32; build162 modules passed; browser42 passed/1 opt-in skip. Scope remains PARTIAL/IN PROGRESS per checklist, no cutover approval. Root reports mirrored into versioned backend docs/phase2 by scripts.phase2_qa --archive.


### SC09-D01 — MySQL zero bill/payment dates crash accounting readers

Owned tmpfs Docker MySQL8 InnoDB, real session, synthetic bill/payment95101.
Set historical bill_date/payment_date to0000-00-00 in the fixture only. GET
/api/accounting/bills raises AttributeError in accounting_bills.serialize because
PyMySQL returns zero DATE as string. Adjacent detail/search/payment paths contain
same assumption. Expected: empty/unknown date display, HTTP200, original bytes and
all other values unchanged. Related F11/F18, scenarios07/09. P1 historical read
compatibility. Recorded before fix; test_mysql_zero_dates_render_without_mutation
is permanent and run under both owned InnoDB/MyISAM. No original dump/live DB access.

### Continuation — SC07/08/09/10 accounting boundaries (2026-11-28)

Baseline backend23020ed/frontend0b60bfe. All fixtures synthetic: SQLite memory or
owned Docker MySQL8 tmpfs typography_runtime_test; real synthetic roles with exact
accounting/payroll grants and session-bound CSRF. No working database/VM access.

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Partial/exact/overpayment | 25.50 +74.50 +1 against100 | sums25.50/100/101; manual flags unchanged | Exact Decimal sums, no auto flag changes | PASS | test_phase2_accounting, SQLite and both MySQL engines |
| Signed adjustment | -1 after101 | Legacy PaymentController accepts signed value; characterize100 | sum100, flags unchanged | PASS | Business approval of refund semantics remains separate |
| Invalid values | NaN, Infinity,1.001,100000000 |422; no writes |422, all modeled tables unchanged | PASS | Real-session snapshot comparison |
| Deleted bill draft eligibility | Delete paid/closed/filed bill, refresh draft | Remove claim, preserve order.bill_id; restore requalifies | Before fix retained salary3; after fix releases/restores | PASS after fix | SC08-D01; new browser plus APIs |
| Paid stability | Mark payroll paid, delete bill, read/export | Preserve stored claim/amounts | Item unchanged; XLS contains linked order and commission3 | PASS | Paid preservation regression |
| Historical zero DATE | Store0000-00-00 in bill/payment in owned MySQL only | List/detail/search/payment detail200; blank date display; no data rewrite | Before fix AttributeError; after fix all four routes200 unchanged | PASS after fix | SC09-D01; InnoDB/MyISAM |

Docker final run:4/4 InnoDB in6.086s and4/4 MyISAM in5.003s; no skips.
Paid-export content assertion added afterward and passed in SQLite focused3/3
in1.820s. Neighbor payroll claim/deduction suites66/66 in53.178s.
Full browser43 passed, one opt-in registration skip in1.5m, including new
SC08 deleted-bill payroll workflow. Frontend32/32/build passed. Full backend
running; final result appended. Unrun full historical dump/combined workflows and
previous business/rollout decisions remain open; scenario acceptance stays partial.

### Continuation final regression
Full backend1290 tests in580.192s, OK339 opt-in skips, warnings as errors. Full browser43 passed/1 opt-in skip; frontend32/32/build passed. Final Docker rerun includes paid XLS assertions:4/4 InnoDB6.110s and4/4 MyISAM5.199s. Original failed Docker run retained in phase2b-mysql.err; successful final phase2b-mysql-complete.err supersedes it. New tests added after backend discovery started passed focused3/3 and final Docker. Scenario remains partial; no working data touched.


### SC09-D02 — zero source dates fail payroll draft creation
Owned Docker P2 test with zero bill/order DATE, valid eligible order. Payroll refresh
copies raw PyMySQL zero-date strings into Date-mapped PayrollOrder columns, and
MySQL strict DATE write fails; paid payroll readers/XLS also call date methods on
zero-date strings. Expected: source bytes preserved; draft snapshot unknown dates
represented as NULL; existing paid zero dates render blank without writes.
Recorded before fix; see phase2c-mysql.err original failure and permanent test.

### Retest — payroll validation and historical dates (2026-11-29)
Baseline backend3805d59/frontend83f5ba6; code change app/payroll.py and permanent
Phase2AccountingTests; browser e2e/phase2-accounting.spec.js. All fixtures owned,
synthetic SQLite / Docker MySQL8 tmpfs, exact accounting/payroll grants with CSRF.

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Invalid draft financial payload | malformed/NaN/infinite salary; excess precision/range; malformed markups/status/IDs | 422; all modeled tables unchanged | 422; snapshot equality after each | PASS | test_invalid_payroll_edit_payloads_reject_without_writes; phase2c-mysql-complete.err |
| Partial valid edit and multi-row rejection | salary123.45; percent5.5 on sale100/cost0; then salary456 + valid7% + foreign row | keep123.45; commission5.50; foreign row rejects whole payload | exact Decimal outputs; 422 unchanged snapshot | PASS | test_valid_percent_only_edit_preserves_salary_and_rejects_foreign_rows |
| Browser rejection/recovery | salary1000000 then123.45 | 422 alert, value and location retained; correction saves and reloads | expected UI behavior | PASS | phase2c-browser.txt; e2e/phase2-accounting.spec.js |
| Historical payroll source dates | owned bill/order zero DATE, create/read/export draft | source unchanged; unknown copied dates NULL/display blank |200; blank XLS date cells | PASS | test_mysql_zero_dates_flow_into_payroll_and_paid_exports |
| Paid legacy zero dates | set owned paid snapshot dates to zero; GET/XLS | blank dates; no snapshot/source mutation |200; blank cells; snapshot equality | PASS | same test; both engines |
| Full historical import | inspected scripts/mysql_fullclone_qa.py | disposable local full import, no working database access | existing harness requires Compose backend/mysql, image build context backend, working-table checksum reads; not run or adapted | NOT RUN | harness lines38-110 |

Original failures retained in phase2c-mysql.err (initial InnoDB failed; stopped before
MyISAM) and entries above. Fixed behavior passes focused SQLite7 run/2 MySQL-only
skips, Docker7/7 InnoDB and7/7 MyISAM (warnings-as-errors), neighboring payroll76/76,
frontend32/32 and build162 modules, browser43 passed/1 opt-in skip. Logs at workspace
root: phase2c-mysql-complete.err, phase2c-payroll.err, phase2c-browser.txt/.err.
Signed adjustments/negative margins/paid reopening policies unchanged; no new business
approval inferred. Full import and all-feature/destructive combined workflows still
NOT RUN. SC06 tie policy and operational/print/banking gates remain open.
**Scenario remains PARTIAL / IN PROGRESS.** No remote, working DB, original dump,
schema conversion or historical rewrite performed; Docker fixture containers removed.

Final full backend regression:1299 tests in579.773s, OK,344 opt-in skips; warnings-as-errors. Evidence phase2c-backend-final.err. Full suite included new boundary tests; final added malformed status/oversized ID cases also passed focused SQLite and final Docker rerun. No blanket scenario acceptance. All twenty reports archived; owned Docker/browser services cleaned up.

### SC09-D03 — historical MySQL acceptance harness drift (2026-11-29)
Baseline backend c4796da/frontend af0270e. Local owned Docker MySQL8 original dump
mounted read-only; clone-only grants verified. Import and all-original-column hash
reconciliation PASS; compatibility and repeat migrations preserve all54 source
tables. Initial historical suite11 run:2 failures, no errors/skips. Original evidence:
phase2d-fullclone-initial/tests.log and summary.json; no working database involved.
Classification: acceptance-test/fixture drift, not confirmed application regression.
1. Old historical sample test expects200 persisted recalculation on MyISAM; F21 now
intentionally requires422/no writes. Historical wide records also lack dimensions
and must diagnose422 (SC05-D01), not overwrite costs.
2. Orphan printer blank query does not require a surviving parent Order;404 is
correct for missing-parent child reads. Select a surviving authorized parent for
the orphan-reference success control; assert missing-parent404 separately.
Additional harness issue: historical clients enter global TestClient lifespan,
initializing unrelated SQLite and producing finalization ResourceWarnings. Use
explicit overridden database, real synthetic authorized staff session, no lifespan.
Retest requires source/snapshot invariants, exact diagnostic codes, stable paid
exports and reports. No engine conversion, historical monetary policy or repair.

SC09-D03 intermediate retests retained: phase2d-fullclone-retest shows synthetic
role granted only old PERMISSIONS tuple, missing modern dedicated write gates;
corrected fixture initializes catalog definitions then grants the synthetic QA role
explicitly without changing imported roles. phase2d-fullclone-final verifies all
historical checks except orphan blank success control: surviving parent was soft-
deleted. Child access under deleted parent intentionally404 even with view_trashed.
Success fixture now selects active parent, with separate historical deleted-parent
404 control. Initial attribution of missing rather than deleted parent was too broad;
source inspection confirms deleted-parent context is the actual remaining cause.
No application safety policy changed. Global lifespan/resource warnings eliminated.

## Phase 2 local historical full import/reconciliation — 2026-11-29
Baseline backend c4796da / frontend af0270e. Read review.md completely and migration,
README/runbook/progress documents; scenarios.md deliberately not reread per user.
Active log is docs/review-progress.md; rework/backend path is obsolete. Local only.
Added scripts/mysql_local_fullclone_qa.py: new owned MySQL8 tmpfs container,
loopback random port, clone-only account verified before importing read-only dump;
no Compose discovery, VM access, working-DB credentials, push or deployment.

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Full original MySQL import | read-only dump, restricted typography_fullclone_test account | source counts match recorded inventory |54 source tables;32727 orders,10050 bills,3613 payments | PASS | phase2d-fullclone-complete/imported.json |
| Original-column preservation | hash all original rows/columns before/after8 compatibility migrations | no source value changes; widening preserves numeric value | all54 table digests match | PASS | imported.json/upgraded.json; summary.json |
| Repeat upgrade | apply again, compare full source hashes | no reapplied versions/no changed rows | empty applied list; exact digest equality | PASS | summary.json |
| Repeated bootstrap security/finance | initialize twice; compare users/roles/grants/orders/blanks/bills/payments/payrolls/payroll_orders/prices | no grants broadened; source financial/account values unchanged | protected table digests unchanged | PASS | summary.json bootstrap_protected_tables_unchanged |
| Historical reads/documents/accounting | full-clone runtime tests; real synthetic staff login | reads200, active report artifacts parse, payment sums exact, paid snapshots stable | passed | PASS | tests.log/tests.json; tests/test_mysql_runtime.py |
| Orphan edit and parent scope | unchanged orphan payer/group edit; orphan-printer blank with active order; deleted-parent blank | references retained; valid reads200; deleted parent404 | passed | PASS | test_historical_orphan_edits_preserve_references |
| Imported MyISAM persisted recalculation | bodyless POST sampled historical orders |422 diagnostic; sale/snapshot/all blank costs unchanged | passed; no engine conversion | PASS | test_full_clone_historical_reads_and_reports |
| Source/container safety | before/afterSHA256; finally cleanup | read-only source unchanged; owned container gone | verified | PASS | summary.json |

SC09-D03 verified as test/fixture drift: old test assumed200 MyISAM persistence,
selected orphan blank under deleted parent, entered global app lifespan and mocked
permissions. Now real synthetic authorized session uses overridden clone database,
no global lifespan; active-parent success and deleted-parent404 controls. Intermediate
fixture failures preserved in phase2d-fullclone-initial, -retest, -final directories;
complete final evidence in phase2d-fullclone-complete. No application behavior change
or new business policy. Historical module's older synthetic CRUD test still mocks
authorization; historical consumers and separate session-security cases use real
sessions. Test counts are not counts of distinct end-to-end business scenarios.

Final full historical suite11/11 in51.357s, no errors/skips, warnings-as-errors,
no finalization ResourceWarnings. Focused harness/clone-guard/bootstrap23/23 passed;
a previous command named nonexistent test_review_s09_bootstrap and was corrected,
not counted as success. Browser43 passed/1 opt-in skip; frontend32/32; build162 modules.
Full backend result appended separately. Full import/reconciliation row is now PASS
for executed local scope, superseding retained NOT RUN rows, not blanket acceptance.
Every scenario remains PARTIAL/IN PROGRESS: combined all-feature production/destructive
workflows, historic out-of-limit edits, SC06 tie policy, payment/margin/reopening
approval, S02 rollout inventory, S11 TLS, banking and physical-print gates remain.

Final regression 2026-11-29: backend1302 tests in590.929s, OK344 opt-in skips, warnings-as-errors (phase2d-backend.err). Focused final23/23; historical full-clone11/11 no skips; browser43 passed/1 opt-in skip; frontend32/32 and build passed. Full backend started before final fixture-scope tweaks; final full-clone includes those. Credential-free source-count/digest/engine/test evidence retained in docs/phase2/historical-import-evidence.json. All20 report pairs' files archived byte-identically, owned Docker/browser services stopped. Local-only increment; Phase2 still partial.

### SC09-D04 — full-form unrelated edits reject unchanged historical limits
Baseline5e39111 on local fix. Real-session SQLite order96001 with historical
printing-12,total-5,format/volume60 chars; blank title60 chars. PUT unrelated title
plus unchanged form values returns422 invalid_order_amount. Required preservation
in review F18 and scenario09: accept numerically/textually unchanged historical
scalars while validating genuinely changed/new values. No normalization, truncation
or forced financial repair; recalculation may diagnose invalid production inputs.
Regression test_phase2_completion.HistoricalLimitsTests reproduced422 before fix.

### Execution 2026-11-30T17:07:19+00:00

backend 5e39111, frontend af0270e. Disposable fixtures only.

The following are individually rerun regression checks selected for this scenario.
They do not establish that every full-workflow step has been executed.

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| `tests.test_orphan_preservation.OrphanPreservationTests.test_bill_preserves_old_missing_parents_but_rejects_new_orphans` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_orphan_preservation.OrphanPreservationTests.test_customer_preserves_missing_group_without_accepting_new_orphans` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_orphan_preservation.OrphanPreservationTests.test_order_and_blank_reads_and_unrelated_edit_preserve_ids` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_calculation_snapshot.CalculationSnapshotTests.test_calculation_response_and_report_adapter_keep_every_component` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_calculation_snapshot.CalculationSnapshotTests.test_legacy_and_early_snapshots_are_read_without_mutation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_calculation_snapshot.CalculationSnapshotTests.test_material_adapter_keeps_afterprint_units_and_compilation_once` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_calculation_snapshot.CalculationSnapshotTests.test_v2_print_iterations_are_not_reduced_to_the_last_run` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_php_serialization.PhpSerializationTests.test_non_finite_values_are_rejected` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_php_serialization.PhpSerializationTests.test_objects_references_truncated_and_oversized_arrays_rejected` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_php_serialization.PhpSerializationTests.test_safe_roundtrip_with_russian_text_and_nested_arrays` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_php_serialization.PhpSerializationTests.test_scalar_array_and_utf8_byte_lengths` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_historical_audit.HistoricalAuditTests.test_audit_is_read_only_and_reports_calc_details` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_historical_audit.HistoricalAuditTests.test_audit_reports_customer_payer_associations_without_mutating_them` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_historical_audit.HistoricalAuditTests.test_audit_reports_payroll_snapshots_and_eligibility_integrity` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_validate_import.ImportValidationTests.test_clean_import_is_valid` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |
| `tests.test_validate_import.ImportValidationTests.test_foreign_key_violation_is_reported` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 09` |

Tests run: 16; failures: 0; errors: 0; skips: 0.

Scenario status: **IN PROGRESS** pending full checklist coverage reconciliation.

## Full checklist reconciliation — local Phase 2

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Orphan reads/unrelated edits/new invalid references | Synthetic SQLite missing parents remain unchanged; newly assigned bad IDs rejected | scenarios.md scenario 09 | Synthetic SQLite missing parents remain unchanged; newly assigned bad IDs rejected | PASS | phase2-sc09.err; named test sources; separate browser evidence below |
| PHP/current snapshot and safe parsing | Serialization/snapshot/historical audit tests; no mass rewrite | scenarios.md scenario 09 | Serialization/snapshot/historical audit tests; no mass rewrite | PASS | phase2-sc09.err; named test sources; separate browser evidence below |
| Imported full historical MySQL workflow | Local guarded full import54 source tables; original-column preservation; historical suite11/11 no skips | scenarios.md scenario 09 | Local guarded full import54 source tables; original-column preservation; historical suite11/11 no skips | PASS | phase2-sc09.err; named test sources; separate browser evidence below |
| Historical out-of-limit unrelated-edit boundary | SC09-D04 negative/overlength order and malformed blank full-form saves preserve unchanged values; new invalid values422; SQLite and both engines | scenarios.md scenario 09 | SC09-D04 negative/overlength order and malformed blank full-form saves preserve unchanged values; new invalid values422; SQLite and both engines | PASS | phase2-sc09.err; named test sources; separate browser evidence below |

**Outcome: PARTIAL / IN PROGRESS**, not scenario acceptance. Executed checks above are evidence, not substitutes for unrun scope. No unexpected shared-data mutation observed. No working DB/VM was used.

## Phase2 legacy-rule and remaining-workflow execution — 2026-11-30
Baseline backend5e39111/frontendaf0270e. Both repositories on local fix branch;
backend prior local branch renamed archive/mysql-runtime to avoid Git refs conflict.
No remote branch changed. Read legacy Price/Rate/Payroll/Payment/Order controllers,
payroll Blade and production calculators; rules recorded in docs/phase2/
legacy-business-rules.md. No PHP execution, VM access, source-dump modification,
engine conversion, push or deployment.

Legacy establishes signed payments, no automatic bill flags, unclamped negative
commission and explicit paid->calc payroll status transition. Exact price ties
remain unspecified after date/threshold ordering; no approved ID winner inferred.
Human approval, production TLS/staff inventory and recovery gates cannot be derived
from PHP. Such blocked requirements remain blocked, not falsely called complete.

SC09-D04 reproduced422 on unchanged historical full-form values. Validators now
exclude semantically unchanged historical scalars; blank production recalculates
plates only when production values actually change. Overlength title/format/volume,
negative printing/total and malformed imposition survive unrelated saves; changed
invalid values still422. SQLite and owned MySQL InnoDB/MyISAM tested. Owned MySQL
fixture widens only its temporary text columns to represent imported old schemas;
initial strict-schema insertion failure retained in phase2e-mysql.err.
SC08-D03 corrected UI to allow explicit paid status/save by payroll editors while
paid salary/percent remain disabled until reopening saved. API already followed
legacy unconditional status rule, preserving paid monetary inputs on transition.
Negative sale100-material200 at3% gives-3; source sale300 does not affect paid reads;
explicit reopen refreshes commission3, salary10 preserved. Reader still403.

All ten selected scenario batches rerun using scripts.phase2_qa --all:
01:27/0skip,02:44/14skip,03:179/0,04:59/0,05:20/0,06:25/0,
07:29/2skip,08:83/2skip,09:16/0,10:101/0. All OK; skips remain explicit.
These counts include inherited regression classes and are not blanket acceptance.
Fresh Docker P2A last-admin concurrency2/2 each engine; F09 payroll claims16/16
each; F21 atomicity20/20 InnoDB,19passed/1 rollback-only skip MyISAM. P2 completion
suite includes historical full-form and negative/reopen checks, not just SQLite.

New browser phase2-production.spec.js creates book/poly/wide from UI: multi-blank
4/4, pages+details imposition, fixed plates, stored paper/material price, selected
printer/process, parameterized finishing/materials, design/redaction/compilation
and other work, reload/copy/transcript/passport/economy. Final strengthened3/3 pass.
Full browser46 passed/1 opt-in skip before final operation-tab strengthening;
focused final3/3 covers it. Earlier wide failures were fixture missing process and
wrong wide report alias, retained in phase2e-browser-focused/retest logs. F10 old
assertion expected disabled save on paid; now asserts paid money disabled with
status enabled per legacy, reader denial unchanged. Frontend33/33 and build passed.

LinkedLifecycleTests combines every order child, bill/payment, paid payroll,
references and employee. Domain-delete denials assert every modeled table unchanged;
soft delete/restore preserve links and paid snapshots; permanent child deletion is
explicit; induced computation failure preserves old costs/snapshot. Exact components:
print16,paper126,afterprint30,design8,redaction9,other10; PDF stage/material text and
XLS126 checked. Separate wide preview:afterprint6,print4,material48,finishing material
breakdown8, sale3000 unchanged. Final focused30 neighboring checks passed before
last explicit PDF/employee additions, which independently passed.

Full original historical import repeated:54 source tables preserved across8
compatibility migrations, repeat bootstrap protected financial/account/grant
invariants unchanged;11/11 historical/session tests in53.782s, no skips, source hash
unchanged and container removed (phase2e-fullclone). First backend full run1353 in
642.922s OK363 opt-in skips; final full run result follows. Additional final fixture
assertions are covered by focused runs even if added after discovery.

Remaining: SC06-D01 exact-price tie decision; production S02 inventory/S11 TLS;
current banking/physical print approval; engine conversion/recovery approval. Broader
exhaustive combinations and human checks are not established by these representative
workflows. No migration-ready or all-scenarios-accepted claim.

Final2026-11-30: backend1353 tests in618.844s OK363 opt-in skips, warnings-as-errors (phase2e-backend-complete.err). Final added wide numeric test after discovery passes focused and final Docker:34 run per engine, OK4 inherited SQLite zero-date skips; all MySQL-specific cases execute. Full browser46 passed/1 default opt-in skip in1.7m; explicit registration1/1 in11.3s (phase2e-registration). Frontend33/33/build passed. Final focused4/4 includes linked PDF/XLS/employee and historical/wide/negative-reopening checks. No services/QA containers remain. Exact price tie business decision still required; all scenarios retain partial/blocked acceptance rather than inventing a rule. Representative local gap checks executed; no exhaustive-combination claim.
