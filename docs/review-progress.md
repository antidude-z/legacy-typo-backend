# Phase 1 review remediation

Phase 2 started locally on 2026-11-28 after backend ddf60e8 / frontend f9c90c6.
Exactly twenty scenario reports are initialized in the workspace scenario-reports
directory. Selected checks have run; full scenario acceptance remains IN PROGRESS.
See the appended Phase 2 evidence and individual report pairs for unrun scope.

## Finding register

| Finding | Status | Evidence / next step |
|---|---|---|
| S01 | verified | Domain/lifecycle gates, self-disable and privileged-target restrictions, shared writer serialization, projected last-admin invariant; verified on SQLite and isolated MySQL InnoDB/MyISAM. See completion evidence below. |
| S02 | in progress | Default-disabled registration and pending-account business admission verified locally; 242 backend tests OK (19 MySQL skips), 17 Chromium workflows pass. Disposable MySQL admission verification and pre-rollout account inventory remain; no deployment. |
| S03 | fixed | Phase 1 implementation and local SQLite/MySQL InnoDB/MyISAM/browser acceptance complete. Production role-grant approval and Phase 2 scenarios are separate pending rollout gates; see completion evidence below. |
| S04 | fixed | Phase 1 SQLite/MySQL/browser acceptance passed; backed up and deployed on 2026-11-26 with unchanged business checksums and role grants. Phase 2 remains deferred. |
| S05 | fixed | Phase 1 SQLite/MySQL/browser validation passed; deployed 2026-11-26 with unchanged business checksums, grants and pending accounts against a fresh baseline including the developer-created bill. |
| S06 | fixed | Explicit bill/payment domain-delete and lifecycle conjunction; 597 backend tests OK (204 skips), 4 tests per MySQL engine and 23 browser workflows pass. Backed up/deployed 2026-11-26 with unchanged business checksums and role grants. |
| S07 | fixed | Shared credential revocation/security stamp, lifecycle and recovery policy verified; 607 backend tests OK (209 skips), 6 S07 cases per MySQL engine and 24 browser workflows passed. Schema-aware rollout completed 2026-11-26 with preserved user values/business data/grants. |
| S08 | fixed | Logout rotates the account security stamp under the serialized security writer, clears remember credentials and the local session, and expires the remember cookie. Copied signed session and remember cookies are rejected after logout. Deployed and independently verified 2026-11-26. |

## S08 deployment — 2026-11-26

S08 was packaged from the pushed backend/frontend commits into
`s08-source.tar.gz`, SHA-256
`c8ba4389bfe1bdc8fa2cfd1af3fadea8e6efa3ebf3e615c4c379d2de886ce153`, and
verified remotely before image builds. A fresh live backup was captured at the
path recorded in `/root/backups/s08-latest-path`; database, checkout/config and
backend-data archives passed gzip/tar and SHA256SUMS checks. The backup health
probe saw transient 502 responses while services restarted, but subsequent
read-only inspection confirmed the pre-deploy S07 services healthy and all
health/session/root endpoints returned 200.

Candidate images `s08-candidate-backend` and `s08-candidate-frontend` built
successfully. The additive migration command applied successfully with stdin
closed; deployment recreated only backend/frontend under the MySQL profile.
`rework_mysql_data` remained mounted and MySQL was not recreated. Independent
verification returned `S08_VERIFY_OK` / `SSH_EXIT=0`: all services healthy,
source hashes matched the candidate, pre/post user/business/grant invariants
matched, the rollback image remained available, and the guest employee route
returned 401. No business data mutation was performed.

VM checkout synchronization returned `S08_SYNC_OK` / `SSH_EXIT=0` at backend
`55eab8c4cf064b0474e719fc5d1ddbbb371c0b7d` and frontend
`aea6954083dcd1b16f519a6540919600deeb9969`. Both remote checkouts were clean.
| S09 | fixed | Initialization preserves imported role grants and users when the schema marker is missing; fresh baseline seeding is explicit and previewable. SQLite/InnoDB/MyISAM acceptance, backup, deployment, independent verification, publication, and VM synchronization completed 2026-11-26; see docs/s09-initialization.md. |

## S09 deployment — 2026-11-26

Packaged and remotely verified source archive SHA-256:
`2206e5917f5b0789d087529632573e1fd0d9082f8d18a6bfb9cac2c5aabf669f`.
Fresh backup: `/root/backups/s09-20261126T145626Z`; database, checkout/config,
and backend-data archives passed integrity and SHA256SUMS checks. The backup
restart probe briefly observed services in health-starting/502 state; follow-up
read-only inspection confirmed S08 backend/frontend/MySQL healthy before rollout.

S09 candidate images built and deployed under the MySQL profile. No migration or
business-data write was performed; only backend/frontend were recreated and
`rework_mysql_data` was retained. The live candidate preview reported `mode:
upgrade` with zero grant additions and zero removals. Pre/post exact user-column
digests (including `security_stamp`), business counts/checksums, and role grants
matched; the accountant payer-edit grant remained present. Candidate services,
MySQL volume, rollback image, source hashes, and guest employee 401 passed
independent verification: `S09_VERIFY_OK`, `SSH_EXIT=0`.

Published backend commit: `2d70291931d25a848a84677e96164d22a3298705`.
Frontend remained at published `aea6954083dcd1b16f519a6540919600deeb9969`.
Final VM checkout synchronization returned `S09_SYNC_OK`, `SSH_EXIT=0`; both
checkouts are clean. This is Phase 1 evidence, not Phase 2 scenario acceptance.
| S10 | fixed | Exact route/policy inventory, real-session grant/revocation coverage and reader-safe payroll. Deployed and independently verified 2026-11-26 UTC after fixing a historical rate-seed precision blocker; all-table/user/grant invariants preserved on retry. 635 backend tests OK (219 skips), 6 S10 and 3 bootstrap tests per MySQL engine, 21 frontend helpers and 25 browser workflows passed. Phase 2 deferred. See docs/s10-authorization-audit.md. |
| S11 | in progress | Cookie-CSRF containment backed up, deployed, independently verified and synchronized 2026-11-26 with unchanged all-table/user/grant invariants. 646 backend tests OK (221 skips), 28 targeted tests, 2 tests per MySQL engine, 21 frontend helpers and 25 browser workflows passed. Production overlay validated but not activated: verified TLS origin/certificate/proxy remains the blocker; HTTP validation access retained. See docs/s11-production-csrf.md. |
| S12 | verified | Discovery, persistent abuse controls, generic registration/recovery responses and durable administrative audit are implemented. Final rollout verification and synchronization evidence is appended below; TLS remains the separate S11 blocker. |
| F01 | verified | Specific bodyless order recalculation route is registered before the generic `{operation}` route; exact browser-shaped POST and generic-operation payload regression pass. Complete Phase 1 backend/frontend/build validation passed; deployment and Phase 2 scenario evidence are recorded separately below. |
| F02 | fixed | Backend and both order forms now preserve negotiated sale total, book volume, and wide width/height with derived format/area. Localized decimal input is parsed server-side and recalculation continues to preserve sale total. Focused backend and frontend contract regressions pass; end-to-end browser acceptance and deployment remain pending. |
| F03 | fixed | Backend blank-production validation/plate derivation and frontend production controls are implemented. Focused blank/order tests and frontend build pass; browser acceptance and deployment remain pending. |
| F04 | fixed | Local-only: server-side paper/material unit-price snapshots, explicit override, reference validation and missing-price errors. API and disposable browser regressions pass; not deployed or pushed. |
| F05 | fixed | Local-only: object parameter contract, safe PHP/JSON storage boundary, explicit order, checkbox defaults, historical preservation and validation; API/browser regressions pass. |
| F06 | fixed | Local-only: validated save-then-calculate sequence, separate save-only close, child-only refresh, dirty-state report gating and durable input freshness checks. Local API/browser regressions pass. |
| F07 | fixed | Local-only: operation create/edit activates the corresponding markup, preserves percentages, upserts missing historical rows and merges activation into dirty parent state. API/browser regressions pass. |
| F08 | fixed | Local-only bespoke title/unit-price/currency/quantity workflow, assigned-price copying and shared-history isolation; SQLite, browser and disposable Docker MySQL validation recorded below. F21/MyISAM atomicity remains separate. |
| F09 | fixed | Local-only global claim exclusion, serialized create/detail/export/update paths, read-only duplicate audit and fail-closed draft reconciliation; SQLite, InnoDB/MyISAM concurrency and browser acceptance passed. Historical reconciliation remains operator-owned. |
| F10 | fixed | Local-only snapshot deduction adapter, contractor-inclusive commission shared by refresh/percent edits, once-per-order compilation materials and paid snapshot preservation; expected-value API/XLS/browser regressions recorded below. |
| F11 | fixed | Versioned additive calculation snapshot DTO, complete print iteration preservation, production identifiers/dimensions/units, normalized legacy/current read adapters, calculation UI and passport material consumers; SQLite, InnoDB/MyISAM, browser and PDF regressions recorded below. |
| F12 | fixed | Economy XLS now emits independently marked paper, imagesetter, print, afterprint, design, redaction, compile and other-work rows; legacy inactive-markup coefficients are explicit, material breakdown and wide rows are informational, and aggregate-only snapshots are diagnosed. Focused workbook/API and full-suite evidence recorded below. |
| F13 | fixed | Passport PDF now consumes the normalized F11 snapshot for print passes, finishing parameters/quantities, compilation stages/materials, other works, material units and blank/order comments; wide-format output remains separate and long instructions paginate. Focused PDF and full-suite evidence recorded below. |
| F14 | fixed | Local controlled recipient/payer requisites, settings UI and XLS content implemented; real-session/workbook and browser acceptance pass. Current banking data and accounting/print approval remain operator-owned rollout gates; see F14 evidence below. |
| F15 | fixed | Shared BIFF8 print metadata for economy/wide/design/payment, saved A3/A4 and orientation, width-fit scaling, print areas and repeat rows; false XLSX capability removed. Serialized-metadata, focused and browser regressions pass; staff office-software/physical print approval remains pending. |
| F16 | fixed | Blank/order mutation failures now retain input and surface HTTP/network diagnostics; submit/delete/restore/copy operations are guarded and confirmed. Existing permission-scoped trash listing/recovery is covered by real-session and browser regressions. Local focused/browser validation passed; deployment and Phase 2 remain pending. |
| F17 | fixed | Positive imposition/processing divisors are enforced at reference and order boundaries; malformed historical factors return diagnostic 422 responses without writes, and calculator helpers no longer silently clamp zero afterprint/printer divisors. Focused validation passed locally; deployment and Phase 2 remain pending. |
| F18 | fixed | Central order/blank value and reference validation, deleted-parent/read scope, historical-orphan preservation, and copy/alias coverage implemented. Focused real-session regressions pass locally; deployment and Phase 2 remain pending. |
| F19 | fixed | Legacy order child bookmarks and hashes map to the current editor tabs with safe same-origin navigation; unsupported paths remain explicit placeholders. Frontend/browser validation passes locally; deployment and Phase 2 remain pending. |
| F20 | fixed | Local-only: wide-printer helper forwards target currency; persisted order/blank calculations explicitly reject non-RUB units before writes. Known-rate, snapshot-preservation and repeatability regressions pass; see appended evidence. |
| F21 | fixed | Local-only: side-effect-free calculation/serialization followed by one service commit, rollback on failure, explicit preview mode and fail-closed MyISAM persistence. SQLite/InnoDB rollback and MyISAM no-write regressions pass; storage-engine rollout gate remains documented. |

## F10 payroll deductions — 2026-11-27 (local only)

## F11 calculation snapshot completeness — 2026-11-27 (local only)

- Reproduced the cited loss: the legacy/current calculation loop accumulated all
  print costs but the rework assigned `details.print` only to the final iteration.
  Legacy afterprint snapshots also use assignment/iteration keyed maps while the
  current calculator uses `steps -> details`; compilation is order-level, not
  blank-level. Existing report/UI consumers each assumed only one shape.
- Recalculation now writes an additive versioned snapshot (`_snapshot_version: 2`,
  `_snapshot_schema: typography.calculation.v2`) while retaining legacy top-level
  keys. Each blank stores `print_iterations` with index, start/end sheet counts,
  status, cost, printer/process identifiers and every stage. The compatibility
  `print` summary contains the total print cost and flattened stages, so existing
  payroll/economy readers remain valid while new consumers can display every pass.
- Blank production details now preserve blank/printer/process/paper/material IDs,
  colors, cutting, comments, dimensions, units, sheet size/format lookup, paper
  format/weight, plate settings and component totals. Print and afterprint stage
  records include identifiers, waste, fitting, repeats/payment counts, costs and
  material IDs/measure units. Afterprint summaries retain initial/final sheet
  counts, count-on-sheet, payment count and assignment parameters.
- New read-only `calculation_snapshot` adapter normalizes PHP keyed maps, JSON/list
  snapshots and current v2 snapshots without writing or consulting live prices.
  It explicitly marks unknown historical completeness and does not fabricate
  missing print passes, dimensions or units. API order detail exposes the adapted
  snapshot; stored bytes are unchanged on reads. Passport materials use the same
  adapter, traversing afterprint iterations and order-level compilation once.
- Calculation UI renders all print iterations, production dimensions, recovered
  sheet format and material units. Passport now uses stored sheet size and the
  normalized material walker. Full production instruction/comment layout remains
  F13; transactional snapshot persistence/crash recovery remains F21.
- Deterministic multi-imposition fixture: 100 printing, two 50-sheet iterations,
  one sheet waste each, stage price 10 => each pass 510 and print total 1020;
  print-stage subtotals equal the component total. Printer field recovers 320x450
  sheet size for cutting 2. Finishing and compilation material measures survive
  PHP serialization and API reload.
- Focused order/snapshot/report/payroll regressions: **53 passed**; API/PDF
  acceptance suite: **32 passed**. Frontend tests: **30 passed**; production build
  passed. Disposable Docker MySQL F11 acceptance: **13/13 InnoDB** and **13/13
  MyISAM**, including API reload, PDF extraction and historical read-only bytes.
- Complete browser suite: **37 passed, 1 opt-in skip in 1.2m**. The F11 workflow
  recalculates, checks both 510 print passes, sheet format and material units,
  reloads, and checks the same production details again. Full backend discovery:
  **1085 tests in 445.519s, OK, 313 opt-in skips**, warnings treated as errors.
  No deployment, push, working-database read/write, or historical snapshot rewrite
  was performed. Root evidence: `f11-backend.err`, `f11-focused-final.err`,
  `f11-mysql.err`, `f11-browser.txt` and companion logs.

## F12 economy markup aggregation — 2026-11-28 (local only)

- Reproduced the review defect in the current builder: one `marked_cost(blank.cost,
  'print')` row applied print markup to a blank aggregate containing paper,
  imagesetter, printing and afterprint. The legacy economy templates calculate
  paper, imagesetter, print, afterprint, compile, design/redaction and other-work
  sections independently from each component's stored markup percentage.
- Added snapshot-only `economy_rows` normalization. It reads component costs from
  F11 details, print iterations, afterprint steps/stages and order-level work
  sections; it never derives a component from the aggregate blank cost when the
  component is unavailable. Aggregate-only historical blanks produce a visible
  diagnostic instead of an invented allocation. Breakdown-only production
  material entries remain visible in a separate informational section and do not
  become a second charge; wide-format rows are likewise informational and excluded
  from the billable grand total.
- Economy rows expose base cost, stored markup percentage, whether that markup was
  active in the calculator, and the marked report cost. The report deliberately
  applies the stored percentage even when `active` is false, matching legacy
  report coefficient semantics; the workbook warning states that this is the
  historical economy view, not the active-calculation total. No order total,
  snapshot bytes, calculator markup totals, payroll value or database row is
  changed by export.
