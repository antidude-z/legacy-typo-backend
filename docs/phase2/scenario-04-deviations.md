# Scenario 04 — Two-sided polygraphic multi-pass job

## Run and scope

Status: **NOT RUN**. Local Phase 2 only. Synthetic disposable SQLite fixtures;
guarded separately owned MySQL tests and browser workflows recorded when executed.
No VM/working-database access. See workspace scenarios.md for the full checklist.

## Check results

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Full scenario checklist | scenarios.md scenario 04 | All listed workflow/role/artifact/invariant checks | Pending execution and coverage reconciliation | NOT RUN | No Phase 1 result counted as a Phase 2 run |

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
| `tests.test_blank_calculation.BlankCalculationTests.test_afterprint_material_is_breakdown_only_like_php` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_afterprint_then_printer_waste_and_imagesetter` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_blank_metadata_contains_dependent_reference_data` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_blank_production_derives_plates_and_preserves_fixed_override` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_blank_production_rejects_ambiguous_imposition_and_missing_wide_area` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_calculation_diagnostics_reject_zero_imposition_and_malformed_factor` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_fractional_sheet_rounding` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_missing_price_is_explicit` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_no_sheet_divisor_matches_empty_legacy_steps` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_parameter_formats_and_zero` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_stored_paper_price_and_persistence` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_wide_uses_area_and_stored_material_price` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_zero_afterprint_factor_is_not_clamped` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_calculation_matrix.CalculationMatrixTests.test_afterprint_weight_boundaries_wide_mode_and_fractional_counts` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_calculation_matrix.CalculationMatrixTests.test_all_order_types_quantity_rounding_markups_and_repeatability` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_calculation_matrix.CalculationMatrixTests.test_price_dates_tiers_deleted_prices_and_currency_cross_rates` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_calculation_matrix.CalculationMatrixTests.test_printer_one_pass_separate_pass_and_missing_dependencies` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_additive_schema_upgrade_preserves_existing_rows` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_blank_component_and_markup_aggregation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_compilation_fitting_stages_and_material_breakdown` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_compilation_missing_price_is_explicit` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_create_order_defaults_sale_total_without_replacing_it_on_calculation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_create_order_preserves_sale_total_and_wide_dimensions` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_cumulative_fitting_changes_blanks_not_saved_quantity` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_detail_exposes_calculated_and_sale_totals_separately` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_multi_imposition_print_iterations_and_production_metadata_round_trip` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_other_work_markup_and_deleted_assignment` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_other_work_missing_assigned_price_is_explicit` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_other_work_uses_assigned_price_and_current_rate` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_export_preserves_snapshot_sale_total_and_enforces_reader_permission` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyComponentTests.test_aggregate_only_snapshot_is_diagnosed_not_guessed` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyComponentTests.test_component_subtotals_inactive_coefficients_and_materials_not_extra_charges` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyComponentTests.test_formula_text_and_nonfinite_costs_are_safe` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyComponentTests.test_multiple_blanks_and_canonical_iterations_are_not_double_counted` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyComponentTests.test_review_reproduction_paper_100_print_10_is_130` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |

Tests run: 59; failures: 0; errors: 0; skips: 0.

Scenario status: **IN PROGRESS** pending full checklist coverage reconciliation.

## Full checklist reconciliation — local Phase 2

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Separate-pass printer and imposition | 101 sheets, 4/4 on 2-color separate process: payments [22,22], cost 55, final sheets 109 | scenarios.md scenario 04 | 101 sheets, 4/4 on 2-color separate process: payments [22,22], cost 55, final sheets 109 | PASS | phase2-sc04.err; named test sources; separate browser evidence below |
| Stage material/markup/snapshot components | Blank/matrix/order/economy expected-value fixtures | scenarios.md scenario 04 | Blank/matrix/order/economy expected-value fixtures | PASS | phase2-sc04.err; named test sources; separate browser evidence below |
| Invalid zero printing/divisors and missing price/process | Preflight/API and helper diagnostics; missing prices remain explicit missing_prices, not invented zero-priced success | scenarios.md scenario 04 | Preflight/API and helper diagnostics; missing prices remain explicit missing_prices, not invented zero-priced success | PASS | phase2-sc04.err; named test sources; separate browser evidence below |
| Complete new multi-blank browser configuration and physical output | Existing F03/F11 browser portions only | scenarios.md scenario 04 | Existing F03/F11 browser portions only | NOT RUN | phase2-sc04.err; named test sources; separate browser evidence below |

**Outcome: PARTIAL / IN PROGRESS**, not scenario acceptance. Executed checks above are evidence, not substitutes for unrun scope. No unexpected shared-data mutation observed. No working DB/VM was used.

### Browser execution evidence — 2026-11-28

Default local Playwright harness after SC03-D01/SC10-D01 fixes: **42 passed, one opt-in registration skip in 1.4m**. Relevant executed workflows: F03 production controls and F11 print iteration reopen. Evidence: phase2-browser-final.txt / phase2-browser-final.err; source under rework/legacy-typo-frontend/e2e. One skipped generic-registration test requires explicit owned opt-in fixture; registration API checks ran under SC01. Browser result covers named portions only, not every scenario step. Synthetic browser-e2e.db only; working DB/VM not accessed.


