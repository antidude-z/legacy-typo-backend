# Review of supplied manual reports — 2026-12-01

Source: all six Markdown files in workspace `test_results/`, read in full.
Original observations are retained unchanged. These describe older builds; an
unrun scenario is not a defect and missing production prerequisites are not PASS.
This pass is local only: no VM changes, pushes, source-dump or legacy edits.

## Disposition register

| Report / findings | Current disposition and evidence |
|---|---|
| ACC-C02, C102, K02 | Already implemented: roleless pending staff and server-side business admission; explicit empty role. `test_review_staff_admission`, employee authorization and browser reported-regressions/delegation suites. |
| ACC-C05 | Already fixed shared credential/security-stamp revocation; remembered browser regression `credential-revocation.spec.js`. |
| ACC-C15 / table typo C015 | Already fixed serialized last-admin/self-disable and matrix invariants; employee authorization suites. |
| ACC-K06 | Recovery implemented and locally tested with protected outbox. Real SMTP is intentionally disabled until configured; not a reason to fake delivery. |
| ACC-K12 | Payroll/report screens and read/export revocation implemented; payroll/report authorization browser suites. |
| ACC-B13 | Added autocomplete=off to order creation, parent/blank/operation forms. Session filters are server-session scoped. Browsers may ignore autofill hints; shared-profile browser policy remains operational. |
| ORD-K03 / C03 | Dimension persistence/area derivation already fixed. This pass labels metres and makes wide format derived/read-only. The ORD-C01 sample explicitly labelled illustrative is not a separate observed bug. |
| ORD-K11 | Copy/child actions and dirty-parent preservation already implemented; F03/F06/F08 browser regressions. |
| ORD-K13 | Bill creation already implemented, still permission-scoped; accounting workflows. |
| CAL-B003/B005 | Native selects do not install a scroll-lock overlay. Fixed paper-change synchronization and stale-format lookup; selection is retained first time. Native dropdown behavior belongs to browser, not a custom modal. |
| CAL-B007/B009/B016 | Separate printer/process/paper/cutting labels; explicit no-cutting1 choice, no empty selectable cutting. |
| CAL-B014 | Component names translated to Russian. |
| CAL-K002/K003/K005/K012 | Existing positive imposition controls, detail counts and explicit per-blank price override/catalog snapshot support F03/F04. Zero is valid for the inactive divisor; forcing both divisors positive would break legacy semantics. |
| CAL-B019/B020/B025 | Clear self-turn description; removed duplicate plates field, retained fixed-plate override and recalculation. |
| CAL-B021/B022/B024/C001 | Process stages, waste and prices are production-reference configuration, not arbitrary order-side prices. Use references/printers → process → stages → price history. Colors with no printer remain supported for unprinted work. No invented validation policy. |
| CAL-K007/K011, REF-K02/K05 | Existing F03/F04/F16/F18 input/reference diagnostics, production material checks and retained forms. Wide controls now omit sheet-paper/cutting selectors. A finishing material cannot silently substitute for a print material. |
| CAL-C002, REF-K01/K04 | Finishing supported: references/afterprints → stages → materials (consumption), parameters; order blank has finishing/postprint controls. Added explicit heading for discoverability. Fractional consumption and parameter round trips covered by F05/F11/F13 and Phase2 production suites. |
| CAL-K008/K009 | Redaction choices require configured active references; work prices belong to price history. Design/redaction quantities and calculations already implemented. |
| CAL-B026/B030/C003 zero price | F04 distinguishes missing price from an explicit free price; catalog snapshot/override regression. Missing imported tariffs must be configured, not invented. Deterministic Phase2 fixtures assert actual quantities and monetary totals. |
| CAL-B027/K010/B028 work list, BIL-B02 | Bespoke work already implemented F08 (no giant catalog required). This pass makes design/redaction, compilation and bespoke-work tabs genuinely distinct. |
| CAL-B028 units/B029/C003 paper | Metres from legacy wide forms; derived format; sheet-paper controls absent for wide blanks. Wide-material calculations already covered. |
| CAL-B031/B032 | Details default1/pages0 is valid details mode; choose-pages sets pages1/details0. Cutting divides source sheet consumption, imposition divides product layout: distinct legacy concepts, now cutting label clarified. |
| REF-C01 | Paper-type/format reference bookmarks render the same dictionary as options, rather than placeholder. |
| REF-B01/B02/B03 | New dictionary/paper/printer/process/stage forms no longer call mutating draft endpoints on opening. Validated save endpoints persist only on Save. Old draft API retained for compatibility, not used by new UI. No old drafts automatically deleted. |
| REF-C02 | Paper selection synchronizes type/format; type options constrained by selected format. Changing type explicitly clears incompatible paper and stale price. |
| REF-C03 | F11/F13 snapshot passports already contain stored sheet/cutting dimensions; no guessed historical values. |
| REF-K03 | Controlled Phase2 calculation fixtures cover waste, grouping, tier/effective date, currency and missing-vs-zero prices. Unspecified historical machine configuration cannot establish expected11/13 totals. Exact price ties already use user-approved highest-ID rule. |
| BIL-B01 | Filter open state is independent/bound; editing/apply/reset cannot collapse it. |
| BIL-B03 | Current layout already uses form-group/row wrappers for format. |
| BIL-K01 | Negotiated order sale total already implemented separately from cost. |
| BIL-C01/C05/C03 | Lifecycle and order-edit grants deliberately remain separate; authorized bill/payment restore and order linkage implemented. Do not expand imported accountant grants based on role title. Use an explicitly authorized operator for these scenarios. |
| BIL-C02 | New explicit future-date rejection on both create and update; validation before mutation, unchanged row count/paid total regression. Today remains accepted. PHP allowed future dates; this is the user-requested reported correction, not inferred legacy policy. |
| BIL-C04 | Payer options now include stable ID alongside title to distinguish namesakes. |
| BIL-K02 | Legacy permits overpayment/negative refund entries; existing Phase2 accounting regression tests110 then-10. No arbitrary cap introduced. |
| DOC-K01 (all linked scenarios) | Bodyless recalculation route and full-form historical preservation already fixed F01/Phase2. F11–F15 provide snapshots, PDF/XLS contents, markup, units and print metadata; DOC15 historical reads are nonmutating. MyISAM persistence is safely rejected, not bypassed; engine conversion requires approved backup/recovery operation. |