- XLS sections now have component subtotals and a grand total formed only from
  those component subtotals. The cited expected case (paper 100 at 20%, print 10
  at 0%) exports **130**, not 110. The fixture also verifies independent paper,
  plate, print, fitting/non-fitting afterprint, design, compilation and other-work
  values, multiple blanks, canonical print iterations, units, inactive markups,
  formula-safe text and wide-format output.
- Focused economy/report/golden/snapshot/API tests: **24/24 passed**. Full backend
  discovery: **1115 tests in 458.456s, OK, 313 opt-in skips**, warnings treated as
  errors. Frontend tests **30/30 passed** and production build passed. Python
  compilation and diff checks passed.
- Local only: no deployment, remote push, VM access, working-database read/write,
  snapshot rewrite or accounting approval. F13 remains responsible for the full
  production-passport instruction/content contract; F15 remains responsible for
  spreadsheet print metadata. Root evidence: `f12-backend.err` and focused test
  output. The existing F09–F11 disposable database and browser evidence remains
  unchanged.

## F13 passport production instructions/materials — 2026-11-28 (local only)

- Reproduced the cited passport loss against the legacy template: the migrated
  PDF had only a blank summary and a material table, while the legacy passport
  separately rendered print passes, afterprint quantities/parameters and waste,
  compilation operations/stages, other works, and blank/order notes. The previous
  material walker also depended on one direct `stages` shape.
- Passport generation now uses the read-only F11 snapshot adapter and a dedicated
  instruction-row normalizer. It traverses canonical print iterations, legacy
  keyed/current afterprint steps, order-level compilation stages/materials, and
  other works. It emits production sections for print passes, finishing
  parameters/counts/sheet ranges, compilation stages and payment counts, and
  other-work quantities. Material rows retain names, quantities and units.
- Blank comments and order-wide comments are rendered in an escaped, line-break
  preserving notes section. Wide passport retains a separate wide-format section
  with material, dimensions, consumption, pass count and printer. No live catalog
  lookup, snapshot rewrite, price recalculation or unsupported production value is
  introduced. Missing historical data remains blank/diagnosable rather than being
  fabricated.
- ReportLab tables use repeat headers and flowable pagination. A long-instruction
  fixture with 80 finishing stages produces multiple PDF pages and retains the
  final operation and order note. Existing single-page passport and wide-passport
  behavior remains covered.
- Focused report/snapshot/economy acceptance: **32/32 passed** with extracted PDF
  assertions for distinctive finishing/material names, quantities, units,
  compilation stages, comments and pagination. Frontend tests **30/30 passed** and
  production build passed. Full backend discovery: **1117 tests in 456.409s, OK,
  313 opt-in skips**, warnings treated as errors. Python compilation and diff
  checks passed.
- Local only: no deployment, remote push, working-database access, historical
  snapshot rewrite or human print approval. F14 legal/payment fields and F15
  spreadsheet print metadata remain separate blockers. Root evidence:
  `f13-backend.err` and focused test output.

- Inspected the review, legacy payroll refresh/create/update formulas, legacy
  BlankAfterprint/Order calculation structures, current calculators/storage,
  payroll refresh/update/export and UI. Use the legacy refresh/create formula
  consistently: `(sale total - materials - works - contractors) * percent / 100`.
  This deliberately does not reproduce legacy percent-edit omission of contractors
  or repeated compilation materials inside each blank loop.
- New read-only `payroll_costs` adapter normalizes known historical keyed maps and
  current lists/wrappers into material/work/contractor entries. It traverses legacy
  assignment -> iteration -> stages and current steps -> details -> stages,
  supporting keyed/list stages and materials. Summary, stage-work, blank aggregate
  and markup costs are not summed as materials. Compilation is read once from
  the order-level section, including orders without blanks. Reused material IDs
  across different stages/iterations remain separate consumed costs.
- Shared commission helper is used for draft refresh/creation and percent edits.
  Draft export refreshes through the same path; XLS reads the stored row values.
  Paid statements are neither recalculated nor silently repaired; tests preserve
  even a deliberately old paid salary inconsistent with the corrected formula.
  Snapshot bytes are not rewritten by the adapter. Production costing is unchanged;
  no new other-work deduction, markup deduction, nonnegative clamp or economic rule
  outside the F10 review was introduced. Existing payroll numeric storage rounding
  is retained. Accounting approval and paid reconciliation remain rollout gates.
- Deterministic PHP round-trip fixtures assert paper 10 + finishing material 7 +
  compilation material 5 = materials 22. Two blanks give materials 42, works 5,
  contractors 10: sale 200 yields salary 4.29 at 3%, 7.15 at 5%. API save/reopen and
  XLS cells/totals retain those exact values. Paid read/export retain old values.
- Additional actual calculate_order snapshot regression uses two blanks, finishing
  glue and compilation glue: paper 20 + finishing 20 + compilation 20 = materials
  60, not 80. Adapter tests cover multiple iterations, list/keyed stages/materials,
  empty/malformed structures and no summary double counting.
- Focused initial suite: 9/9 passed; actual-calculation test independently passed.
  Final focused and full backend results are recorded below after completion.
- Complete local Chromium suite: **36 passed, 1 opt-in skip in 1.2m**. F10 verifies
  all deduction cells, percent change, reopen, XLS download and paid preservation.
  Frontend unit tests **30/30 passed** and production build passed.
- Docker acceptance uses owned tmpfs MySQL and guarded test-only credentials via
  `python -m scripts.s04_mysql_qa --finding F10`. Initial run passed 17 InnoDB and
  18 MyISAM cases; the extra actual-calculation test was added between engine
  runs. Final rerun from unchanged files is recorded below for consistent counts.
- Local only: no server access, remote push, deployment, schema migration, mass
  recalculation or paid-data repair. F09 concurrency/authorization tests remain in
  the acceptance suite. F11 snapshot completeness and F21 transactional/crash
  recovery remain separate. Phase 2 is not started; scenarios.md was not read.

### F10 final validation

- Focused payroll/deduction/F09/S10 regression suite: **76/76 in 55.796s**, warnings
  treated as errors. Final MySQL acceptance from identical files: **18/18 InnoDB in
  30.037s**, **18/18 MyISAM in 25.402s**, no skips; owned container removed.
- Full browser **36 passed, one opt-in skip**; frontend **30/30** and production
  build passed. Python compilation and both repository diff checks pass.
- Full backend run started before the additional real-calculation test was added;
  that test is covered by final focused and both-engine MySQL runs. Full discovery
  completed: **1026 tests in 429.077s, OK, 299 opt-in skips**, warnings treated as
  errors. This count includes inherited regression classes and is not a claim of
  1026 distinct business acceptance cases.
- Root evidence: `f10-backend.err`, `f10-focused.err`, `f10-mysql-final.err`,
  `f10-browser.txt` and companion error logs. No paid historical reconciliation or
  accounting approval is claimed by automated validation.

## F09 payroll claim integrity — 2026-11-27 (local only)

- Inspected legacy PayrollController backlog selection, current refresh/create/
  update/detail/export, models, authorization, existing lock implementation and
  frontend. Draft refresh now excludes orders assigned to any other statement,
  regardless of period, manager, statement status or orphaned payroll parent.
  Current rows retain their percentage and refresh normally; ineligible current
  rows are released as before. No date filter was added: eligible backlog remains.
- Every payroll create/detail/export/update enters a dedicated database-scoped
  payroll writer lock through commit. Existing security lock mechanics are reused
  with a separate namespace; the default security lock name/behavior is unchanged.
  MySQL holds a dedicated connection GET_LOCK through commit, including MyISAM;
  SQLite uses the existing cross-process OS file lock. Pre-lock read snapshots are
  discarded, identity maps expired, and actor permissions rechecked by handlers.
  Lock timeout/unsupported database fails closed. Readers still do not refresh/write.
- Historical duplicates are not deleted, reassigned or overwritten. New read-only
  CLI: `python -m app.audit_payroll_claims` reports order IDs and assignment/payroll
  IDs, including duplicates within one statement and orphaned claims. An affected
  draft's refresh/export/update fails with 409 before writes, requiring explicit
  operator reconciliation; paid snapshots remain readable/exportable unchanged.
  No uniqueness constraint or schema migration is applied over unaudited data.
- Browser acceptance uncovered an existing UI defect: choosing Paid immediately
  disabled Save. Editability now follows the last saved status, so a draft can
  persist Paid while already-paid statements remain UI read-only. Busy edit fields
  are disabled. Backend paid-reopening policy is unchanged, pending domain approval.
- Real-session regressions use disposable data: paid/unpaid prior claims exclude
  new periods; current percentages refresh; old backlog qualifies; ineligible rows
  release; duplicate audit and 409 paths preserve every modeled table and paid
  exports. Concurrent clients use independent sessions/cookies and synchronized
  starts: different-period creates, same-period reuse, and competing detail/export
  refresh each leave exactly one claim. No mocked authorization is used.
- Local SQLite targeted validation: 8/8 initially; final expanded focused payroll/
  S10 suite **38/38 passed in 29.740s**, warnings treated as errors.
- Disposable local Docker MySQL: **16/16 InnoDB passed in 28.297s** and **16/16
  MyISAM passed in 26.879s**, no skips. Includes concurrent claim cases and inherited
  authorization checks. Initial MySQL attempt exposed shared expired ORM access in
  the test worker, fixed by capturing the scalar manager ID before threading;
  production sessions were already independent. Owned tmpfs container removed.
- Final Chromium: **5/5 F06–F09 workflows passed in 10.5s**. F09 creates a January
  statement for a 2020 backlog order, verifies no February duplicate while January
  is draft, marks January paid through UI, and verifies no March duplicate.
  Frontend **30/30 unit tests**, production build and diff checks pass.
- Final full backend discovery: **955 tests in 392.718s, OK, 282 opt-in skips**,
  warnings treated as errors. An earlier discovery run loaded the concurrency
  module before its scalar-ID fixture correction and failed that one test; it is
  superseded by this final run, not counted as a pass.
- Complete Chromium rerun: **35 passed, 1 opt-in skip in 1.1m**. An older wide-order
  workflow omitted the now-required F02 dimensions; added explicit width/height
  fixture inputs, with no application behavior change. First broad run's one
  failure is superseded by this corrected complete browser run.
- Evidence at root:
  `f09-backend.err`, `f09-focused.err`, `f09-mysql-final.err`,
  `f09-browser-final.txt` and companion error logs.
- Final complete logs: `f09-backend-final.err`, `f09-browser-all-final.txt` and
  `f09-browser-all-final.err`. Python compilation and both diff checks pass.
- Limits: cooperative application writers only. Direct DBA/third-party writers and
  restores must stop payroll writers. MyISAM crash/partial-write recovery remains
  F21; named locks prevent concurrent duplicate claims, not transactional rollback.
  Live historical duplicate inventory/reconciliation was NOT performed: no server
  or working database accessed. Run the read-only audit and obtain accounting
  approval before rollout; do not automatically repair paid statements. F10 payroll
  deductions remain next. No remote push/deployment; Phase 2 remains deferred and
  scenarios.md was not read.

## F08 bespoke other work and assigned prices — 2026-11-27 (local only)

- Read the full root review and migration/status documentation, excluding
  scenarios.md. Active repositories are `legacy-typo-backend` and
  `legacy-typo-frontend`; this existing docs/review-progress.md remains the
  authoritative progress log rather than the obsolete backend/review-progress.md path.
- Traced legacy OtherWorkController/form, API/model, assigned-price calculation,
  order copying, snapshot freshness, report consumption and real-session tests.
  Other-work UI now accepts bespoke title, unit amount, RUB/USD/EUR and quantity,
  without requiring a pre-existing catalog. Reads return editing fields and explicit
  missing-work/price diagnostics. Failed saves retain inputs; busy forms are disabled.
- Create/edit validates before writes: nonempty <=50-character title, finite
  nonnegative Numeric(10,2) price (localized decimals; genuine zero allowed),
  supported currency and integer quantity within signed storage range. Work, price,
  assignment and F07 activation share the caller's commit. SQLite/InnoDB rollback
  regression injects a failure after flush and asserts every table unchanged.
- Existing reference/price-ID API callers remain supported only with a valid,
  matching work/price pair on creation or reassignment. Unpriced new assignments,
  ambiguous bespoke-plus-ID payloads and invalid references return 422. Quantity-only
  historical edits do not silently repair unavailable references; explicit full form
  values can repair orphaned work/price assignments.
- Exclusive owned prices are edited in place. Shared historical work or price rows
  (including assignments in trash), deleted definitions/prices and foreign-owned
  prices use copy-on-write; other orders retain original values. Copy now clones
  the actual assigned price, not the latest catalog price. Missing assigned prices
  remain missing rather than dropping an otherwise valid copied work silently.
- Freshness includes assigned other-work price/title inputs. Price-only edits stale
  the snapshot and reports require recalculation. Existing hashed snapshots with
  other-work rows require a one-time recalculation under the expanded hash; orders
  without other-work rows retain the prior hash shape. No historical snapshot is
  rewritten merely on read. Catalog price behavior for other components is unchanged.
- API expected-value checks: 2 x RUB 12.50 gives base 25 / total 27.50 with 10%
  markup; 3 x USD 2 at rate 100 gives base 600 / total 660. Economy XLS contains
  the bespoke title and marked cost. Copy edits preserve source work/price and
  calculated amounts. Invalid/denied/cross-parent calls preserve modeled tables.
- Full backend discovery completed: 856 tests in 341.518s, OK, 247 opt-in skips.
  This run preceded the last added zero-price/shared-trash assertions and optional
  MySQL wrapper; final focused reruns cover those additions separately.
- Frontend: 30 unit tests and production build passed. Eight F03–F08 disposable
  local browser workflows passed in 15.3s after fixing a form initialization error;
  F08 covers create/reopen, currency edit, independent copy, forced 422 preservation,
  recalculation and transcript content. Final busy-fieldset rerun recorded below.
- Disposable Docker MySQL acceptance uses the existing guarded owned-container
  harness: `python -m scripts.s04_mysql_qa --finding F08`. Initial run: InnoDB
  18/18 passed; MyISAM 17 passed, one rollback-only case skipped. Container removed.
  Final rerun includes the added zero-price/freshness case; results appended below.
- Limitations: MyISAM cannot roll back multi-table writes; cooperative concurrent
  edits, crash recovery and whole-order persistence remain F21, not claimed fixed
  by a single SQLAlchemy commit. F09+ findings and Phase 2 remain open. No remote
  access, push, deployment, schema migration or working-database mutation performed.

### F08 final validation evidence

- Final Docker MySQL: InnoDB **19/19 passed in 36.267s**; MyISAM **18 passed,
  one rollback-only skip in 29.045s**. Includes the new zero-price/price-only
  freshness regression and inherited authorization checks. Owned tmpfs container
  removed; no QA container remains.
- Final browser run after disabling busy form fields: **8/8 passed in 15.9s**
  across F03–F08. Frontend **30/30**, production build and Python compilation pass.
- An intermediate focused command mistakenly named nonexistent `tests.test_orders`;
  its 124 runnable tests passed but that command is not counted as a successful
  suite. Corrected focused rerun: **124/124 passed in 77.007s**, warnings treated
  as errors, covering F08/F07, calculation/freshness and report regressions.
- Root local evidence: `f08-backend.err`, `f08-focused-final.err`,
  `f08-mysql-final.err`, `f08-browser-accepted.txt` and corresponding error log.
  Both repository diff checks pass. Phase 2/scenarios.md remains untouched.

