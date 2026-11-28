# Scenario 07 — Bills, partial payments and order linkage

## Run and scope

Status: **NOT RUN**. Local Phase 2 only. Synthetic disposable SQLite fixtures;
guarded separately owned MySQL tests and browser workflows recorded when executed.
No VM/working-database access. See workspace scenarios.md for the full checklist.

## Check results

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Full scenario checklist | scenarios.md scenario 07 | All listed workflow/role/artifact/invariant checks | Pending execution and coverage reconciliation | NOT RUN | No Phase 1 result counted as a Phase 2 run |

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
| `tests.test_accounting_bills.BillTests.test_bill_crud_and_payment_total_separate_from_status` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_accounting_bills.BillTests.test_customer_payer_relationship_storage_without_invented_editor` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_accounting_bills.BillTests.test_existing_bill_upgrade_preserves_number` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_accounting_bills.BillTests.test_filters_search_and_invalid_values` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_accounting_bills.BillTests.test_invalid_filter_never_replaces_valid_session_filter` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_accounting_bills.BillTests.test_permissions_restore_and_permanent_delete` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_accounting_payments.PaymentTests.test_create_update_sums_and_manual_paid_flag` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_accounting_payments.PaymentTests.test_parent_ownership_and_validation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_accounting_payments.PaymentTests.test_permissions_deleted_bill_and_permanent_delete` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_order_bill_integration.OrderBillIntegrationTests.test_selected_bill_and_manager_persist_and_clear` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_payment_requisites.PaymentRequisitesTests.test_duplicate_configuration_fails_before_writes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_payment_requisites.PaymentRequisitesTests.test_invalid_and_unauthorized_settings_do_not_write` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_payment_requisites.PaymentRequisitesTests.test_missing_and_deleted_requisites_are_explicit_not_legacy_defaults` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_payment_requisites.PaymentRequisitesTests.test_scoped_parameter_editor_validates_and_exports_requisites` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_payment_requisites.PaymentRequisitesTests.test_settings_roundtrip_get_post_exports_and_no_read_writes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_spreadsheet_print.SpreadsheetPrintRouteTests.test_saved_settings_reach_export_and_xlsx_is_not_advertised` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_spreadsheet_print.SpreadsheetPrintTests.test_all_builders_emit_paper_orientation_scaling_ranges_and_titles` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_spreadsheet_print.SpreadsheetPrintTests.test_multiple_sheets_repeat_save_and_invalid_settings` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_review_accounting_deletion.AccountingDeletionTests.test_domain_delete_and_lifecycle_conjunction_without_edit` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_review_accounting_deletion.AccountingDeletionTests.test_editor_saves_but_cannot_delete_or_restore` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_review_accounting_deletion.AccountingDeletionTests.test_payment_parent_ownership_deleted_parent_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |
| `tests.test_review_accounting_deletion.AccountingDeletionTests.test_trash_grants_and_delete_without_read_are_insufficient` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 07` |

Tests run: 22; failures: 0; errors: 0; skips: 0.

Scenario status: **IN PROGRESS** pending full checklist coverage reconciliation.

## Full checklist reconciliation — local Phase 2

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Bills, payment edit/sums and manual flags | Accounting API fixtures: paid_sum25.50 then40, deletion0, restoration40; flags remain explicit | scenarios.md scenario 07 | Accounting API fixtures: paid_sum25.50 then40, deletion0, restoration40; flags remain explicit | PASS | phase2-sc07.err; named test sources; separate browser evidence below |
| Cross-parent/delete and report authorization | Accounting deletion suite and browser denial workflows | scenarios.md scenario 07 | Accounting deletion suite and browser denial workflows | PASS | phase2-sc07.err; named test sources; separate browser evidence below |
| Payment legal text and XLS print metadata | F14/F15 fixture requisites and metadata inspected | scenarios.md scenario 07 | F14/F15 fixture requisites and metadata inspected | PASS | phase2-sc07.err; named test sources; separate browser evidence below |
| Exact/over/negative payment domain policy | Archived payment controller accepts signed amounts; complete explicit policy/acceptance not established in this run | scenarios.md scenario 07 | Archived payment controller accepts signed amounts; complete explicit policy/acceptance not established in this run | NOT RUN | phase2-sc07.err; named test sources; separate browser evidence below |
| Accounting approval of current requisites/print | Synthetic fixture values are not approved real banking instructions | scenarios.md scenario 07 | Synthetic fixture values are not approved real banking instructions | BLOCKED | phase2-sc07.err; named test sources; separate browser evidence below |

**Outcome: PARTIAL / IN PROGRESS**, not scenario acceptance. Executed checks above are evidence, not substitutes for unrun scope. No unexpected shared-data mutation observed. No working DB/VM was used.

### Browser execution evidence — 2026-11-28

Default local Playwright harness after SC03-D01/SC10-D01 fixes: **42 passed, one opt-in registration skip in 1.4m**. Relevant executed workflows: accounting-deletion, F14 requisites, payment/shipping downloads. Evidence: phase2-browser-final.txt / phase2-browser-final.err; source under rework/legacy-typo-frontend/e2e. One skipped generic-registration test requires explicit owned opt-in fixture; registration API checks ran under SC01. Browser result covers named portions only, not every scenario step. Synthetic browser-e2e.db only; working DB/VM not accessed.


### Deviation assessment for executed checks
No additional confirmed application deviations observed in this scenario's executed checks. Shared fixes SC03-D01 (harness) and SC10-D01 (confirmation test) are recorded once in their owner pairs; SC05-D01 applies to historical wide recalculation also relevant to SC09. This is not a claim about NOT RUN/BLOCKED rows. Retain outstanding checklist and business decisions above.


### Final regression evidence for this increment
Full backend:1265 tests in560.196s, OK,333 opt-in skips (phase2-backend.err). Final field-by-field historical-dimension test was added after discovery started and passed in focused22-test rerun. Frontend32/32; build162 modules passed; browser42 passed/1 opt-in skip. Scope remains PARTIAL/IN PROGRESS per checklist, no cutover approval. Root reports mirrored into versioned backend docs/phase2 by scripts.phase2_qa --archive.