## Remaining external acceptance

Real SMTP configuration, production staff/grant approvals, TLS, actual banking
details and physical print/office-software approval remain external prerequisites.
The supplied reports often use production references instead of the stated
synthetic rates; expected monetary values require the controlled fixture inputs.
No business policy, catalog prices, historical snapshots or role grants are
silently repaired to force a green manual result.

## Final validation

- Full backend: **1378 tests in635.856s, OK,365 explicit opt-in skips**.
- Additional final API/creation/permission-audit rerun: **27 tests OK**; includes
  reader-denied writes and unchanged counts for all new creation endpoints.
- Full final Chromium suite: **53 passed,1 opt-in skip in1.5m**. Includes7 new
  manual-report regressions and existing book/poly/wide calculation/report flows.
- Frontend unit tests: **33 passed**; production build and Git diff checks pass.
- Earlier in-progress runs failed on stale translated-label expectations, missing
  fixture setup/CSRF, cancellation's legitimate return to parent and the real
  string/numeric select-ID mismatch. These were corrected and rerun; only the
  complete final results above are counted as acceptance evidence.
- New endpoints were explicitly added to both reviewed route inventories without
  removing exact-route assertions or permission checks. No grants were changed.
- No Docker/database-engine qualification was rerun in this pass; SQLite and
  local browser fixtures were used. Existing MySQL evidence is not a new result.