## F07 operation component activation — 2026-11-27 (local only)

- Creating/editing prepress, redaction, compilation or other work activates
  `design`, `redaction`, `compile` or `other_works` respectively before the existing
  operation commit. Existing percentages are preserved; missing active markup rows
  receive the established 10% default. Deleted markup rows remain untouched.
- Mutation responses return the activated markup. The child editor notifies the
  parent immediately after successful mutation; only the activation flag is merged
  into existing local state, preserving unsaved percentages and other parent edits.
  Subsequent save-and-calculate no longer restores an outdated inactive flag.
- Historical orders expose missing type-specific markup defaults without writes
  on GET. Parent update creates missing rows when explicitly submitted, validates
  supported types, and retains existing historical types. Delete/restore activation
  behavior is unchanged. Other-work price creation remains the separate F08 blocker.
- Backend focused suite: 102 passed in 71.185s, including inherited authorization
  cases; final targeted activation/calculation rerun: 15 passed in 2.710s.
  Coverage includes all four operation families, preserved percentages, missing
  historical rows, invalid mutations and deleted markup isolation.
- Frontend unit tests: 30 passed; production build passed. Seven F03–F07 disposable
  browser workflows passed in 12.7s. F07 verifies base cost 8 for quantity 2 at price
  4, dirty 25% markup preservation (total 10), and reactivation on edit with dirty
  50% markup preserved (quantity 3, total 18). Both diff checks passed.
- Updated two pre-F06 calculation assertions to inspect decoded snapshot structure
  and the explicit historical freshness status rather than old key counts/messages.
- All changes and tests are local; no server changes, deployment or remote push.
  Existing MyISAM/concurrency atomicity limitations remain under F21.

## F06 save/recalculate sequencing — 2026-11-27 (local only)

- Recalculate saves the current validated parent form and markups before invoking
  calculation, without navigation. Main Save uses the same sequence then closes;
  a separate explicit button saves/closes without recalculation. Failed save skips
  calculation; failed calculation keeps inputs visible and does not navigate.
- Blank create/edit/copy/delete/restore now refresh only blank/history state.
  Operation/blank changes invalidate the displayed result rather than silently
  calculating old saved parent inputs. Unsaved quantity/title/comments/markups
  survive child mutations. Duplicate parent saves are guarded and parent controls
  are disabled while saving.
- New calculation snapshots include a hash of saved order/markup/child inputs.
  It excludes computed costs and current catalog prices. Reads detect known stale
  snapshots without changing them; order report generation rejects known stale
  snapshots with 409 until recalculation. The editor gates reports while dirty,
  saving, uncalculated or known stale. Historical snapshots without a hash remain
  available with an explicit unverified-freshness message, never auto-recalculated.
- Added pre-mutation validation for quantity, dates, monetary values and markup
  shape/finite values on parent update. No new routes or database migration.
- Frontend unit tests: 28 passed; production build passed. Six F03–F06 disposable
  browser workflows passed in 10.5s. They verify current quantity/markup totals,
  child mutation without lost edits, saved report output and failed-calculation
  input retention. Backend regressions cover freshness, stale-report denial,
  historical read preservation, invalid forms and existing authorization checks.
- Focused backend run: 80 passed in 53.946s (includes inherited regression cases).
  Both repository diff checks passed.
- This is an explicit two-request sequence, not an atomic transaction. The separate
  F21 atomic persistence/concurrency blocker remains open. No deployment or push.

## F05 afterprint parameter round trips — 2026-11-27 (local only)

- API parameters are scalar-value objects with string keys/values and an explicit
  `parameter_order` array. New writes use safe scalar PHP-array serialization;
  historical PHP arrays, JSON objects/arrays and numeric scalars remain readable.
  The bounded decoder never instantiates objects or references.
- Existing parameter order is retained because legacy calculation takes the first
  scalar. Unchanged historical data retains its original stored bytes, including
  unknown historical keys/retired select choices. New unknown IDs, invalid select
  choices, nested values, duplicate afterprints and invalid ordering return 422
  before writes. Omitted afterprints are not accidentally reserialized by a full
  production update.
- Undecodable records return `parameters: null` with a diagnostic; the editor
  warns, disables parameter editing and omits parameters on save. Original data
  remains intact. Explicit replacement is rejected pending operator repair.
- Checkbox activation populates text/select defaults and explicit parameter order.
  Select option types match the string API contract; text edits update on input.
  Blank copy preserves parameter storage without reinterpretation.
- Local browser run: four F03/F04/F05 workflows passed in 8.0s. F05 checks the
  actual default payload, reopen/edit, unrelated save and copy. Frontend unit
  tests: 25 passed; production build passed. All QA uses disposable local data.
- Focused backend run: 95 tests passed in 67.591s (includes inherited real-session
  authorization regressions), covering safe decoding, order-sensitive calculation,
  malformed historical storage preservation and rejection before mutation.
- F04 was committed locally as backend `9d28dc2` and frontend `d631dc6`.
  No remote pushes, deployment, or server changes were performed.

## F04 blank unit-price snapshots — 2026-11-27 (local only)

- New paper/material selections snapshot the current effective catalog price at
  quantity tier 0, converted to RUB using the existing price resolver. Future and
  deleted prices are excluded. No schema migration is needed.
- Changing a reference refreshes its snapshot unless `paper_price` is explicitly
  supplied. Unchanged selections preserve the stored historical price, including
  overrides and unavailable historical references. Recalculation does not refresh it.
- The editor displays the stored price and offers an explicit manual-price checkbox;
  ordinary saves omit `paper_price`. Changing a selector clears the override.
  Manual prices accept localized decimals, must be finite/nonnegative and fit
  Numeric(10,2). A real catalog zero is valid; absent catalog prices return
  `missing_blank_price` (422) before mutation unless an explicit override is given.
- New/changed references must exist and be active. Paper is disallowed for wide
  blanks; materials must support the order production type. Simultaneous paper
  and material selections are rejected. No-reference blanks retain existing
  compatibility behavior (zero unit price).
- Fixed title-only update failure caused by unconditional imagesetter `plates`
  access. Non-wide material calculation now reports the material title correctly.
- Regression coverage includes catalog price 7 and paper cost 700 for 100 sheets,
  overrides through unrelated/full-form saves, reference replacement, zero/missing
  prices, invalid prices/references, wide materials, currency/effective dates and
  unchanged historical deleted references. Local F04 and F03 browser workflows
  use the disposable fixture only. Backend focused run: 65 passed in 43.311s
  (includes inherited authorization cases); browser run: 3 passed in 5.8s.
  Frontend tests: 24 passed; production build and both Git diff checks passed.
- Per request, no deployment, server changes, commit or remote push was performed.

## F02 order fields — 2026-11-27

The order API now accepts sale total, book volume, and wide width/height on the
create, update, and copy paths. Sale total and dimensions use a shared finite
decimal parser that accepts the legacy localized form (`12 345,67`) and returns
422 before mutation for invalid values. Wide orders derive `format` and `volume`
from the stored dimensions; calculation continues to use the negotiated sale
total as `stored_total` rather than replacing it with production cost.

`OrderForm.svelte` now exposes sale total for every new/copy order, book volume,
and wide dimensions. `OrderDetail.svelte` exposes sale total and volume plus
wide dimensions and submits them through the existing save contract.

Validation on disposable/local fixtures:

- Backend F02/order-authorization focused suite: **35 tests passed**.
- Frontend helper/contract suite: **22 tests passed**, including the new F02
  form-field/API contract test.
- Frontend production build: **passed**, Vite 6.4.5, 159 modules transformed.
- Complete backend discovery was launched but repeatedly stalled in the existing
  audit-heavy tests before a summary; it was terminated locally and is not
  claimed as a full-suite pass.
- Fresh guarded rollout completed on 2026-11-27 from source archive SHA-256
  `d108feaf89f9d0bb3d5128181080c95f71c796e5e9169b45affe8927e520eb57` with
  `S12B_DEPLOYMENT_OK`, SSH exit 0, preserved `rework_mysql_data`, and backup
  `/root/backups/s12b-20261127T110245Z`. Candidate backend/frontend images built
  successfully; services are healthy. Independent read-only post-deploy checks
  confirmed the candidate backend image, private durable audit store, audit CLI,
  session endpoint and anonymous employee-route denial.
- VM checkout synchronization completed with `S12B_SYNC_OK`, SSH exit 0, at
  backend `eb3cbd50522d5096bf314598fc5ccad5604e851c` and frontend
  `fdb17ee82f005eba25c338127a560d8ce4f86836`. The standard verifier still stops
  after `S12B_ABUSE_ENABLED` at its audit command boundary; isolated bounded
  diagnostics passed the same audit, 413 body-limit, and invariant checks, so
  `S12B_VERIFY_OK` is not claimed. No browser scenario was run.

## F03 blank production inputs and plate automation — 2026-11-27

Blank create/update now validates production inputs before mutation. Details-per-
sheet and pages-per-sheet are mutually exclusive and one must be selected;
colors, detail counts, cutting and dimensions must be valid. Wide blanks require
positive width and height. When plates are not fixed, the backend derives the
plate count from distinct details, the selected imposition divisor and front/back
colors, halving with ceiling for self-print. A fixed manual plate value is
preserved. Existing partial edits that do not touch production fields remain
compatible with historical records.

The blank editor now exposes front/back colors, both imposition modes, production
comments, and a fixed-plates toggle with read-only automatic/manual plate input.
Changing the imposition mode clears the alternate mode; failed blank saves retain
the form instead of reloading it as successful.

Validation:

- Blank calculation/production regressions: **11 passed**.
- Orders authorization regressions: **24 passed**.
- Frontend suite: **22 passed**.
- Frontend production build: **passed**, Vite 6.4.5, 159 modules transformed.
- Disposable local Playwright acceptance: **2 passed in 3.3s**. The browser
  created a poly blank with front/back colors, details-per-sheet, distinct
  details, production comments and a fixed manual plate count, then verified
  the persisted API detail. It also created a wide blank and verified persisted
  width/height. No working or deployed database was used.
- Guarded deployment completed on 2026-11-27 from archive SHA-256
  `ff8245be21678b8b7c61a9083941d3fd74edc96fdae7e0c3a9420f5b9c950aa7`.
  Fresh backup `/root/backups/s12b-20261127T122046Z` passed integrity checks;
  candidate images built and all services remained healthy. Independent rollout
  verification returned `S12B_VERIFY_OK`, including route inventory, CSRF,
  discovery, abuse, durable audit denial and preserved invariants. VM checkout
  synchronization returned `S12B_SYNC_OK` at backend
  `046565e3e70795d9fa4e3077e7e663f977152c06` and frontend
  `9514c52ed5bd516e594ae96855a63f4860f11d29`. MySQL volume
  `rework_mysql_data` was retained.

## F01 recalculation routing — 2026-11-27

The review defect was reproduced from the actual frontend caller:
`Calculation.svelte` sends `POST /api/orders/{id}/recalculate` with no request body.
The generic `POST /api/orders/{order_id}/{operation}` route previously appeared
first and required `payload: dict`, so FastAPI returned 422 before the dispatcher
could call the specific recalculation handler.

The specific `/api/orders/{order_id}/recalculate` route now precedes the generic
operation route. No `{}` workaround was added, and the generic operation contract
remains unchanged for other operation names.

Permanent real-session SQLite regressions in
`tests/test_review_order_authorization.py` use a valid session, CSRF header, real
order fixture and actual TestClient routing:

- bodyless browser-shaped recalculation returns 200 and includes `result` and
  `stored_total` calculation fields;
- bodyless non-recalculation operation creation still returns 422 because its
  payload is required.

Focused F01 pair: **2 tests passed in 1.025s**. The complete backend suite then
passed **693 tests with 247 opt-in skips** under warnings-as-errors. Frontend helper
tests passed **21**, and the locked-dependency frontend production Docker build
completed successfully. No working or deployed database was used by these tests.
F01 is verified for Phase 1; Phase 2 scenario execution remains deferred. The
deployment and remote synchronization evidence for this increment follows below.

## F01 deployment — guarded rollout and audit-store correction

The first guarded rollout reached healthy candidate services and passed route,
CSRF, discovery and abuse verification. Independent verification then found that
`SECURITY_AUDIT_DB=/app/data/security-audit.db` was configured but the file did
not yet exist because the audit journal was initialized lazily only on the first
covered event. The production probe's method-boundary 405 did not create such an
event. This was corrected by initializing the protected audit SQLite store during
application startup, with a permanent initialization regression. No business
data, grants, TLS/HTTP setting or MySQL volume was changed by the failed verify.

Focused correction checks: **2 tests passed** (audit initialization and F01
bodyless route dispatch). The corrected revision must be repackaged and pass the
backup, candidate-build, invariant, audit-file, health and synchronization gates
before deployment is marked complete.

## S12/F01 final verification correction — 2026-11-27

The independent verifier initially reached route, CSRF, discovery and abuse checks
but could not find the audit journal because its anonymous probe used a GET request
and admission-denial auditing covered only mutating methods. Admission denials for
the protected employee/matrix read boundary now produce durable `denied` events as
well. A permanent regression verifies a guest employee-read denial creates an
allowlisted audit event; audit-store startup initialization and bodyless F01 route
dispatch also pass. The corrected source is backend `6dad01d` and frontend
`9811b9f`, both published.
Final corrected rollout completed with `S12B_DEPLOYMENT_OK`, `S12B_VERIFY_OK`
and `S12B_SYNC_OK`, all SSH exit 0. Fresh backup:
`/root/backups/s12b-20261127T100318Z`; database, checkout/config and backend-data
archives passed integrity checks. Candidate backend/frontend images built and all
services are healthy. Independent verification passed 179-route inventory, CSRF,
discovery, abuse-enforcement, durable-audit-denial, exact user/business/grant
invariants and retained `rework_mysql_data`. VM checkouts synchronized cleanly to
backend `8bcee48ddd81ba7b5b3016ac940fdb11d214ec5c` and frontend
`9811b9ff678df183aa2d73a8bc6d6406c39d62d2`. HTTP/8080 and TLS settings remain
intentionally unchanged; S11 TLS activation is still separate.
are intentionally unchanged.

## S01 first increment — 2026-11-20

Invariant: employee reads require `view_menu_references_users`; deletion requires
`user_delete`; permanent deletion additionally requires `delete_trashed`; restore
additionally requires `restore_trashed`. UI capabilities mirror these gates.

Inspected the archived employee controller, active endpoints, models, frontend
caller and tests. The missing active-delete gate was confirmed in source.
Added real bcrypt/session tests with valid CSRF and before/after snapshots of
every modeled table. All fixture writes use explicitly asserted in-memory SQLite;
TestClient lifespan is not entered, preventing working-database initialization.

Unresolved: target protections and concurrent last-administrator invariants;
MySQL/browser verification; related edit/demotion/matrix paths (S04). Do not claim
S01 fixed or release readiness on the basis of the permission gates alone.

Validation: 7 focused employee tests passed; full backend suite 222 run, OK with
11 opt-in MySQL skips; frontend 19 helper tests passed; production build and both
repository diff checks passed. No Phase 2 scenario was run. No deployment or
shared database was accessed. Changes are limited to the employee boundary.

## S01 self-disable increment — 2026-11-20

Employee delete and update now reject deleting or marking the acting user fired.
A real-session regression checks both denials against snapshots of all modeled
tables and confirms a normal self-edit still succeeds. Eight focused tests passed;
the full backend suite ran 223 tests successfully with 11 MySQL-only skips;
19 frontend helper tests and the production build passed.

