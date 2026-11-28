# Scenario 06 — Price history and currency change

## Run and scope

Status: **NOT RUN**. Local Phase 2 only. Synthetic disposable SQLite fixtures;
guarded separately owned MySQL tests and browser workflows recorded when executed.
No VM/working-database access. See workspace scenarios.md for the full checklist.

## Check results

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Full scenario checklist | scenarios.md scenario 06 | All listed workflow/role/artifact/invariant checks | Pending execution and coverage reconciliation | NOT RUN | No Phase 1 result counted as a Phase 2 run |

## Deviation register

Not yet assessed; an unrun check is not evidence of no deviations.

## Retest and outcome

Status: **NOT RUN**. Business approval, physical print, TLS/SMTP and historical
full-clone acceptance are not inferred from local automation.

### SC06-D01 — equal price/date/threshold tie is unspecified

Classification: financial calculation / migration compatibility; priority P2.
Fixture: two active RUB paper prices with IDs 94001 (7) and 94002 (9), both
threshold 10 and effective 2024-01-01; quantity 10 on that date. SQLite currently
returns ID 94001. Legacy Price::scopeActual and migrated resolve_price both sort
only threshold/date and define no winner for a full tie. The first exploratory
assertion expected newest ID, but that expectation has no approved legacy/business
source and is NOT counted as a confirmed financial defect. Deterministic tie
selection is required by scenario 06; choice of winner remains a business decision.
Next: retain explicit observed evidence and mark tie policy BLOCKED, not silently
change production price selection to satisfy a speculative expectation.

### Execution 2026-11-28T13:02:32+00:00

backend ddf60e8, frontend f9c90c6. Disposable fixtures only.

The following are individually rerun regression checks selected for this scenario.
They do not establish that every full-workflow step has been executed.

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| `tests.test_price_records.PriceRecordsTests.test_context_labels_for_printer_stage` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_crud_and_hard_delete` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_default_creation_detail_and_current_catalog_price` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_invalid_values_and_ownership` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_permissions_and_catalog` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_read_only_permissions_and_ownership_on_delete` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_sorting_and_pagination` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_currency_conversion` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_current_zero_threshold_prices_and_markups` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_deleted_operations_and_references_are_excluded` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_inactive_markup_does_not_hide_cost_breakdown` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_missing_prices_are_zero_and_explicit` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_equal_threshold_date_ties_characterize_sqlite_pending_policy` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |

Tests run: 25; failures: 0; errors: 0; skips: 0.

Scenario status: **IN PROGRESS** pending full checklist coverage reconciliation.

## Full checklist reconciliation — local Phase 2

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Date/threshold/currency/current rate boundaries | Price/work/currency matrix helpers; F04 snapshot override stability in SC03 | scenarios.md scenario 06 | Price/work/currency matrix helpers; F04 snapshot override stability in SC03 | PASS | phase2-sc06.err; named test sources; separate browser evidence below |
| Price read/write/delete permissions | Price route tests use mocked grants; real-session S10 pricing permissions run under SC08 | scenarios.md scenario 06 | Price route tests use mocked grants; real-session S10 pricing permissions run under SC08 | PASS | phase2-sc06.err; named test sources; separate browser evidence below |
| Equal threshold/date winner | SC06-D01: both legacy and rework unspecified; SQLite observed oldest ID, no business-approved cross-engine winner | scenarios.md scenario 06 | SC06-D01: both legacy and rework unspecified; SQLite observed oldest ID, no business-approved cross-engine winner | BLOCKED | phase2-sc06.err; named test sources; separate browser evidence below |
| Cross-engine tie policy and complete financial/report reconciliation | Requires tie decision; no silent price-selection change | scenarios.md scenario 06 | Requires tie decision; no silent price-selection change | BLOCKED | phase2-sc06.err; named test sources; separate browser evidence below |

**Outcome: PARTIAL / IN PROGRESS**, not scenario acceptance. Executed checks above are evidence, not substitutes for unrun scope. No unexpected shared-data mutation observed. No working DB/VM was used.

### Browser execution evidence — 2026-11-28

Default local Playwright harness after SC03-D01/SC10-D01 fixes: **42 passed, one opt-in registration skip in 1.4m**. Relevant executed workflows: F04 snapshots and F08 other-work currency edit. Evidence: phase2-browser-final.txt / phase2-browser-final.err; source under rework/legacy-typo-frontend/e2e. One skipped generic-registration test requires explicit owned opt-in fixture; registration API checks ran under SC01. Browser result covers named portions only, not every scenario step. Synthetic browser-e2e.db only; working DB/VM not accessed.


### Final regression evidence for this increment
Full backend:1265 tests in560.196s, OK,333 opt-in skips (phase2-backend.err). Final field-by-field historical-dimension test was added after discovery started and passed in focused22-test rerun. Frontend32/32; build162 modules passed; browser42 passed/1 opt-in skip. Scope remains PARTIAL/IN PROGRESS per checklist, no cutover approval. Root reports mirrored into versioned backend docs/phase2 by scripts.phase2_qa --archive.