### Deviation assessment for executed checks
No additional confirmed application deviations observed in this scenario's executed checks. Shared fixes SC03-D01 (harness) and SC10-D01 (confirmation test) are recorded once in their owner pairs; SC05-D01 applies to historical wide recalculation also relevant to SC09. This is not a claim about NOT RUN/BLOCKED rows. Retain outstanding checklist and business decisions above.


### Final regression evidence for this increment
Full backend:1265 tests in560.196s, OK,333 opt-in skips (phase2-backend.err). Final field-by-field historical-dimension test was added after discovery started and passed in focused22-test rerun. Frontend32/32; build162 modules passed; browser42 passed/1 opt-in skip. Scope remains PARTIAL/IN PROGRESS per checklist, no cutover approval. Root reports mirrored into versioned backend docs/phase2 by scripts.phase2_qa --archive.

### Execution 2026-11-30T17:05:17+00:00

backend 5e39111, frontend af0270e. Disposable fixtures only.

The following are individually rerun regression checks selected for this scenario.
They do not establish that every full-workflow step has been executed.

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| `tests.test_blank_calculation.BlankCalculationTests.test_afterprint_material_is_breakdown_only_like_php` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_afterprint_then_printer_waste_and_imagesetter` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_blank_metadata_contains_dependent_reference_data` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_blank_production_derives_plates_and_preserves_fixed_override` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_blank_production_rejects_ambiguous_imposition_and_missing_wide_area` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_calculation_diagnostics_reject_zero_imposition_and_malformed_factor` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_fractional_sheet_rounding` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_missing_price_is_explicit` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_no_sheet_divisor_matches_empty_legacy_steps` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_parameter_formats_and_zero` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_stored_paper_price_and_persistence` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_wide_uses_area_and_stored_material_price` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_blank_calculation.BlankCalculationTests.test_zero_afterprint_factor_is_not_clamped` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_calculation_matrix.CalculationMatrixTests.test_afterprint_weight_boundaries_wide_mode_and_fractional_counts` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_calculation_matrix.CalculationMatrixTests.test_all_order_types_quantity_rounding_markups_and_repeatability` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_calculation_matrix.CalculationMatrixTests.test_price_dates_tiers_deleted_prices_and_currency_cross_rates` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_calculation_matrix.CalculationMatrixTests.test_printer_one_pass_separate_pass_and_missing_dependencies` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_additive_schema_upgrade_preserves_existing_rows` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_blank_component_and_markup_aggregation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_compilation_fitting_stages_and_material_breakdown` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_compilation_missing_price_is_explicit` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_create_order_defaults_sale_total_without_replacing_it_on_calculation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_create_order_preserves_sale_total_and_wide_dimensions` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_cumulative_fitting_changes_blanks_not_saved_quantity` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_detail_exposes_calculated_and_sale_totals_separately` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_multi_imposition_print_iterations_and_production_metadata_round_trip` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_other_work_markup_and_deleted_assignment` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_other_work_missing_assigned_price_is_explicit` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_order_calculation.OrderCalculationTests.test_other_work_uses_assigned_price_and_current_rate` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_export_preserves_snapshot_sale_total_and_enforces_reader_permission` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyAPITests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyComponentTests.test_aggregate_only_snapshot_is_diagnosed_not_guessed` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyComponentTests.test_component_subtotals_inactive_coefficients_and_materials_not_extra_charges` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyComponentTests.test_formula_text_and_nonfinite_costs_are_safe` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyComponentTests.test_multiple_blanks_and_canonical_iterations_are_not_double_counted` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_economy_components.EconomyComponentTests.test_review_reproduction_paper_100_print_10_is_130` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 04` |

Tests run: 59; failures: 0; errors: 0; skips: 0.

Scenario status: **IN PROGRESS** pending full checklist coverage reconciliation.

## Full checklist reconciliation — local Phase 2

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Separate-pass printer and imposition | 101 sheets, 4/4 on 2-color separate process: payments [22,22], cost 55, final sheets 109 | scenarios.md scenario 04 | 101 sheets, 4/4 on 2-color separate process: payments [22,22], cost 55, final sheets 109 | PASS | phase2-sc04.err; named test sources; separate browser evidence below |
| Stage material/markup/snapshot components | Blank/matrix/order/economy expected-value fixtures | scenarios.md scenario 04 | Blank/matrix/order/economy expected-value fixtures | PASS | phase2-sc04.err; named test sources; separate browser evidence below |
| Invalid zero printing/divisors and missing price/process | Preflight/API and helper diagnostics; missing prices remain explicit missing_prices, not invented zero-priced success | scenarios.md scenario 04 | Preflight/API and helper diagnostics; missing prices remain explicit missing_prices, not invented zero-priced success | PASS | phase2-sc04.err; named test sources; separate browser evidence below |
| New multi-blank browser configuration | phase2-production poly: two4/4 blanks, separate passes, materials/finishing and all works; numeric API counterpart | scenarios.md scenario 04 | phase2-production poly: two4/4 blanks, separate passes, materials/finishing and all works; numeric API counterpart | PASS | phase2-sc04.err; named test sources; separate browser evidence below |
| Physical output approval | Office software and staff physical printing cannot be automated locally | scenarios.md scenario 04 | Office software and staff physical printing cannot be automated locally | BLOCKED | phase2-sc04.err; named test sources; separate browser evidence below |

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