Still open: self-demotion, privileged-target handling, and last-effective-admin
protection across user edits and role-matrix updates, including concurrent MySQL
transactions. The current changes do not protect a last administrator from a
different authorized actor and must not be treated as complete S01 remediation.

## S01 privileged-target increment — 2026-11-20

Self-role changes are denied. Employee edit/delete requests targeting a holder
of `view_menu_options_permissions` require that same security-administration
permission. Real-session tests verify denial with all modeled tables unchanged.
Nine focused tests passed; 224 backend tests passed with 11 MySQL-only skips.

Release blocker remains: a security administrator can still disable the last
effective administrator through another account or permission-matrix updates.
The operator-only `app.assign_role` CLI is another role-change path. A shared
transactional lock and effective-admin invariant must cover all three paths and
be tested concurrently on disposable MySQL before S01 can be marked fixed.
General delegation of privileged roles on creation/update remains S04.

## S01 conservative containment — 2026-11-20

Confirmed that the historical dump uses MyISAM; row locks and rollback cannot
be assumed. Added conservative restrictions: administrator accounts cannot
be deleted, fired, or moved to another role through employee APIs or the
operator role-assignment CLI; the permission matrix cannot remove an existing
`view_menu_options_permissions` role grant. This intentionally blocks legitimate
administrative changes until a safe replacement and recovery policy exist.
Real-session tests cover rejected changes and permitted grant retention; CLI
coverage confirms refusal. Full suite: 226 run, OK, 11 MySQL-only skips.

S01 remains open: these checks are not atomic against concurrent assignment or
matrix changes, direct SQL, or other writers; MyISAM rollback is unavailable.
A transactional schema/concurrency strategy and disposable MySQL concurrency
tests are required. No VM deployment or production-like database was changed.

Additional verification: repeated administrator demotion/deletion requests
leave every modeled table unchanged, and operator CLI preview remains read-only.
Eight focused tests and 227 backend tests passed (11 MySQL-only skips). These
checks do not resolve concurrent role-assignment/permission-matrix races.

## S01 completion — 2026-11-20

Supersedes the conservative administrator freeze and concurrency blockers above.
`app/admin_safety.py` serializes employee create/update/delete/restore, matrix
updates, operator role assignment and startup catalog writers. MySQL uses a
database-scoped named lock on a dedicated checked-out connection, held through
commit even for MyISAM; SQLite uses an OS file lock shared across processes.
Timeout/unsupported dialect fails closed. Sessions discard pre-lock snapshots
and refresh identity-map state before checking authorization and proposed changes.

Effective administrator: active, non-fired user whose role contains
`view_menu_options_permissions`; no numeric role-ID or role-title assumptions.
The proposed mutation cannot reduce an existing nonzero administrator population
to zero. Authorized removal of a peer is permitted if another remains. Self-delete,
self-firing and self-role changes remain denied. Non-security staff cannot edit,
delete or restore security-administrator targets. Domain plus lifecycle permissions
are required. Matrix replacement adds grants before removing old grants to avoid
the MyISAM delete-before-insert lockout hazard.

Validation on the post-fix source:
- Full backend: 237 run, OK, 19 opt-in MySQL skips.
- VM isolated MySQL 8.0: 6 real-session tests passed on InnoDB.
- VM isolated MySQL 8.0: 8 tests passed with users/roles/role_permissions confirmed
  MyISAM, including two concurrent demotions and matrix revocation racing an
  operator demotion; exactly one effective administrator remained.
- Frontend: 19 helper tests, 17 Chromium workflows and production build passed.
- Compilation and repository diff checks passed.

VM evidence: `/root/rework/qa-results/s01-authorization/run.log`. QA used a separate
temporary MySQL container/network, tmpfs storage and database-restricted account;
the URL/grant guard ran before fixture writes. No working database credentials
were supplied to the QA containers. Temporary database container/network were
removed. No working container was restarted or application deployment upgraded.

Limits: cooperative application writers only; direct DBA SQL, third-party writers,
manual restores and maintenance must run with application writers stopped. Named
locks are not a general replacement for transactional MyISAM persistence. Recovery
from a historically zero-admin database remains an explicit operator operation.
General role delegation and credential takeover are S04/S07, not silently claimed
resolved here. These are Phase 1 checks, not Phase 2 scenario executions.
## S02 admission boundary — in progress
Public registration defaults off in every environment. Explicit opt-in creates a roleless pending account, never a default manager/admin. A shared FastAPI dependency covers business routes and compatibility aliases; auth, recovery, session, CSRF and health are exempt. Session metadata advertises registration availability and business admission. Frontend hides disabled registration and presents pending approval. Read-only inventory: uv run python -m app.audit_pending_accounts (IDs/state only; no deletion). Existing user schema has no creation timestamp, so this cannot classify accounts by registration date.
Validation: eight focused registration/auth tests passed; frontend 19 helper tests and build passed. Full backend 240 run: 68 failures, 29 errors, 19 skips, primarily legacy roleless mocked fixtures. S02 is NOT complete: reconcile legitimate staff fixtures without overriding admission; run browser pending/disabled-registration tests and disposable MySQL admission tests. Existing S01 real-session regressions must stay green. No working database or VM changed. Phase 2 has not started.

## S02 regression reconciliation

Supersedes the failing-suite status above. Mock-auth CRUD fixtures now explicitly
carry a synthetic admitted role; the admission dependency is never overridden.
Real-session tests separately enumerate every registered business route/method
for guest, roleless and empty-role denial with valid CSRF and unchanged modeled
tables. Opt-in registration remains pending. Approval/revocation takes effect on
subsequent requests; pending accounts can log out. Inventory is read-only.

Browser fixtures distinguish pending accounts from Orders-only staff. Disabled
registration has no form or navigation links. Pending accounts cannot mount
business screens or see business menus; direct API calls still return 403.

Validation: backend 242 run, OK, 19 opt-in MySQL skips, warnings treated as errors;
17 Chromium workflows, 19 frontend helpers, production build, compilation and
diff checks passed. S01 regressions remain green locally. No production/shared
database or VM was accessed. No historical accounts were deleted or reassigned.

Remaining S02 gates: run admission regressions on guarded disposable MySQL;
run the read-only account inventory before rollout and have an operator review
unassigned accounts. Registration date cannot be inferred from the mapped schema.
Per-action permissions/delegation remain S03/S04. Phase 2 has not started.

## S02 disposable MySQL verification completed

Five real-session admission tests passed on a temporary MySQL 8.0 server with
tmpfs data, isolated Docker network and database-restricted credentials. The
database/grant guard ran before fixture writes. Tests cover disabled registration
aliases, opt-in pending registration, guest/roleless/empty-role denial across all
registered business methods, approval/revocation and logout. Denied calls preserve
all modeled tables. Authentication/permission decisions were not mocked.

Evidence: `docs/s02-mysql-results.txt`; opt-in reproduction module:
`tests.test_review_registration_mysql.MySQLRegistrationReviewTests`, enabled by
`S02_MYSQL_URL` pointing to an empty guarded test database. The temporary server
and network were removed after the run. The first attempt failed before test
execution because the source mount was read-only; setting the unused default
SQLite URL to `/tmp` corrected the harness without weakening admission.

Imported only users, roles, permissions and assignments from the original dump
into container-local disposable SQLite, then ran the read-only inventory:
`docs/s02-source-account-inventory.json` reports no pending accounts. This is a
source-dump inventory, NOT an inventory of subsequently registered live accounts.
No working service, database or existing account was changed.

Local full suite: 247 run, OK, 24 MySQL-only skips, warnings treated as errors.
Prior browser evidence: 17 Chromium workflows passed on the same S02 application
code; this step adds tests/evidence only. S02 implementation and disposable
acceptance are complete. Remaining rollout blocker: operator must obtain/review
a fresh read-only live account inventory before enabling this build. Do not delete
or reassign accounts automatically. Phase 2 scenario execution has not started.

## S03 Orders action boundary — in progress

Added dedicated `edit_orders` and `delete_orders` capabilities to the catalog,
without granting either to existing roles (including administrator). Operators
must approve assignments before rollout. Orders reads require `view_menu_orders`;
create/edit/copy/recalculate require that read grant plus `edit_orders`;
delete/restore require the read grant plus `delete_orders`. Explicit restore and
permanent-delete paths additionally require their generic lifecycle grant. The
shared dependency covers Orders aliases and nested operation/blank endpoints.
Session-only filter mutations remain read-authorized. Shared-team visibility is
retained; no owner-only policy was invented.

Real-session disposable SQLite regressions prove valid existing-resource reads,
denial without database changes for seven mutation paths, editor success without
delete authority, and rejection of unrelated admitted staff on read aliases.
Full backend: 255 run, OK, 24 opt-in MySQL skips, warnings treated as errors.

S03 remains a release blocker: payer and all reference-family action policies;
deleted-parent/cross-parent/lifecycle matrices and implicit permanent-delete
paths; narrowly scoped selectors; frontend capabilities; deliberate approved-role
grant migration; guarded MySQL and browser verification. No deployed service or
working database changed. Phase 2 has not started.

## S03 payer action boundary — verified local slice

All payer routes now require `view_menu_accounting_payers`. Form preparation,
create and update also require `edit_accounting_payers`; delete and restore
require `delete_accounting_payers`. Restore/permanent delete additionally require
the corresponding generic lifecycle permission. Checks precede resource lookup
and writes. New capabilities are cataloged but not granted to existing roles.
Bill selectors retain their separate bill-scoped contract; no payer catalog
administration access is conferred by an Orders or Bills menu grant.

Responses expose can_edit/can_delete and composed lifecycle capabilities. The
payer frontend hides unauthorized creation/deletion and makes reader fields
read-only. Direct URLs remain protected by the API, not just hidden controls.

Real-session disposable SQLite tests cover unrelated staff, read-only, writer,
generic-trash-without-domain-delete and authorized lifecycle success, with
all-modeled-table snapshots on denials. Targeted suite: 11 passed (including
inherited employee regressions). Full backend: 263 run, OK, 24 MySQL skips,
warnings treated as errors. Frontend: 19 helpers and production build passed.

Remaining S03 blockers: reference-family read/write/delete policies, Orders
implicit-permanent-delete/deleted-parent coverage, approved grant rollout,
frontend Orders/reference alignment and real browser/MySQL verification. This
slice is not a completed S03 acceptance matrix. No VM or working data changed.

## S03 customer administration — verified local slice

All customer administration endpoints require `view_menu_references_customers`.
Form preparation/create/update additionally require `edit_reference_customers`;
delete/restore require `delete_reference_customers`, with restore/permanent-delete
also requiring the corresponding generic trash grant. New capabilities are
cataloged without assigning them to any existing role. Checks precede row lookup
and mutation. Existing shared-team visibility is retained; owner/team scoping
has not been invented. Order-scoped metadata continues to supply customer choices
without exposing full customer administration to Orders-only staff.

Frontend fields/actions consume composed can_edit/can_delete/lifecycle flags.
Real-session disposable SQLite tests cover unrelated admitted staff, readers,
writers, trash grants without domain-delete authority and successful lifecycle
actions on existing records. Denials preserve every modeled table.

Validation: 16 targeted tests passed (including inherited S01 regressions);
full backend 279 run, OK, 24 opt-in MySQL skips, warnings treated as errors;
19 frontend helper tests and production build passed. Browser/MySQL validation
of this slice is still pending. No VM, working database or deployment changed.
S03 remains OPEN: inventory and production-reference action policies, remaining
Orders lifecycle/deleted-parent/cross-parent checks, frontend alignment, approved
grant assignments and complete post-fix disposable browser/MySQL matrices.

## S03 paper/material inventory — verified local slice

Inventory administration requires the matching `view_menu_references_paper` or
`view_menu_references_materials` read grant. Each has dedicated
`edit_reference_<kind>` and `delete_reference_<kind>` capabilities; catalog
initialization does not grant them to existing roles. Draft/create/update require
edit; delete/restore require delete plus existing lifecycle gates where applicable.
Material session filtering requires read only. Generic form/detail/list paths
use the same inventory boundary. Order-production metadata remains separate.

API responses supply composed capabilities; frontend readers have disabled
editing fields and no create/delete actions. Material creation consumes the
form-options capabilities so authorized writers can still submit.

Real-session disposable SQLite covers both kinds, valid records, denied reads
and writes, all-table snapshots on denial, editor create/update success, filters,
generic-trash-without-domain-delete denial, restore and permanent-delete success.
Full backend 286 run, OK, 24 MySQL skips with warnings treated as errors; targeted
inventory/bootstrap suite 15 passed; final focused suite 7 passed; frontend 19
helpers and production build passed. No VM or working database changed.

S03 remains OPEN: printer/field/process/stage, afterprint, compilation and work
catalog policies; Orders lifecycle/deleted-parent/cross-parent gaps; approved grant
rollout; frontend alignment and full browser/MySQL acceptance. These fixes are
not deployed and Phase 2 workflow execution has not started.

## S03 printer production hierarchy — verified local slice

Printer definitions, fields, processes and stages share a domain boundary:
`view_menu_references_printers` for reads, plus `edit_reference_printers` for
draft/create/update, or `delete_reference_printers` for delete/restore. Restore
and permanent deletion still require their separate generic lifecycle grant.
The two new capabilities are cataloged without automatic role assignment.
Authorization runs before resource lookup; existing printer/process ownership
checks and deleted-parent rejection remain enforced. No calculation formulas or
order-production selector contracts changed.

Frontend parent/child lists, forms and confirmations consume composed capability
flags. Readers retain navigation but cannot edit, create or trigger lifecycle
actions. Backend remains authoritative for direct requests.

Real-session disposable SQLite tests cover valid parent/child resources, reader
write denial, writer success, generic-trash-only denial, domain-delete without
generic lifecycle denial, permitted restore/permanent deletion, wrong printer or
process ownership, and deleted printer/process rejection. Rejected calls compare
all modeled tables for unchanged state.

Validation: initial targeted suite 31 passed; expanded focused suite 9 passed
(including inherited S01 checks); full backend 295 run, OK, 24 opt-in MySQL skips,
warnings treated as errors; 19 frontend helpers and final production build passed.
An intermediate Svelte closing-block error was caught and corrected before commit.
No VM, working database or deployed service changed.

S03 remains OPEN: afterprint/compilation/work-catalog action policies, remaining
Orders lifecycle/parent gaps, approved role assignment rollout, policy-manifest
reconciliation, and complete post-fix browser/disposable MySQL acceptance. Phase 2
scenario execution has not started.

## S03 dictionary action boundaries — verified local slice

Paper types, paper formats, measures and customer groups now require their
existing dictionary read grant. Paper types accept either existing options or
references read alias. Each dictionary has distinct `edit_dictionary_<kind>` and
`delete_dictionary_<kind>` capabilities (hyphens replaced with underscores).
These eight capabilities are cataloged but never assigned automatically.
Draft creation, store and patch require edit; delete/restore require delete;
generic trash permissions remain additional requirements, not substitutes.
Unrelated dictionary writers gain no access. Order metadata selectors are
unchanged and do not require dictionary-administration grants.

Frontend create, edit, delete and lifecycle controls consume composed backend
capabilities; read-only fields are disabled. API checks remain authoritative.
Real-session disposable SQLite matrix covers all four dictionaries, valid rows,
draft denial, store/patch/delete/restore denial, writer success, lifecycle success,
cross-dictionary denial and unchanged modeled tables on rejected requests.

Validation: targeted 19 tests passed; full backend 271 run, OK, 24 opt-in MySQL
skips with warnings treated as errors; 19 frontend helpers and build passed.
No VM, working database or deployed service changed. S03 remains OPEN for
customers/inventory/production reference families, Orders lifecycle and parent
checks, approved grant rollout and post-fix browser/MySQL acceptance.

