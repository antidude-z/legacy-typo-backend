# Scenario 02 — Safe employee administration

## Run and scope

Status: **NOT RUN**. Local Phase 2 only. Synthetic disposable SQLite fixtures;
guarded separately owned MySQL tests and browser workflows recorded when executed.
No VM/working-database access. See workspace scenarios.md for the full checklist.

## Check results

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Full scenario checklist | scenarios.md scenario 02 | All listed workflow/role/artifact/invariant checks | Pending execution and coverage reconciliation | NOT RUN | No Phase 1 result counted as a Phase 2 run |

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
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.EmployeeAuthorizationReviewTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_employee_authorization.MySQLEmployeeAuthorizationReviewTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_credential_revocation.CredentialRevocationTests.test_employee_password_reset_rejects_old_password_session_and_remember` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_credential_revocation.CredentialRevocationTests.test_existing_user_table_upgrade_preserves_all_old_columns` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_credential_revocation.CredentialRevocationTests.test_lifecycle_and_identity_changes_never_revive_old_cookies` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_credential_revocation.CredentialRevocationTests.test_missing_password_fingerprint_is_rejected` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_credential_revocation.CredentialRevocationTests.test_remembered_login_replaces_previous_token_but_not_other_sessions` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_credential_revocation.CredentialRevocationTests.test_security_stamp_migration_preserves_legacy_credentials_and_is_repeatable` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_s12_final.AuditInitializationTests.test_guest_employee_read_denial_is_durable` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_s12_final.AuditInitializationTests.test_initialize_creates_private_store_before_first_event` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_s12_final.AuditTests.test_bulk_delete_alert_and_readonly_view` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_s12_final.AuditTests.test_denied_and_successful_delete_attributable_and_secret_free` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_s12_final.AuditTests.test_guest_privileged_denial_is_recorded` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_s12_final.AuditTests.test_intent_failure_prevents_mutation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_s12_final.AuditTests.test_matrix_and_operator_changes_are_audited` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_s12_final.AuditTests.test_outcome_failure_leaves_intent_and_requires_reconciliation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_s12_final.GenericResponseTests.test_delivery_failure_and_unknown_account_have_identical_response` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_review_s12_final.GenericResponseTests.test_existing_new_registration_same_response_and_no_session` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_admin_concurrency.MySQLAdminConcurrencyTests.test_competing_demotions_preserve_exactly_one_effective_admin` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_admin_concurrency.MySQLAdminConcurrencyTests.test_matrix_revocation_competes_with_operator_demotion` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | BLOCKED | BLOCKED | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_admin_concurrency.SQLiteAdminConcurrencyTests.test_competing_demotions_preserve_exactly_one_effective_admin` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |
| `tests.test_admin_concurrency.SQLiteAdminConcurrencyTests.test_matrix_revocation_competes_with_operator_demotion` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 02` |

Tests run: 44; failures: 0; errors: 0; skips: 14.

Scenario status: **IN PROGRESS** pending full checklist coverage reconciliation.

## Full checklist reconciliation — local Phase 2

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Employee domain/lifecycle/delegation and credential revocation | Employee/credential/audit modules; real session/cookie tests | scenarios.md scenario 02 | Employee/credential/audit modules; real session/cookie tests | PASS | phase2-sc02.err; named test sources; separate browser evidence below |
| Durable audit secret exclusion and failure containment | test_review_s12_final audit fixtures | scenarios.md scenario 02 | test_review_s12_final audit fixtures | PASS | phase2-sc02.err; named test sources; separate browser evidence below |
| Concurrency and least-effective-admin checks on MySQL | SQLite concurrency class contains 14 opt-in skips in this run | scenarios.md scenario 02 | SQLite concurrency class contains 14 opt-in skips in this run | NOT RUN | phase2-sc02.err; named test sources; separate browser evidence below |
| Employee browser administration | employee-delegation and credential-revocation workflows | scenarios.md scenario 02 | employee-delegation and credential-revocation workflows | NOT RUN | phase2-sc02.err; named test sources; separate browser evidence below |

**Outcome: PARTIAL / IN PROGRESS**, not scenario acceptance. Executed checks above are evidence, not substitutes for unrun scope. No unexpected shared-data mutation observed. No working DB/VM was used.

### Browser execution evidence — 2026-11-28

Default local Playwright harness after SC03-D01/SC10-D01 fixes: **42 passed, one opt-in registration skip in 1.4m**. Relevant executed workflows: employee-delegation, credential-revocation. Evidence: phase2-browser-final.txt / phase2-browser-final.err; source under rework/legacy-typo-frontend/e2e. One skipped generic-registration test requires explicit owned opt-in fixture; registration API checks ran under SC01. Browser result covers named portions only, not every scenario step. Synthetic browser-e2e.db only; working DB/VM not accessed.


### Deviation assessment for executed checks
No additional confirmed application deviations observed in this scenario's executed checks. Shared fixes SC03-D01 (harness) and SC10-D01 (confirmation test) are recorded once in their owner pairs; SC05-D01 applies to historical wide recalculation also relevant to SC09. This is not a claim about NOT RUN/BLOCKED rows. Retain outstanding checklist and business decisions above.


### Final regression evidence for this increment
Full backend:1265 tests in560.196s, OK,333 opt-in skips (phase2-backend.err). Final field-by-field historical-dimension test was added after discovery started and passed in focused22-test rerun. Frontend32/32; build162 modules passed; browser42 passed/1 opt-in skip. Scope remains PARTIAL/IN PROGRESS per checklist, no cutover approval. Root reports mirrored into versioned backend docs/phase2 by scripts.phase2_qa --archive.
