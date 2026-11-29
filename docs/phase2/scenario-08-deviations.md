# Scenario 08 — Payroll eligibility, snapshots and duplicates

## Run and scope

Status: **NOT RUN**. Local Phase 2 only. Synthetic disposable SQLite fixtures;
guarded separately owned MySQL tests and browser workflows recorded when executed.
No VM/working-database access. See workspace scenarios.md for the full checklist.

## Check results

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Full scenario checklist | scenarios.md scenario 08 | All listed workflow/role/artifact/invariant checks | Pending execution and coverage reconciliation | NOT RUN | No Phase 1 result counted as a Phase 2 run |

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
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_concurrent_creates_claim_once_and_reuse_same_period` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_current_rows_refresh_keep_percent_and_release_ineligible_claims` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_historical_duplicate_audit_and_draft_refusal_preserve_paid_snapshot` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_paid_and_unpaid_claims_block_new_period_and_backlog_remains_eligible` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.DeductionAdapterTests.test_empty_malformed_and_nonfinite_values_do_not_crash` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.DeductionAdapterTests.test_known_snapshot_shapes_and_php_roundtrip` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.DeductionAdapterTests.test_multiple_iterations_list_stages_materials_and_no_summary_double_count` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.DeductionAdapterTests.test_review_minimal_reproduction_and_compilation_without_blanks` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_concurrent_creates_claim_once_and_reuse_same_period` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_current_rows_refresh_keep_percent_and_release_ineligible_claims` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_historical_duplicate_audit_and_draft_refusal_preserve_paid_snapshot` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_paid_and_unpaid_claims_block_new_period_and_backlog_remains_eligible` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_claims.PayrollClaimTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_concurrent_creates_claim_once_and_reuse_same_period` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_create_percent_edit_reopen_export_and_paid_preservation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_current_rows_refresh_keep_percent_and_release_ineligible_claims` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_historical_duplicate_audit_and_draft_refusal_preserve_paid_snapshot` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_paid_and_unpaid_claims_block_new_period_and_backlog_remains_eligible` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_real_calculation_snapshot_finishing_and_compilation_materials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll_deductions.PayrollDeductionTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll.PayrollTests.test_create_refreshes_eligible_orders_and_updates_percent` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll.PayrollTests.test_export_paid_snapshot_and_access_checks` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll.PayrollTests.test_paid_statement_is_immutable` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_payroll.PayrollTests.test_payroll_xls_export_contains_statement_rows_and_totals` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_s10_authorization.S10AuthorizationTests.test_first_employee_delete_and_revocation_follow_capabilities` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_s10_authorization.S10AuthorizationTests.test_main_options_and_production_diagnostics` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_s10_authorization.S10AuthorizationTests.test_matrix_admin_grant_revocation_and_unchanged_denials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_s10_authorization.S10AuthorizationTests.test_payroll_reader_cannot_mutate_and_revocation_is_immediate` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_s10_authorization.S10AuthorizationTests.test_pricing_individual_grants_revocation_and_capabilities` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |
| `tests.test_review_s10_authorization.S10AuthorizationTests.test_settings_individual_grant_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 08` |

Tests run: 76; failures: 0; errors: 0; skips: 0.

Scenario status: **IN PROGRESS** pending full checklist coverage reconciliation.

## Full checklist reconciliation — local Phase 2

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Global duplicate exclusion and backlog | January draft/paid claims block February/March; current rows refresh; duplicate audit | scenarios.md scenario 08 | January draft/paid claims block February/March; current rows refresh; duplicate audit | PASS | phase2-sc08.err; named test sources; separate browser evidence below |
| Deduction/percent/XLS/paid stability | 200 sale -42 materials -5 works -10 contractors =>4.29 at3%,7.15 at5%; paid rows unchanged | scenarios.md scenario 08 | 200 sale -42 materials -5 works -10 contractors =>4.29 at3%,7.15 at5%; paid rows unchanged | PASS | phase2-sc08.err; named test sources; separate browser evidence below |
| Concurrent create/refresh on disposable MySQL | Owned Docker F09 harness:16/16 InnoDB and16/16 MyISAM; no duplicates | scenarios.md scenario 08 | Owned Docker F09 harness:16/16 InnoDB and16/16 MyISAM; no duplicates | PASS | phase2-sc08.err; named test sources; separate browser evidence below |
| Negative margin and paid reopening policy | Explicit domain approval still unresolved; no paid rewrite | scenarios.md scenario 08 | Explicit domain approval still unresolved; no paid rewrite | BLOCKED | phase2-sc08.err; named test sources; separate browser evidence below |
| Payroll browser | F09/F10 and payroll authorization/export workflows | scenarios.md scenario 08 | F09/F10 and payroll authorization/export workflows | NOT RUN | phase2-sc08.err; named test sources; separate browser evidence below |