## S03 afterprint hierarchy — verified local slice

Definition reads and nested forms require view_menu_references_afterprints.
Definition edits and stage/material creates/updates additionally require
edit_reference_afterprints; child delete/restore require
delete_reference_afterprints plus the applicable generic lifecycle permission.
New grants are cataloged, not automatically assigned. Frontend controls follow
composed backend capabilities. Deleted definitions reject child access/mutations;
deleted stages reject material access/mutations even with view_trashed.

Real-session disposable SQLite tests cover reader/writer/lifecycle combinations,
unrelated staff, wrong definition/stage ownership, deleted parents and unchanged
modeled tables after denial. Full suite before the final added lifecycle test:
303 run, OK, 24 MySQL skips; final focused suite: 9 passed. Frontend 19 helper
tests, build and diff checks passed. No working database or deployment changed.
S03 remains open for compilation/work catalogs, Orders edge cases, grant rollout,
policy manifest and browser/MySQL acceptance. Phase 2 has not started.

## S03 compilation hierarchy — verified local slice

Compilation definitions, stages and stage-material assignments now require
view_menu_references_compiles for reads; edit_reference_compiles for create/edit;
delete_reference_compiles for delete/restore plus the applicable trash grant.
Capabilities are seeded without automatically assigning roles. Child operations
reject deleted definitions; material operations reject deleted stages, even for
view_trashed holders. Existing parent ownership checks remain enforced.
Frontend create/edit/delete actions consume composed backend capabilities.

Real-session disposable SQLite tests cover unrelated staff, readers, writers,
domain/generic lifecycle combinations, successful mutations, wrong ownership,
deleted parents and all-modeled-table snapshots after denial. The first copied
fixture cleared a production flag during definition editing; the fixture now
explicitly retains that flag before testing compatible material writes.

Full backend: 313 run, OK, 24 opt-in MySQL skips with warnings as errors. Frontend
19 helper tests and build pass. No deployment/database changes. S03 remains OPEN:
prepress/redaction work catalogs, Orders lifecycle/deleted-parent/ownership edges,
approved role grants, policy manifest reconciliation and browser/MySQL acceptance.

## S03 prepress/redaction catalogs — verified local API slice

Inspected both archived catalog controllers, active models, API handlers, frontend
caller and existing tests. Real-session regressions reproduced unrelated staff
reading catalog rows and a revoked writer still creating rows (HTTP 200).

Both catalog families now require their own `view_menu_references_<kind>` grant.
Create/update and creation form options additionally require
`edit_reference_<kind>`; delete/restore require `delete_reference_<kind>`.
Restore and permanent deletion additionally require the corresponding generic
lifecycle grant. Prepress permissions do not authorize redaction administration.
Four capabilities are cataloged idempotently without assigning existing roles.
Order-scoped selectors and calculation behavior are unchanged.

Frontend creation fetches authorized form options; list/edit/delete controls use
backend capabilities. Readers can inspect disabled forms but cannot save or delete.
Real-session SQLite tests check both families, revoked grants, invalid/missing and
deleted rows, repeated restore, successful writes/lifecycle, generic-only and
domain-only lifecycle denial, and unchanged snapshots of every modeled table.

Validation: focused API/bootstrap suite 17 passed; full backend 323 run, OK with
24 opt-in MySQL skips, warnings treated as errors; frontend 19 helpers and build
passed. New Chromium reader/writer test completed all assertions (1 passed), but
the runner timed out during teardown at 120 seconds and exited nonzero: this is
NOT a clean browser-suite pass. Earlier attempts encountered a browser launch
hang and an overly strict test URL assertion; the latter now permits the existing
pagination query string. Local Node is 25.2.1, not the documented Node 26.
The catalog-reader login also exposes an existing Orders screen error on its
forbidden landing route (`Cannot read properties of undefined (reading 'page')`);
that frontend admission/error-handling edge remains to be addressed.

S03 remains OPEN for Orders lifecycle/deleted-parent/ownership edges, manifest
reconciliation, operator-approved grants and guarded MySQL/full browser acceptance.
No VM, working database or deployed service changed. Phase 2 has not started;
scenarios.md was not read or executed.

## S03 Orders resource/trash boundary — local regression increment

Pushed preceding backend 24230fe (fix/mysql-runtime) and frontend 5071bda (main)
to GitHub; remote branch hashes verified. No VM pull/rebuild or deployment.

Inspected archived Blank/OrderPrepress lifecycle behavior, current route dispatch,
models, operation/calculation tests and frontend consumers. Real-session SQLite
tests reproduced four gaps: deleted-parent updates, deleted-child updates,
permanent deletion of active blanks, and repeated unauthorized deletes returning
200 while changing tombstone timestamps.

The shared business dependency now applies Orders resource scope before handlers:
missing/orphan/cross-parent children return 404; nested access requires an active
parent; deleted orders are read/history-visible only with view_trashed and reject
ordinary edits/copy/recalculation. Deleted children reject update/copy/recalculation;
detail requires view_trashed. Restore remains domain-delete plus restore_trashed;
implicit and explicit permanent deletion require domain-delete plus delete_trashed.
Active blank permanent-delete requests return 409 (soft-delete first). Repeated
blank DELETE now follows the same guarded permanent-delete policy as operations.
No owner-only restriction was added: shared-team visibility remains intentional.

Composed edit/delete/restore/permanent-delete capabilities are returned by Orders
list/detail/operations. Main form, calculation, list creation and operation controls
consume them. Failed order deletion no longer navigates away as if successful.
The catalog-only reader's forbidden Orders landing page now shows an access-denied
alert without replacing list data with an error payload or crashing pagination.

Validation before the final added revocation test: full backend 330 run, OK with
24 opt-in MySQL skips, warnings as errors; frontend 19 helper tests/build passed.
Both new Chromium tests completed assertions (catalog writer/reader and Orders
reader); runner again timed out during teardown at 120s, nonzero exit. This is
NOT a clean browser-suite pass. Follow-up test/suite results are appended below.

S03 remains OPEN: blank editor/create/copy UI capability alignment, complete route
matrix/policy-manifest reconciliation, deliberate approved role grants, guarded
MySQL acceptance and clean full browser validation. Historical data, calculation
formulas and deployed/working databases were not changed. Phase 2 not started.

Final validation including revoked-edit and all-child reader checks: 331 backend
tests run, OK, 24 MySQL skips; backend/frontend diff checks and browser-test syntax
check passed. The new tests compare every modeled table after each rejected call.

## S03 Phase 1 completion — 2026-11-20

Supersedes the remaining implementation/acceptance gaps in the earlier increments.
The finding is FIXED for Phase 1, not marked fully VERIFIED under the review's
scenario-based definition of done: scenarios.md remains deferred at user request.

Completed blank/create/copy frontend capabilities, disabled reader markups,
blank trash listing/restore/permanent-delete controls, and order restore controls.
Creation metadata requires edit authority; format suggestions remain read-scoped.
Deleted rows cannot be edited/copied/recalculated. Existing shared-team visibility
and narrowly scoped order selectors remain available without reference-admin rights.

The checked inventory contains 127 registered route/method pairs across all S03
families. The real-session matrix expands dynamic dictionary/inventory/work and
order-operation kinds, verifies denial for unrelated/reader/wrong-domain/generic
lifecycle/editor combinations, and checks every modeled table after denial.
Existing domain suites verify successful legitimate mutations, lifecycle conjunctions,
missing/deleted/wrong parents, revocation, and valid resource reads. S02's separate
all-business-route tests retain guest/roleless/empty-role coverage.

The audit payload now accurately declares S03 policy, includes every dedicated S03
action grant in catalog checks, and explicitly says catalog completeness is NOT
enforcement certification. `docs/s03-authorization.md` defines policy, repeatable
checks and deliberate rollout. Bootstrap tests prove all 28 new domain-action
capabilities are cataloged without automatic role assignments and approved grants
survive repeat initialization. No grant migration based on role title was invented.

Final validation:
- Backend: 432 tests run, OK, 116 opt-in skips (including 92 new MySQL cases),
  warnings treated as errors. An earlier run exposed an intermittent pre-existing
  Windows S01 file-lock initialization PermissionError; unchanged rerun passed.
  This was not hidden by modifying unrelated S01 code.
- Dedicated temporary MySQL 8.0: 92 tests passed on InnoDB and 92 on MyISAM,
  no skips, final runs include the updated blank visibility/revocation assertions.
  URL/database-only grant checks run before fixture writes. Historical FK-free
  schema used; first MyISAM setup failed on utf8mb4 key length before tests;
  harness now uses legacy-compatible utf8mb3. Partial test-only DDL was reset.
- Frontend: 19 helper tests and production build passed.
- Full Chromium: 20 passed, zero skips/failures/flakes/runner errors, exit 0,
  37.34 seconds in isolated Playwright 1.65.1 Linux container on Node 26.13.1.
  Includes read-only Orders/blank/create/copy controls, catalog readers/writers,
  and authorized blank soft-delete/restore/permanent-delete. An older reference
  workflow assertion was corrected to accept the existing pagination query string.
- Windows Playwright assertions also passed but runner shutdown still hangs on
  both Node 25 and 26, even with externally managed servers. The clean Linux run
  is the acceptance evidence; the bounded local harness cleans its owned servers.

No production-like database or deployed service was mutated; all MySQL writes
were to the temporary local test container, and browser writes to synthetic
SQLite in temporary QA containers. Temporary containers/network are removed after
verification. No physical-print/business acceptance or Phase 2 run is claimed.

Remaining deployment decisions (not permission bypasses): security administrator
must approve/assign actual staff role grants before rollout; no real role was
broadened. S09 separately tracks initialization on historical databases without
the version marker.
S04–S12 and F01–F21 remain their own release blockers.

## S04 local implementation increment — 2026-11-26

Inspected the archived employee controller, current models, API, frontend and
real-session employee regressions. Added separate user_assign_role and
user_reset_credentials gates, cataloged additively without automatic role grants.
Role delegation and target management compare effective permission sets, not
role titles/IDs. Only security administrators bypass the subset boundary; domain
and sensitive-action gates still apply. Self-role changes remain forbidden.
Firing/unfiring additionally requires user_delete. Unchanged roles remain valid
for profile-only edits. Create requires a deliberately selected assignable role;
the browser no longer selects the first database row. UI sensitive fields consume
capabilities, and role choices are filtered server-side. Employee create/update
adds Action records containing IDs and changed field names only, never secrets.

Validation before the final audit-record addition: 10 focused real-session SQLite
tests passed with 10 MySQL skips; 5 bootstrap tests passed. Docker node:26-alpine
ran npm ci, all 19 frontend helper tests and production build successfully.
Full backend: 476 run, 138 opt-in skips, two deployment-test errors caused by
hard-coded workspace backend/frontend names versus this checkout's
legacy-typo-backend/legacy-typo-frontend names. No other failures reported.
After the audit-record addition: 10 real-session SQLite checks passed with 10
MySQL skips; all 6 bootstrap checks passed. The audit-content assertions added
after that run still require final confirmation below.

S04 remains IN PROGRESS: expanded role/alias/revocation and audit regressions,
disposable MySQL/browser acceptance and deployment compatibility review remain.
S07 credential revocation and S12 broader durable auditing are separate blockers;
do not treat Action records as an atomic MyISAM audit guarantee. No scenarios
were intentionally opened/executed; an earlier unscoped search inadvertently
returned snippets, so subsequent inspection uses explicit file paths.

User requires every completed safety/functional fix to be backed up and deployed
to the service server, health-checked, then pushed to Git. No backup, transfer,
deployment or push has occurred for this incomplete increment. No working
database was used for mutation tests. Server authentication details are absent
from the resumed context and must be recovered securely before rollout.

## S04 expanded acceptance increment — 2026-11-26

Added explicit role-choice/creation/legacy-payload/revocation checks and verified
that security administrators still require credential-reset authority. Twelve
real-session cases passed on isolated MySQL 8.0 InnoDB and twelve on MyISAM,
with no skips. The disposable Docker server used tmpfs storage, random credentials,
loopback dynamic port and database-only grants; the URL/grant guard ran before
writes and the owned container was removed. Reproduction: scripts/s04_mysql_qa.py.

Both backend and frontend Docker images built successfully. Fixed deployment-test
path discovery for the renamed checkout repositories; all four deployment checks
pass. Full backend: 565 run, OK with 182 opt-in skips, warnings treated as errors.
That run double-counted imported MySQL fixture classes; imports were changed to
module aliases and a fresh full run is pending for the corrected test count.

Added the S04 browser workflow and a synthetic profile-editor fixture. The owned
Docker browser harness uses read-only source mounts, private network and tmpfs
SQLite; no working volumes or host service ports. Playwright image download is
still in progress: no browser pass is claimed. Both repository diff checks pass.
Policy/rollout contract is docs/s04-delegation.md. Deployment and Git push have
not occurred. S04 remains in progress pending browser/final checks and rollout.

## S04 final local acceptance — 2026-11-26

Supersedes the pending local validation notes above:

- Full backend: 577 tests run, OK, 194 opt-in skips, warnings treated as errors.
- Guarded disposable MySQL: 12 S04 cases passed on InnoDB and 12 on MyISAM,
  no skips in those explicit runs.
- Frontend helper suite: 19 passed. Both application Docker images built.
- Full isolated Chromium: 21 passed in 34.8 seconds, no skips or failures.
  The first run skipped the historical orphan workflow because the existing
  remote-URL guard hid it. The owned synthetic harness now explicitly advertises
  its disposable orphan fixture; rerun included and passed that workflow.
- Compilation reported no errors; both repository diff checks were clean.
- Final Docker container inventory is empty; owned MySQL/browser containers
  were removed. Source diff and all added QA scripts/tests were inspected.

S04 remains IN PROGRESS under the user's required completion sequence: server
backup, code transfer, deployment, read-only service health verification, then
Git push are not done. Resumed context lacks server authentication details; ask
for the SSH endpoint/user and secure authentication method, without recording
credentials in this document. Actual sensitive-action role grants also require
explicit operator approval; installation does not broaden any existing role.
Do not deploy by guessing database/volume mappings or silently granting roles.

Phase 2 remains deferred. S05–S12 and all functional findings remain open; these
test results do not establish full migration readiness. No working service or
business database has been mutated during this S04 local acceptance.

### S04 rollout access restored; terminal execution blocked

The user supplied the VM SSH endpoint and authentication again. Credentials are
not recorded here. Deployment remains authorized in the required order: verified
backup, code transfer, deployment, service health checks, then Git push.
Two initial local command attempts failed before execution with the terminal-tool
error "The terminal's shell process has exited; the command was not run."
No SSH connection, backup, transfer, deployment or push occurred. File reads still
work. Re-read deployment overlay/runbook confirms the documented working database
typography_restored and external volume rework_mysql_validation; actual VM state
must still be inspected read-only before any rollout action. Restore terminal
execution first, then resume backup and deployment without guessing live mappings.

## S04 deployment — 2026-11-26

Supersedes previous terminal/access blockers. SSH authenticated against the existing
trusted host key. Read-only inspection found healthy containers and clean VM
checkouts at backend 0ba5bb5/frontend 1010dd6. Crucially, live MySQL uses volume
rework_mysql_data, not the older documented rework_mysql_validation. Preserved
the actual Compose pair, project name, database typography_restored, secrets,
backend-data volume and frontend port 8080. One active pending account (ID 28)
was inventoried without reassignment or deletion.

