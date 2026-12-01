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

### Execution 2026-11-30T17:05:57+00:00

backend 5e39111, frontend af0270e. Disposable fixtures only.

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

### SC06-D01 policy approval and pre-fix reproduction — 2026-11-30
User explicitly selected: Highest price-row ID wins (most recently added row).
This supplies the missing third ordering key, after legacy quantity threshold DESC
and effective date DESC. No rate tie rule inferred. Updated permanent exact-tie
regression reproduced old ID94001 instead of approved94002 on SQLite before fix.
Expected: highest eligible nondeleted ID only breaks exact date/threshold ties;
threshold/date precedence, current-rate conversion and saved paper snapshots stay
unchanged. Both engines and SQLite must agree; no historical bulk recalculation.

### Execution 2026-11-30T17:45:02+00:00

backend 9e5dbc0, frontend eae951c. Disposable fixtures only.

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
| `tests.test_phase2_workflows.PriceScenarioTests.test_equal_threshold_date_ties_choose_highest_id` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |
| `tests.test_phase2_price_ties.PriceTieTests.test_highest_id_breaks_only_exact_eligible_ties_and_keeps_saved_snapshot` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.phase2_qa --scenario 06` |

Tests run: 26; failures: 0; errors: 0; skips: 0.

Scenario status: **IN PROGRESS** pending full checklist coverage reconciliation.

## SC06-D01 approved deterministic pricing — 2026-11-30
User explicitly approved Highest price-row ID wins (most recently added row).
Legacy Price.scopeActual supplies threshold DESC and date DESC only; highest ID
is now the approved third key, not a fabricated legacy requirement. Original
pre-fix updated regression observed94001 instead of94002; retained above.
resolve_price is the shared effective selector for APIs/catalog/current component
pricing. Added Price.id DESC after existing priorities; currency/rate selection,
manual/stored blank price and historical bytes unchanged. New tests exclude deleted,
future and above-threshold rows; higher ID cannot override better threshold/date;
new blank snapshots9, later exact-tie catalog11 resolves11 while saved blank remains9
and read-only calculation paper cost stays90 for10 sheets. Direct price API selects
highest eligible ID. No writes during lookup/preview, exact modeled-table equality.
SQLite focused18/18; scenario06 batch26/26; owned MySQL P2T1/1 InnoDB and1/1
MyISAM no skips; final preview assertion rechecked separately after initial run.
Full browser46 passed/1 opt-in skip; frontend33/33+build passed. Full historical
import reconciliation54 source tables preserved;11/11 historical/session cases
in51.516s no skips; dump hash unchanged; owned container removed. Full backend
result appended when complete. Local branch fix, no remote or working DB access.
SC06-D01 no longer blocked by a business decision. Prior blocked rows retained as
history, superseded by this explicit approval and retest. Production TLS/staff
inventory, current banking/physical print and operational engine conversion/recovery
remain human/environment gates. Broader exhaustive combinations are not claimed.

SC06-D01 final retest: backend1359 tests in621.098s OK365 explicit opt-in skips (phase2f-backend.err); scenario06 26/26; additional currency/economy/deduction neighbors41/41. Latest API+preview assertions pass SQLite and P2T1/1 InnoDB1/1 MyISAM, no skips (phase2f-ties-complete.err). Browser46passed/1 default opt-in skip, frontend33/33 and build passed; historical11/11, source unchanged, container removed. Credential-free evidence updated in docs/phase2/historical-import-evidence.json. No production changes. Earlier exact-tie blockers superseded solely by explicit user policy approval.

### Execution 2026-12-01T07:04:41+00:00

backend b275beb, frontend eae951c. Disposable fixtures only.

The following are individually rerun regression checks selected for this scenario.
They do not establish that every full-workflow step has been executed.

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| `tests.test_price_records.PriceRecordsTests.test_context_labels_for_printer_stage` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_crud_and_hard_delete` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_default_creation_detail_and_current_catalog_price` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_invalid_values_and_ownership` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_permissions_and_catalog` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_read_only_permissions_and_ownership_on_delete` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_sorting_and_pagination` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_currency_conversion` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_current_zero_threshold_prices_and_markups` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_deleted_operations_and_references_are_excluded` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_inactive_markup_does_not_hide_cost_breakdown` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_missing_prices_are_zero_and_explicit` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_equal_threshold_date_ties_choose_highest_id` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_price_ties.PriceTieTests.test_highest_id_breaks_only_exact_eligible_ties_and_keeps_saved_snapshot` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |

Tests run: 26; failures: 0; errors: 0; skips: 0.

Scenario status: **IN PROGRESS** pending full checklist coverage reconciliation.

### Execution 2026-12-01T07:05:06+00:00

backend b275beb, frontend eae951c. Disposable fixtures only.

The following are individually rerun regression checks selected for this scenario.
They do not establish that every full-workflow step has been executed.

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| `tests.test_price_records.PriceRecordsTests.test_context_labels_for_printer_stage` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_crud_and_hard_delete` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_default_creation_detail_and_current_catalog_price` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_invalid_values_and_ownership` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_permissions_and_catalog` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_read_only_permissions_and_ownership_on_delete` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_price_records.PriceRecordsTests.test_sorting_and_pagination` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_currency_conversion` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_current_zero_threshold_prices_and_markups` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_deleted_operations_and_references_are_excluded` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_inactive_markup_does_not_hide_cost_breakdown` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_work_pricing.WorkPricingTests.test_missing_prices_are_zero_and_explicit` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_admin_can_disable_peer_but_cannot_revoke_last_admin_grant` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_delegated_editor_can_manage_equal_or_weaker_role_and_credentials` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_delegation_choices_creation_aliases_and_revocation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_domain_and_lifecycle_grants_are_both_required` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_equal_threshold_date_ties_choose_highest_id` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_last_admin_demotion_by_cli_and_repeated_matrix_revocation_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_privileged_target_and_self_role_change_are_denied` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_profile_editor_cannot_reset_credentials_or_fire_equal_target` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_role_and_credential_escalation_require_explicit_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_roleless_and_reader_denials_preserve_every_table` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_security_admin_still_requires_sensitive_action_grants` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_self_delete_and_firing_are_rejected_without_changes` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_workflows.PriceScenarioTests.test_stronger_non_admin_target_is_protected_even_with_delegation` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |
| `tests.test_phase2_price_ties.PriceTieTests.test_highest_id_breaks_only_exact_eligible_ties_and_keeps_saved_snapshot` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | PASS | PASS | `python -W error -m scripts.qa.phase2_qa --scenario 06` |

Tests run: 26; failures: 0; errors: 0; skips: 0.

Scenario status: **IN PROGRESS** pending full checklist coverage reconciliation.