**Outcome: PARTIAL / IN PROGRESS**, not scenario acceptance. Executed checks above are evidence, not substitutes for unrun scope. No unexpected shared-data mutation observed. No working DB/VM was used.

### Browser execution evidence — 2026-11-28

Default local Playwright harness after SC03-D01/SC10-D01 fixes: **42 passed, one opt-in registration skip in 1.4m**. Relevant executed workflows: F09 claims, F10 deductions, payroll authorization/export. Evidence: phase2-browser-final.txt / phase2-browser-final.err; source under rework/legacy-typo-frontend/e2e. One skipped generic-registration test requires explicit owned opt-in fixture; registration API checks ran under SC01. Browser result covers named portions only, not every scenario step. Synthetic browser-e2e.db only; working DB/VM not accessed.


### Phase 2 MySQL concurrency
Owned disposable tmpfs mysql:8.0 harness --finding F09 passed16/16 InnoDB in33.957s and16/16 MyISAM in29.130s. Guarded typography_runtime_test only; unique temporary account; container removed. Tests cover simultaneous creates and competing refreshes with independent real sessions. No duplicate claims; working database never connected. Logs phase2-payroll-mysql.txt/.err.


### Deviation assessment for executed checks
No additional confirmed application deviations observed in this scenario's executed checks. Shared fixes SC03-D01 (harness) and SC10-D01 (confirmation test) are recorded once in their owner pairs; SC05-D01 applies to historical wide recalculation also relevant to SC09. This is not a claim about NOT RUN/BLOCKED rows. Retain outstanding checklist and business decisions above.


### Final regression evidence for this increment
Full backend:1265 tests in560.196s, OK,333 opt-in skips (phase2-backend.err). Final field-by-field historical-dimension test was added after discovery started and passed in focused22-test rerun. Frontend32/32; build162 modules passed; browser42 passed/1 opt-in skip. Scope remains PARTIAL/IN PROGRESS per checklist, no cutover approval. Root reports mirrored into versioned backend docs/phase2 by scripts.phase2_qa --archive.


### SC08-D01 — deleted bill remains eligible for draft commission

Continuation baseline backend23020ed/frontend0b60bfe. Real-session fixture order95101,
bill95101 paid/closed/filed, total100, manager synthetic target. Draft contains salary3.
Authorized DELETE bill returns200 and preserves order.bill_id. Refresh draft still
contains the order/salary3 instead of excluding the unavailable bill. Current query
filters deleted orders but not deleted bills; unlike normal ORM bill relationship
usage this explicit join bypasses soft-delete semantics. Financial integrity P1.
Invariant: draft eligibility requires an active paid/closed/filed bill; restore may
reestablish eligibility, paid snapshots never change. Source: scenarios07/08/10 and
legacy refresh's bill-availability check (not its raw new-order query bug).
Record before fix. Test test_deleted_bill_releases_draft_claim_and_restore_reestablishes_eligibility
reproduces failure on SQLite. No working data involved.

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


### SC08-D02 — invalid draft edit silently changes salary / malformed payloads
Baseline3805d59/83f5ba6. Synthetic real-session draft, salary0, commission3.
PATCH salary='garbage' returns200 because _number silently maps malformed text to0.
NaN/infinite/precision/range and malformed markup shape/IDs are likewise not safely
validated before assignments. Invariant: invalid financial input must return422
with every modeled table unchanged; valid partial percentage edits preserve omitted
salary. Numeric(8,2) salary bound and existing0..15 percent contract are authoritative.
Record before fix; permanent invalid-payload test reproduced200 instead of422.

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

2026-11-29 shared historical evidence: SC09-D03 full local import54 tables, all-original-column preservation across compatibility upgrades, repeated bootstrap accounts/grants/financial invariants,11/11 historical/session cases no skips. See scenario09 report and phase2d-fullclone-complete. This covers historical samples only; this scenario remains PARTIAL with prior NOT RUN/BLOCKED scope.