Rollback backup: /root/backups/s04-20261126T091852Z. Contains locked MySQL dump
(54 MyISAM and 2 InnoDB tables), checkout/config archive, backend-data archive,
container metadata, revisions and SHA256SUMS. Application writers were stopped
for the database/data capture and restarted. All three archive checksums and
compression/archive checks passed. Previous image references remain tagged;
rollback-images.yaml is in the backup. This is integrity verification, not a
completed restore rehearsal or off-host backup.

Transferred source-only archive SHA256
e8fc49a71e10e8b2d8bf0865c652eec1d187fafde9c926bcf9819f774876001d,
verified remotely and built backend/frontend candidates on the VM. Candidate
backend image: 5ca03eb24e41067b4533622d99740554c612ff705d4270416b66a8cfb6891462;
frontend: 02538193dbf66a6432ec9bc68be8d586db2f66413727b68b264b67d78235c0d1.
Compose profile mysql is required even for configuration inspection; an initial
inspection omitted it and failed without changing running containers.

Deployed only backend/frontend with --no-deps --no-build and health-gated wait;
MySQL was not recreated. Live override: /root/backups/s04-candidate-images.yaml.
Both application containers and MySQL are healthy. Frontend/session HTTP reads
succeeded; guest employee administration returned 401. S04 capability catalog
is present. Users, roles, role_permissions, orders, bills, payments and payrolls
counts/checksums match the predeployment snapshot, as do exact role assignments
and pending-account IDs. No mutation acceptance tests ran on the working DB.
Initial counts: 27 users, 7 roles, 118 grants, 32749 orders, 10053 bills,
3618 payments, 526 payrolls. New permissions were not assigned automatically.

S04 is FIXED for Phase 1; deferred Phase 2 prevents a fully verified migration
claim. Explicit operator grant decisions remain necessary for staff delegation.
Git commit/push and exact VM checkout reconciliation follow the successful
deployment; their results must be recorded separately. S05 is next.

S04 Git publication completed after successful deployment: backend 1134fc5 on
origin/fix/mysql-runtime; frontend ca82138 on origin/main. Both VM repositories
fast-forwarded cleanly to those exact revisions. Compared deployed candidate
employee API/UI source against checkout source successfully. Final frontend,
backend and MySQL health checks passed; HTTP session read succeeded. Running
application images remain the explicit candidates via the preserved override;
future Compose operations must include that override or deliberately rebuild
the synced checkouts. Backup and previous image tags remain available.

## S05 parent-document authorization — 2026-11-26

Inspected archived report controller, report models/contracts, current bill/order
detail, all report discovery/form/generation handlers and frontend callers.
Confirmed report handlers had authentication-only access independently of domain
read checks. Added shared bill/order read helpers and used them for detail and
report consumers. Bill documents require view_accounting_bills; Orders documents
(including raw calculation transcripts) require view_menu_orders. The bill-linked
order-document collection requires both. Existing bill-document linked order
summaries remain bill-scoped as in bill detail; raw order reports do not inherit
bill-read authority. Shared-team visibility is retained; no owner-only rule or
new export grant was invented. Settings authority does not imply document access.

Discovery, form metadata and GET/POST generation reject deleted parents even
with view_trashed; missing/unknown/deleted report and parent IDs are independent.
Authorization precedes rendering. Updated permission manifest; payroll remains
under its existing separate policy. No role grants or financial formulas changed.

First real-session run failed fixture setup (missing order status); corrected
fixture and reused session helpers without inheriting unrelated employee tests.
Six focused SQLite cases then passed; existing 15 report tests passed. Expanded
matrix covers all eight supported report types, both generation methods, repeated
denials/all-table snapshots, guests, pending/unrelated staff, domain readers,
deleted/missing parents, unknown models and revocation. Six cases passed on each
guarded disposable MySQL InnoDB/MyISAM schema, no skips. Local backend image built.
Full backend run completed: 589 tests OK, including 200 opt-in skips. Full
isolated browser run completed: 22 workflows and 19 frontend helper tests passed.
Final review corrected a manifest-only description accidentally placed under
pricing; pricing policy is unchanged. No scenarios.md edits. Backup, deployment
and push have not started for S05: SSH key authentication was denied and no
S04_SSH_PASSWORD is available in the resumed process environment. Existing live
deployment is unchanged; do not mark S05 deployed until verified backup, rollout,
health/data checks and publication complete.

### S05 deployment attempt — 2026-11-26

SSH access restored using process-only credentials. Verified clean VM checkouts
(backend 1134fc5, frontend ca82138), healthy S04 images and actual MySQL volume
rework_mysql_data. Fresh locked dump, checkout/config and data archives verified
with gzip/tar and SHA-256 at /root/backups/s05-20261126T095151Z; rollback image
tags retained. No restore rehearsal. Uploaded source archive SHA-256
6e2f2afb69540fe8351a126932ed23bea1bf64d21c6abda3cf4cff2c3df065a8;
both VM S05 candidate images built.

First attempt reached healthy candidate containers but an operational checker
indentation error triggered automatic application rollback; corrected checker.
Second attempt reached healthy candidates but integrity comparison detected bills
count 10057 -> 10058 and checksum 2954883252 -> 3442940039. Other compared
business tables, role grants and pending accounts were unchanged. Automatic
application rollback completed; frontend/backend/MySQL healthy and session health
endpoint passed. Do not assume concurrent activity explains the added bill.
Paused pending investigation/operator confirmation; no database restore, deletion,
grant broadening, Git commit/push or VM checkout synchronization performed.

### S05 successful rollout — 2026-11-26

Operator confirmed the extra bill was created by another developer and authorized
continuation. Preserved that data; took a new locked backup at
/root/backups/s05-20261126T101416Z, verified gzip/tar and SHA-256, and retained
rollback images. No restore rehearsal. Fresh baseline includes 10058 bills.
Application-only rollout succeeded with s05-candidate-backend and
s05-candidate-frontend; both healthy, MySQL unchanged and healthy. Compared
users/roles/role_permissions/orders/bills/payments/payrolls counts/checksums,
exact role grants and pending accounts: unchanged. Existing S04 permission catalog
preserved. Session/home health checks passed. Active deployment uses existing
Compose files with --profile mysql and /root/backups/s05-candidate-images.yaml.
Actual database volume remains rework_mysql_data. No working-database mutation
QA or automatic grant changes performed. Git publication/synchronization follows.

Publication completed: backend implementation a0fae30 on fix/mysql-runtime and
frontend e76d75c on main pushed successfully. Both VM checkouts fast-forwarded
to those revisions with clean working trees; deployed application sources match
the staged candidate. Independent verification passed: all three service health
states healthy, report discovery/form/generation guest denials 401, deployed
report/resource-read hashes match candidate, actual MySQL volume and rollback
images retained. Session health passed after checkout synchronization. S05 Phase 1
is complete; Phase 2 remains deferred. Next finding is S06.

## S06 bill/payment deletion authorization — 2026-11-26

Confirmed bills and bill-owned payments used edit authority for DELETE/restore.
Implemented shared lifecycle policy: view_accounting_bills AND existing
delete_accounting_bills; restore additionally requires restore_trashed and
permanent deletion additionally requires delete_trashed. Payments deliberately
share bill-delete authority rather than introducing/auto-granting a new permission.
Payment lifecycle requires an active matching bill; restore the parent first.
Delete does not require edit; editors without delete can still save.
API capability flags and bill/payment controls now distinguish edit from delete.
No grant/bootstrap changes, working-database mutation QA or scenarios.md edits.

Four real-session regressions cover repeated denied requests with all-table
snapshots, editor saves, trash-only/delete-without-read denial, domain+lifecycle
success without edit, parent mismatch/deleted parent, and grant revocation.
Focused run: 13 tests passed. Isolated MySQL: four passed on InnoDB and four
on MyISAM. Backend Docker image built. Local frontend build could not start
because local Vite dependencies are absent; existing disposable browser harness
installs lockfile dependencies. Full backend and browser validations started;
S06 backup/deployment/commit/push not started.

Full first run: 597 tests, one failure (old session test expected edit-only
payment deletion). Updated test to assert edit-only denial then explicitly grant
delete before ownership/lifecycle assertions; full rerun started. Existing 22
browser workflows passed. Added synthetic bill-editor fixture and dedicated S06
browser case; first run served stale prebuilt frontend and found the legacy delete
link, so current frontend image rebuild and browser rerun are required before
acceptance. Do not interpret the stale-image run as validating the changed UI.

Validation completed after rebuilding the frontend image: full backend 597 tests
OK (204 opt-in skips); 23 browser workflows including S06 and 19 frontend helper
tests passed. Both application images built locally and on VM. New locked backup
verified at /root/backups/s06-20261126T103926Z (gzip/tar and SHA-256; rollback
images retained, no restore rehearsal). Candidate archive SHA-256
1b746e6a1373ba2826032207b9607b71b5df072b90fe4538e2e4ffaf3d4a70d8.
Fresh baseline: 10058 bills; other business counts and pending account [28]
recorded. Application-only deployment started; integrity/health verification and
Git publication remain required before marking complete.

S06 rollout succeeded: s06-candidate-backend/frontend healthy, MySQL unchanged
and healthy. All compared business counts/checksums, exact role grants and pending
accounts unchanged, including 10058 bills. S04 permission catalog preserved.
Existing Compose files plus --profile mysql and
/root/backups/s06-candidate-images.yaml select deployed images. Actual MySQL
volume rework_mysql_data preserved. Session/home health passed. No working DB
mutation QA, grants broadened, or scenarios.md changes. Publication follows.

Publication complete: backend ad2ef07 (fix/mysql-runtime) and frontend 68a951c
(main) pushed and VM checkouts fast-forwarded cleanly. Deployed accounting helper,
bill and payment source hashes match candidate; independent service/volume/
rollback-image/session checks passed. Checkout source comparisons passed and
session health remained good after synchronization. S06 Phase 1 complete; next
finding S07. Phase 2 stays deferred.

## Approved accountant payer-edit grant — 2026-11-26

Operator explicitly approved payer creation/editing for existing accountants.
Resolved unique live role Бухгалтерия (id 7), required existing payer-read grant,
snapshotted roles/exact role_permissions under /root/backups/accountant-payer-grant-*
and serialized update through security_writer. Added only edit_accounting_payers;
verified no removals or unrelated additions before commit. First result reporting
failed JSON serialization after successful commit; idempotent retry confirmed
effective grant true with zero further additions/removals. Retry snapshot at
/root/backups/accountant-payer-grant-20261126T110203Z. No payer/business data was
created or changed; no delete/admin grants added. This is an approved operational
grant, not an automatic bootstrap policy change.

## S07 initial credential-reset increment — 2026-11-26

Inspected finding, employee reset/update, session password fingerprints, persistent
remember authentication, public password reset and existing real-session tests.
Confirmed employee password reset left remember_token intact. Shared
credentials.replace_password now sets password hash and clears remember digest;
employee and public reset use it in their existing commit. Added real cookie
regression: old password/session/remember rejected, new password accepted, unrelated
actor session retained. Focused run: five tests passed (new case plus existing
SQLite session suite). No S07 deployment/commit/push yet. Still required: policy
and coverage for firing/deletion/restoration/email/role changes, missing-fingerprint
compatibility, remember use/rotation decision and historical MySQL atomicity;
full regression/MySQL/browser validation and normal backup/rollout sequence.

### S07 security-stamp increment

Added nullable per-user security_stamp and additive migration 2026-11-26-01.
Password replacement rotates stamp and clears remember digest together on the user
row. Employee email/role/fired transitions and soft-delete/restore do likewise;
ordinary profile edits do not. Session validation requires password fingerprint
and matching stamp; missing-password-version compatibility bypass removed.
Login/registration/remember authentication record the current stamp. Existing
unstamped sessions with a valid password fingerprint remain compatible until a
revoking event. No automatic role grant or credential-data rewrite in migration.

Real-cookie lifecycle regression covers email/role changes, firing then unfiring,
delete then restore, ordinary profile edit continuity and unrelated actor session.
Focused session/employee run: 30 tests OK, 12 opt-in skips. Two S07 cases passed
on each isolated MySQL InnoDB/MyISAM engine. Added repeatable migration-preservation
test afterward; validation pending. Full backend run started. Still open: complete
suite/schema compatibility feedback, remember rotation decision, concurrency/reset
atomicity review, browser/build and backup/schema rollout planning. Not deployed.

### S07 serialized writers and recovery consumption

Initial full suite: 601 tests OK, 206 opt-in skips. Added security_writer to
login, password-email and public-reset aliases to serialize against employee
credential changes. Recovery material is consumed before credential updates;
MyISAM can lose a recovery token on failure but cannot claim transactional
rollback across tables. Password/stamp/remember update stays on one user row.
Employee security events discard prior recovery tokens. Remember tokens replace
on remembered login and revoke on security changes, not on every parallel request.
Policy/rollout constraints documented in docs/s07-credentials.md; S08 remains
separate. Nine focused tests passed; backend image rebuilt. Five S07 cases passed
on each disposable MySQL engine; existing 23 browser workflows and 19 helpers
passed. Added old-column migration preservation and real browser-cookie reset
cases afterward; their MySQL/browser reruns are in progress. No S07 server schema
change, deployment, commit or push yet. Approved accountant grant stays intact.

Latest full validation: 607 backend tests OK, 209 opt-in skips. Six S07 tests
passed on each disposable MySQL engine, including actual old-column preservation
across repeated upgrade. All 24 browser workflows (including saved session and
remember-cookie rejection after employee reset) and 19 frontend helpers passed.
Fresh locked backup /root/backups/s07-20261126T131043Z passed archive/SHA-256
verification; rollback images retained, no restore rehearsal. Uploaded archive
SHA-256 3940fb660f7711b39869c316df6ad8b4e9621fda6146e604bbbef3b3c46a3d08;
both candidate images built on VM. Schema-aware rollout started; additive column
is retained on image rollback. Existing user values compared via logical digest
excluding new column, other business tables via counts/CHECKSUM, exact grants
including approved accountant payer-edit assignment preserved by assertion.
Rollout verification and publication pending.

First schema rollout stopped on MySQL 1067 invalid created_at default (historical
zero-date users column). Automatic rollback restored healthy S06 images. Updated
additive migration to temporarily use session-local NO_AUTO_VALUE_ON_ZERO and
restore the original SQL mode in finally, matching existing compatibility pattern.
Extended disposable MySQL migration test with zero-date created_at default and
SQL-mode restoration assertion; reruns pending. Do not mark S07 deployed.

Zero-date test initially failed in test fixture DROP COLUMN preparation, not the
updated migration; corrected preparation SQL mode. Six S07 tests then passed on
each MySQL engine (including old-column preservation and original mode restored).
Six focused SQLite tests passed. Repackaged candidate SHA-256
365c6ae38c744faf7ea6195516ea19f685b2f73e60665d943eeb73615f808508,
VM candidate-v2 images built; second schema-aware deployment started.

S07 deployment completed. Migration command consumed remaining streamed shell
stdin after successful DDL; corrected with /dev/null and resumed application-start
and invariant checks in a separate script. All services healthy. Existing user
column digest, business table counts/checksums and exact grants matched baseline;
new stamps all null as intended, accountant payer-edit grant preserved. No business
mutation QA or automatic credential rewrite. Active Compose override:
/root/backups/s07-candidate-images.yaml with --profile mysql; rework_mysql_data
preserved. Backup /root/backups/s07-20261126T131043Z and rollback tags retained.
No restore rehearsal. Publication and independent verification follow.

## F14 payment legal/bank fields — 2026-11-28 (local only)

- Confirmed the missing legacy recipient/payer legal blocks in the XLS builder.
  Read the review and migration/status documentation, legacy active XLS template,
  report routes/settings/model, frontend caller and existing workbook/security
  tests. The actual repositories retain their `legacy-typo-*` names; this existing
  `docs/review-progress.md` remains the progress log. `scenarios.md` was not read.
- Added 20 controlled plain-text report settings: organization, beneficiary,
  personal account, INN, KPP, bank, BIK, unified treasury account, treasury account
  and address for each party. The settings screen saves them through the existing
  report-settings capability into existing ReportParam rows; no migration, live
  data write or archived-bank default seed. Existing signatories are preserved.
- XLS renders both complete legal blocks ahead of the work table. Leading zeros
  and line breaks remain text; merged rows reserve wrapped-line height. Totals,
  active-order filtering, zero-quantity handling and signatures are unchanged.
  Missing/deleted/empty settings produce explicit missing markers and a prominent
  `НЕ ДЛЯ ОПЛАТЫ` warning, not apparently valid archived bank data. Duplicate active
  requisite aliases fail export/save with 409 before writes.
- Requisite updates validate the full known alias set, plain text <=2000 chars and
  no NUL; the individual scoped parameter editor applies the same text limit.
  No new route or authorization bypass. Existing real-session report permission,
  parent visibility and deleted-parent tests are included in focused validation.
- Final focused report/requisite/golden/authorization/contract suite: **33/33 in
  11.518s**, warnings as errors. Tests assert every synthetic field in GET and POST
  workbook output, leading zeros/newlines, repeated saves, no writes on exports,
  invalid/denied updates, deleted/missing/duplicate values and individual edits.
  An initial test setup omitted the borrowed fixture's mysql=False flag; corrected
  before the successful runs. Golden tests now locate semantic rows instead of
  assuming the old truncated legal header's fixed row positions.
- Browser F14 acceptance **1/1 passed in 2.7s**: all 20 settings save/reopen and
  failed validation retains operator input. Full Chromium suite **38 passed,
  one opt-in skip in 1.2m**; owned local servers cleaned up. The first broad command
  exceeded the tool's 30-second limit and is not counted; the logged managed rerun
  completed successfully. Frontend **30/30** and production build passed.
- No Docker/MySQL run: no database schema or engine-specific SQL change. No
  remote access, push, deployment, working-database access or Phase 2 scenario run.
  Current bank values and accounting/physical print approval remain required before
  rollout, not proven by synthetic tests or complete configuration. See
  `docs/f14-payment-requisites.md` for setup and explicit human approval checklist.
  F15 spreadsheet print metadata remains next and separate.
- Full backend discovery result will be appended after completion. It started
  before the final duplicate-export/individual-size guards and additional scoped
  parameter regression; those final changes are covered by the 33-test rerun.
  Root evidence: `f14-backend.err`, `f14-browser.txt`, `f14-browser.err`.

### F14 final validation

- Full backend discovery completed: **1121 tests in 479.413s, OK, 313 opt-in
  skips**, warnings as errors. The final additional scoped-parameter test was
  added after discovery loaded the module; final focused rerun after all code
  changes and LF normalization: **33/33 in 9.833s**. No broader pass over an
  identical final source revision is claimed.
- Python compilation passed. Staged checks initially identified CRLF whitespace
  in new files; those files were normalized to LF. Both staged diff checks pass.
  Browser servers cleaned up and no owned Docker QA container remains. No remote
  or working-database access was performed.

## F15 spreadsheet report printing — 2026-11-28 (local only)

- Traced the complete F15 review entry, legacy ReportController page setup,
  report model/settings UI and API, all three report XLS builders, availability
  aliases and existing workbook contracts. Legacy sets saved paper/orientation,
  width-fit 1 / height-fit 0. Confirmed the old rework never applied saved settings
  and accepted `xlsx` definitions while emitting XLS bytes.
- Added a shared ReportWorkbook/apply_report_print boundary for economy (normal
  and wide), design and payment reports. Saved A3/A4 maps to BIFF paper 8/9;
  portrait/landscape, enabled fit-to-pages, width=1 and height=0 are explicit.
  Applied legacy margins and page-number footer. Print areas include every used
  A:H row through final notes/totals/signatures. Repeat rows use economy order
  context, design title and payment's dynamically located table header; unrelated
  later section headers are not misleadingly repeated over different columns.
- xlwt lacks public defined-name support. Isolated the narrow Link Table
  extension in app/spreadsheet_print.py rather than patching dependencies or
  rewriting compound-file offsets. Built-in Print_Area/Print_Titles are scoped
  to each sheet and evaluated by xlrd tests. Multiple sheets, apostrophes in sheet
  names and repeated save are covered. Future xlwt upgrades must rerun these tests.
- Catalog availability, bill-level order collection and direct GET/POST generation
  now accept XLS only, matching report_contract.py. Historical unsupported XLSX
  definitions return 501, not a mislabeled file; no catalog row is auto-rewritten.
  Payroll is outside these catalog settings and unchanged. No schema migration,
  snapshot write, recalculation or economic-value change.
- F15 tests independently inspect serialized SETUP, WSBOOL and margins plus xlrd
  evaluated print names for all A3/A4 x portrait/landscape combinations across
  four variants, including 90 payment rows. API regression changes saved settings
  then checks the next exported artifact; XLSX is unavailable and rejected.
- Initial testing found xlwt header/footer setters require bytes (corrected), an
  off-by-one expected payment-header row in the new test (corrected to the actual
  column header), and five old F12 direct-builder mock reports without paper/
  orientation (added the real model's A4/P defaults to the fixture). Production
  settings remain validated, not silently defaulted around invalid data.
- Final focused report/economy/golden/contract/real-session authorization suite:
  **66/66 in 31.559s**, warnings as errors. Initial broad foreground command hit
  the tool timeout; logged background reruns provide final evidence. Initial full
  discovery was stopped after the mock-fixture defect was found and restarted;
  that interrupted run is not counted as passing.
- Complete local Chromium **38 passed, one opt-in skip in 1.2m**, frontend unit
  **30/30**, production build passed. No frontend source changes were needed.
  Office software was not available on PATH; staff preview/physical-print approval
  remains a rollout gate. See docs/f15-spreadsheet-print.md for the exact contract
  and staff checklist. Current payment bank data still needs F14 accounting approval.
- No remote access, push, deployment, working-database access, Docker/database
  engine change or Phase 2 scenario execution. Full backend final result follows.
  Root evidence: f15-focused-final.err, f15-browser.txt, f15-browser.err,
  f15-backend-final.err. New files normalized to LF after CRLF whitespace checks.

### F15 final validation

- Complete restarted backend discovery: **1125 tests in 466.364s, OK, 313 opt-in
  skips**, warnings as errors, covering final implementation and corrected fixture.
  Focused **66/66**, Chromium **38 passed / one opt-in skip**, frontend **30/30**
  and production build passed. Python compilation and staged diff checks pass.
  Final independent F15 metadata rerun **3/3 in 0.258s**. No QA servers or owned
  Docker QA containers remain. F16 remains the next unresolved functional blocker.

## F16 blank mutation failures and recovery — 2026-11-28 (local only)

- Re-read the complete F16 finding, the legacy BlankController lifecycle, the
  rework order API, S03 order authorization/resource scope, F06 child-refresh
  behavior, Svelte blank handlers, browser fixture roles and existing tests.
  The backend already had the required permission-aware trash behavior from the
  security work: `view_trashed` includes deleted blanks, `restore_trashed`
  restores them, `delete_trashed` permanently removes them, deleted parents and
  cross-parent children are denied, and ordinary readers do not see deleted rows.
  Existing real-session authorization tests prove this without mocked permissions.
- Added a shared frontend `orderMutation` boundary. It distinguishes HTTP
  validation/authorization/server failures, malformed response bodies and network
  aborts, including the controlled `missing_blank_price` diagnostic. Blank form
  state, dirty parent state and navigation are changed only after a confirmed
  successful response; failed create/edit/copy/delete/restore/order-delete
  requests leave the user on the current screen with the entered values intact.
- Added busy guards for blank create/edit/copy/delete/restore and order lifecycle
  operations. The form and lifecycle controls disable during the request, while
  handler-level guards prevent programmatic/double submits. Successful child
  mutations retain F06's child-only refresh and invalidate the calculation rather
  than reloading away unsaved parent fields.
- Added native confirmation before soft-delete and permanent-delete actions.
  Permanent deletion uses the explicit `/permanent` endpoint only for a row already
  in trash; cancellation makes no request. Existing successful recovery controls
  remain permission-derived from the backend response rather than menu visibility.
- Added permanent frontend helper/unit coverage for 422/403/500, malformed JSON,
  validation details, missing-price diagnostics and network failure. Added two
  isolated local Chromium workflows covering all mutation failure classes,
  retained blank/parent inputs, retry, duplicate-submit suppression, copy
  invalidation, delete confirmation, restore/permanent delete, and reader trash
  isolation. No working database or remote service was used.
- F16 focused backend real-session order authorization: **24/24 passed in
  18.412s**, including deleted-parent/child scope, cross-parent denial,
  repeated lifecycle requests, restore/permanent-delete capability and
  view-trash filtering. Frontend unit suite: **31/31 passed**. Production build:
  **passed**, Vite transformed 162 modules. F16 Chromium: **2/2 passed in 6.7s**.
  Python/backend and frontend diff checks are clean.
- One initial F16 browser command was intentionally superseded: it set managed-local
  mode without starting the disposable services and failed before navigation with
  connection refused. The corrected run started the browser-only SQLite fixture,
  local Uvicorn/Vite processes, then passed both workflows. The first failed
  setup run is not counted as application evidence.
- Local QA services were stopped after validation. No deployment, push, schema
  migration, working-database access, historical rewrite or Phase 2 scenario
  execution was performed. F17 remains the next unresolved functional blocker.

## F17 calculation divisor validation — 2026-11-28 (local only)

- Reproduced the review cases in disposable SQLite fixtures: an order blank with
  both `details_per_sheet` and `pages_per_sheet` zero produced empty calculation
  steps and could later fail through incomplete consumers; compilation stages
  accepted `together=0`; afterprint/printer helpers used `max(..., 1)` and could
  silently turn malformed divisors into valid-looking costs. Historical malformed
  afterprint parameter bytes also raised during calculation.
- Reference creation/update boundaries now reject non-positive `together` factors
  for compilation stages and afterprint stages. Printer-process stage creation and
  update use the same positive-divisor rule. Existing imported rows are not
  rewritten; they are diagnosed at calculation time.
- Added a read-only `calculation_input_errors` preflight before order or blank
  recalculation. It checks positive order printing, required book/poly imposition,
  printer/afterprint/compilation stage divisors and active afterprint parameter
  decoding. Invalid current or historical data returns HTTP 422 with a stable
  `invalid_calculation_input` code and field diagnostics before calculator writes.
  The route catches remaining value/arithmetic/key/decimal failures and rolls back
  the session, preserving prior blank costs and order snapshot bytes.
- Removed silent zero-divisor clamping from afterprint and wide-printer helpers;
  direct calculation now raises an explicit `ValueError`, while HTTP callers
  convert it to the diagnostic 422 contract. Normal valid calculations and legacy
  zero waste remain unchanged. The general printer color fallback is intentionally
  retained because it is a capacity default, not the divisor under review.
- Permanent regressions cover zero compilation/afterprint/printer stage factors,
  zero imposition, malformed PHP/JSON afterprint bytes, direct helper failures,
  route-level 422 responses and unchanged cost/snapshot persistence. No historical
  record is auto-repaired or recalculated by a read.
- F17 focused reference/calculation suite: **23/23 passed**; earlier expanded
  F17-focused run before the final direct-helper assertion: **34/34 passed**.
  Additional blank price/API suite: **31/31 passed**; order calculation suite:
  **12/12 passed**. Python compilation and backend diff checks pass. A combined
  long command hit the shell's 30-second capture timeout and was split; no test
  failure was reported by that timeout.
- No frontend source change was needed: existing order/blank save flows already
  render backend `message` values and retain the form on 422. No deployment,
  push, schema migration, working-database access, Docker QA or Phase 2 scenario
  execution was performed. F18 remains the next unresolved functional blocker.

## F18 mutation validation and trash scope — 2026-11-28 (local only)

- Re-read the F18 review evidence, current order/blank routes and aliases,
  models/storage ranges, resource-read helper, S03 order authorization, F04 blank
  pricing validation, F08 operation ownership, orphan-preservation tests and the
  legacy request/controller paths. Confirmed the remaining gaps: order updates
  accepted nonexistent customer/manager/status/bill IDs and unsafe date/number
  values; copy accepted the same replacement references; blank printer/process
  relationships were not validated as one owned chain.
- Added shared `validate_order_values`, `validate_order_references` and
  `validate_blank_references` boundaries. Order title/format/volume lengths,
  positive bounded printing, finite monetary/dimension ranges and ISO dates are
  checked before writes. New or changed references must be active and compatible:
  status, manager (not fired), customer, bill, printer, printer process, paper and
  production-compatible material. A historical missing reference is preserved when
  the submitted value is unchanged, but cannot be newly assigned or replaced by an
  orphan. Printer processes must belong to the selected printer.
- Applied validation to order create/update/copy and blank create/update paths,
  including the compatibility POST/PUT order aliases. Order history now uses the
  shared readable-resource scope, so deleted orders require `view_trashed` and
  missing/deleted-parent reads do not leak through the direct history route.
  Existing S03 central authorization continues to block child writes under deleted
  parents and applies reader/restore/permanent-delete permissions consistently.
- Added real-session regressions for invalid references, invalid dates, copy
  bypasses, printer/process ownership, unchanged historical orphans, and no-write
  behavior. Updated the synthetic authorization blank fixture to include valid
  imposition because F17 correctly rejects zero-imposition calculation input.
- Focused F18/F04 blank/reference suite: **33/33 passed**. Order authorization plus
  orphan preservation: **27/27 passed**. The earlier combined command exceeded the
  shell's 30-second capture limit and was split; individual runs passed. Python
  compilation and backend diff checks pass.
- No frontend source change was needed: existing forms already submit server
  responses and preserve invalid input. No deployment, push, schema migration,
  working-database access, historical rewrite, Docker QA or Phase 2 scenario
  execution was performed. F19 remains the next unresolved functional blocker.

## F19 nested order routes and hash destinations — 2026-11-28 (local only)

- Re-read the legacy order/blank/operation route declarations, current Svelte
  route dispatch, OrderDetail tab state, safe destination helper, order/list/bill
  return links and existing browser/route tests. Confirmed the migrated app only
  recognized `/orders/<id>` and `/orders/<id>/copy`; legacy bookmarks such as
  `/orders/<id>/blanks/create`, `/prepresses/<id>/edit`, `/compiles` and hash
  destinations opened the migration placeholder or always reset to the total tab.
- Added pure `orderRoute`/`hashTab` parsing in navigation.js. Supported legacy
  order edit, blank, prepress, redaction, compilation and other-work paths map to
  the existing OrderDetail tabs. Blank edit bookmarks also select the existing
  blank editor when the child is present. Copy remains a separate supported route;
  unknown child shapes remain an explicit unsupported placeholder rather than
  being guessed into the wrong workflow.
- OrderDetail now accepts the mapped initial tab/blank, reads supported hashes,
  listens for hash changes, and updates the URL hash when users switch tabs using
  `history.replaceState` without a page reload. Existing same-origin destination
  validation remains unchanged, so legacy return links cannot become open redirects.
- Added route-parser unit tests for all supported child families, copy/unknown
  rejection and hash fallback. Added a disposable local Chromium workflow that
  creates an order, opens legacy edit/create/show bookmarks directly, verifies the
  correct tabs and placeholder absence, and checks hash round-tripping.
- Frontend unit suite: **32/32 passed**. Production build: **passed**, Vite
  transformed 162 modules. F19 browser workflow: **1/1 passed in 2.9s**.
  Frontend diff checks are clean. The first test run exposed only an accidental
  test-import edit during patching; it was restored before the passing run.
- Disposable local Uvicorn/Vite services were stopped. No backend source change,
  deployment, push, schema migration, working-database access, or Phase 2
  scenario execution was performed. F20 remains the next unresolved functional
  blocker.

## F20 calculation currency contract — 2026-11-28 (local only)

- Read the full root review and migration/status documentation (excluding
  scenarios.md); traced archived Blank/Printer/Price behavior, current helpers,
  models, HTTP recalculation callers, price-snapshot normalization, report/payroll
  consumers and existing deterministic/API tests. The active log remains this
  file; rework/backend/review-progress.md is an obsolete layout reference.
- Confirmed calculate_wide_printer dropped target currency at resolve_price.
  Also confirmed that paper_price snapshots/manual overrides, negotiated totals,
  blank.cost and order snapshots have no currency discriminator and are RUB.
  Converting only wide printing would leave mixed units and non-RUB persisted
  costs consumed as RUB. Selected the review's explicit RUB-only aggregate option.
- calculate_order and calculate_blank now reject non-RUB targets with a stable
  unsupported_calculation_currency ValueError before queries/calculation/writes,
  including empty/work-only orders and every production type. Existing currency
  parameters remain as guarded compatibility arguments. HTTP recalculation
  already explicitly uses RUB; no route, authorization or schema change needed.
- The read-only wide-printer helper now accepts and forwards currency just like
  normal printing. Current-rate (not historical-rate) conversion remains the
  established Price::inCurrency rule. Stored material prices are never refreshed
  or converted on recalculation. README documents the persistence/helper boundary.
- Added permanent in-memory SQLite regressions: known USD/RUB/EUR conversion,
  all aggregate production types rejecting alternate/invalid targets without
  changing blank cost, price override, order total or snapshot bytes, empty-order
  rejection, RUB blank aggregation and repeated order snapshot calculation.
  At USD=100 RUB and EUR=125 RUB, 9 payment units at USD 2 resolve to RUB 1800,
  USD 18 or EUR 14.4 in the helper. Persisted RUB print 1800 + material 36 = 1836;
  negotiated sale total 1000 and stored material unit price 4 remain unchanged.
- Focused currency/blank/matrix/order suite: **34/34 passed in 1.625s** with
  warnings as errors. Existing real-session blank-price and bodyless order
  recalculation API checks: **2/2 passed in 1.168s**. Frontend **32/32 passed**;
  production build passed (162 modules). Python compilation and diff checks pass.
- Full backend discovery is running separately; final outcome appended below.
  It started before the final repeated-order test was added; the focused run
  above includes that test. No Docker/MySQL/browser acceptance or Phase 2 claim
  is made for F20. No VM access, push, deployment, migration, working-database
  access, historical rewrite or scenario execution occurred. F21 remains next.

### F20 final validation

- Full backend discovery: **1140 tests in 473.033s, OK, 313 opt-in skips**,
  warnings treated as errors. This run started before the final repeated-order
  regression; the final focused **34/34** run includes it. Discovery counts include
  inherited test classes and are not counts of distinct business acceptance cases.
- Complete blank-price/reference real-session API suite: **33/33 passed in
  25.872s**. Snapshot/report golden-data checks: **7/7 passed in 0.348s**.
- Evidence: workspace f20-backend.err / f20-backend.txt. No new browser or MySQL
  run was required for this helper/storage-contract change; those environment
  acceptance gates and Phase 2 remain pending. F21 is still unstarted.

## F21 whole-order calculation persistence — 2026-11-28 (local only)

- Re-read F21, legacy Blank::calc save behavior, migrated calculation services,
  HTTP callers, schema/session configuration, snapshot/freshness/report consumers,
  existing tests and the guarded Docker MySQL harness. Confirmed each blank
  committed before the order snapshot was serialized; a later exception could
  permanently leave changed blank costs alongside an old order snapshot.
- Split numerical calculation from persistence. Whole-order calculation now
  computes all blanks in deterministic ID order, builds the aggregate and fully
  serializes its snapshot without assigning/flushing costs. Only after successful
  computation does the service assign all blank costs and the snapshot and perform
  one commit. Any calculation/serialization/flush exception rolls back the service
  transaction. Standalone blank recalculation owns one commit; nested blank calls
  are explicit persist=False previews and never commit the caller's transaction.
- Both public helpers support persist=False read-only previews: no calculated ORM
  assignments, flush or commit. Existing HTTP recalculation uses the persisted
  service default, retaining its authorization/preflight/422 contract. Numerical
  formulas, RUB contract, historical read bytes and negotiated totals are unchanged.
- MyISAM cannot provide rollback/crash atomicity. Added a fail-closed storage gate:
  SQLite is supported; MySQL affected orders/blanks tables must be InnoDB before
  persisted recalculation. Unsupported/mixed storage returns the existing HTTP 422
  diagnostic with transactional_calculation_storage_required before assigning
  calculated values. Read-only preview/historical reads remain possible. No schema
  conversion or historical rewrite was performed. README documents the operational
  engine inventory/backup/approval/migration gate and session ownership contract.
- Permanent real-session fixtures cover a second-blank injected failure, genuinely
  malformed historical finishing parameters on the second blank, serialization
  failure, a database-write failure after the first UPDATE executed, one-commit
  success, preview without pending changes, HTTP failure/engine checks and unchanged
  costs/snapshot/sale total even if a caller commits after a calculation exception.
- Focused calculation/currency/matrix suite: **37/37 passed in 3.112s**. Full
  atomicity/API module (including inherited authorization cases): **32/32 passed
  in 25.815s**. An initial write-failure test incorrectly assumed ORM table flush
  ordering; it now injects failure on the second UPDATE and verifies rollback of
  the already-executed first UPDATE, regardless of table order.
- Extended owned disposable Docker harness with --finding F21. Final identical-code
  run: **20/20 InnoDB in 30.770s**, **19 passed / one rollback-only skip on MyISAM
  in 30.417s**. MyISAM tests assert no-write persistence denial, not fake rollback.
  Tmpfs container removed. Logs: f21-mysql-final.txt / f21-mysql-final.err.
- Frontend **32/32** and production build passed (162 modules). Browser F06/F11/F16
  run initially passed four workflows and exposed an old F16 hashless-URL assertion
  after F19 hash synchronization. Updated only that assertion to preserve the
  actual current #blanks URL on failed order deletion; final browser result below.
- Full backend discovery started before the final historical-parameter test was
  added; final focused and MySQL runs include it. Final discovery/browser results
  appended below. These tests are Phase 1 evidence, not Phase 2 scenarios.
- Limits: transaction atomicity is not serialization against concurrent catalog or
  input writers, and the frontend save/recalculate two-request sequence remains
  separate. Nontransactional legacy tables require operator-approved conversion
  before persisted recalculation; no crash recovery or unrelated MyISAM mutation
  atomicity is claimed. No VM access, push, deployment, working-database access,
  schema migration, historical rewrite or scenario execution occurred.

### F21 final validation

- Fresh full backend discovery: **1213 tests in 518.884s, OK, 333 opt-in skips**,
  warnings treated as errors. This run includes the final F21 tests and the
  inherited suite; it is not a count of distinct acceptance scenarios.
- Final F21 Docker result remains **20/20 InnoDB passed** and **19 passed with
  one rollback-only skip on MyISAM**. Final Chromium result remains **5/5**.
  The intentionally failed attempt to address a nonexistent snapshot test name
  was not counted; the corrected snapshot test passed **1/1**.
- No backend/frontend process, QA container or browser service remains running.
  Both repositories were staged with clean diff checks; only the backend F21
  commit and the related frontend F19-compatible assertion are pending commit.

### F21 final validation (local)

- Final Chromium F06/F11/F16 rerun: **5/5 passed in 11.0s**. The initial run's
  stale hashless assertion is superseded by this pass. No frontend runtime change.
- Freshness/snapshot/report/work-price focused checks: **14/14 in 1.657s**;
  F11 real-session API/PDF/historical-adapter acceptance: **1/1 in 0.801s**.
  One attempt named a nonexistent F11 test and was corrected; not counted as pass.
- Initial full discovery did not produce a summary and was explicitly stopped
  after process inspection confirmed it still existed. A fresh full discovery is
  running in f21-backend-final.txt / f21-backend-final.err; outcome appended next.
- Disposable browser services are stopped; Docker harness removed owned containers.
  Python compilation and both diff checks pass. Phase 2 remains deferred.

## Phase 2 local execution increment — 2026-11-28

- Read scenarios.md in full and entered Phase 2 on backend ddf60e8 / frontend
  f9c90c6. Created exactly twenty reports at workspace scenario-reports, named
  scenario-01 through scenario-10 deviations/fix-progress pairs. Initial NOT RUN
  entries are retained; per-check execution rows, original mismatches, retests,
  full-checklist reconciliation, unrun scope and limitations were appended.
- Added scripts/phase2_qa.py to reproduce per-scenario selected regression batches
  and append evidence without replacing old observations. These are PARTIAL
  scenario executions, not ten completed acceptance workflows. Added integrated
  real-session book and wide workflows with numeric and PDF/XLS assertions.
- Batch results: SC01 27 tests OK; SC02 44 run OK with14 opt-in skips;
  SC03 179 OK; SC04 59 OK; SC05 initially18 OK then19 OK after new regression;
  SC06 25 OK (tie characterization is not policy approval); SC07 22 OK;
  SC08 76 OK; SC09 16 OK; SC10 101 OK. Counts include inherited regression classes.
- SC05-D01 confirmed application defect: historical zero-width wide order/blank
  returned200 and overwrote old cost/snapshot with zero-area output. Shared
  calculation_input_errors now diagnoses nonpositive/nonfinite wide order and
  blank dimensions. Both HTTP recalculation paths return422 before writes; reads
  remain200. Focused final22 checks passed in3.252s, including book, positive wide,
  every width/height null/zero/negative diagnostic, F20 and blank calculations.
- SC03-D01: default Playwright cwd still referenced nonexistent ../backend;
  corrected to ../legacy-typo-backend. SC10-D01: older lifecycle test omitted F16
  confirmation handlers and dismissed deletes; added explicit acceptance while
  existing F16 tests retain cancellation controls. First full browser run41 passed,
  one skipped, one stale-test failure; corrected final full run **42 passed,
  one opt-in registration skip in1.4m**, using normal isolated startup/cleanup.
- SC06-D01: exact price date/threshold ties are unspecified in archived/current
  ordering. Exploratory newest-ID expectation lacked an approved source; no
  monetary ordering change made. SQLite observed oldest ID; cross-engine
  deterministic tie winner remains a recorded business decision, not a fixed bug.
- Phase2 disposable Docker payroll concurrency:16/16 InnoDB in33.957s and16/16
  MyISAM in29.130s, guarded temporary typography_runtime_test only; container removed.
- Frontend32/32 and production build passed. Full backend discovery is running;
  final evidence appended below. Generated DB/artifacts/logs are not committed.
- Open scope is itemized in report pairs: full historical MySQL import/reconciliation,
  combined all-feature book/wide/destructive browser fixtures, negative-payment/
  margin/reopening decisions, S02 rollout inventory, S11 TLS, current banking and
  physical-print approval. No acceptance/readiness claim. No VM access, remote
  push, deployment, working-database access or source-dump modification.

### Phase 2 increment final regression

Full backend1265 tests in560.196s, OK333 opt-in skips, warnings as errors. Field-by-field dimension diagnostic regression added after discovery started is covered by final focused22/22. Frontend32/32, build passed, full Chromium42 passed/1 opt-in skip. Exactly20 root reports verified, mirrored in docs/phase2 for Git retention. All scenario outcomes remain PARTIAL/IN PROGRESS; see per-check NOT RUN/BLOCKED rows. This is a committed execution increment, not completion of requested Phase2 acceptance.

## Phase 2 continuation — accounting, payroll and historical dates (2026-11-28)

- Resumed unresolved scenarios07/08/09/10 on backend23020ed/frontend0b60bfe.
  Permanent real-session edge fixtures reproduced two bugs before fixes, recorded
  in their owner report pairs as SC08-D01 and SC09-D01.
- SC08-D01: soft-deleted paid/closed/filed bills remained eligible for draft salary.
  Explicit payroll join now excludes Bill.deleted_at. Deletion releases draft claim,
  keeps order.bill_id, restore requalifies; paid snapshots and exports remain stable.
  New browser workflow verifies row removal/restoration after reload.
- SC09-D01: MySQL zero DATE values returned by PyMySQL as strings crashed bill
  listing/detail/search and payment detail. Reused display-only legacy_date helper
  across accounting readers. Stored dates and unrelated fields are never rewritten.
- New tests characterize partial25.50/exact100/over101/signed adjustment100 with
  manual flags unchanged. Signed amounts match archived controller; refund business
  approval remains separate. NaN/Infinity/precision/range errors422 without writes.
- Owned Docker --finding P2:4/4 InnoDB in6.086s,4/4 MyISAM in5.003s, no skips;
  guard verifies synthetic typography_runtime_test, container removed. SQLite
  accounting module + ordinary accounting13 run OK/one MySQL-only skip; neighboring
  payroll66/66 in53.178s. Final paid XLS content focused3/3 in1.820s.
- Full Chromium43 passed/one opt-in skip in1.5m, frontend32/32 and build passed.
  Full backend discovery running; result appended. Reports07–10 updated; all
  scenarios remain partial, full historical import and prior domain gates open.
- No remote access/push/deployment, working-database use, original-dump change,
  schema conversion, historical rewrite or paid reconciliation.

### Phase2 continuation final results
Full backend1290 run in580.192s, OK339 opt-in skips with warnings as errors. Final Docker4/4 per engine (InnoDB6.110s/MyISAM5.199s) includes final paid-XLS assertion added after discovery began; focused3/3 also passed. Browser43/1 opt-in skip; frontend32/build passed. Both new defects locally verified; reports07–10 appended and archived. No remote changes, working-data access or full Phase2 acceptance claim.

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

## C4-aligned reorganization — 2026-12-01
User PDF analyzed; both repositories grouped by administration/orders/production/accounting plus shared infrastructure. QA under scripts/qa. See docs/architecture.md and docs/structure-validation.md for layout, cleanup and all validation outcomes.

## Final validation — 2026-12-01
Full backend:1361 tests in615.517s, OK365 explicit opt-in skips.
Focused atomicity/linked lifecycle:33 tests OK. Fresh MySQL atomicity20/20
InnoDB;19passed/1 transaction-only skip MyISAM. All expected storage-engine
safety contracts preserved. Browser46passed/1 default opt-in skip; separate
registration1/1 passed. Frontend33/33, production build passed. Historical
full clone11/11 with no skips, source hash unchanged, container removed.
Price-tie1/1 and last-admin2/2 on each engine; completion34 run per engine
OK4 inherited SQLite-only skips. Scenario06 relocated runner26/26 passed.

The two earlier full runs loaded stale calculation mock targets before correction
and reported7 errors each; these were test relocation defects, not accepted
failures. The final complete run above includes corrected targets and the two
new architecture tests. No compatibility wrappers or weakened assertions added.

Generated raw validation logs and disposable clone output removed after results
and credential-free historical evidence were recorded. Working databases, source
dump, legacy PHP, all regression tests and all reusable maintenance tools retained.
Both repositories committed locally on fix only; no push/deployment. Operational
and human acceptance gates from Phase2 remain separate from this layout change.
