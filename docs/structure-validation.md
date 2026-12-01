# C4 structure reorganization — 2026-12-01

Input: user-supplied three-page `C4_Legacy.pdf` (context, containers, components).
Implementation mapping and developer commands: [architecture.md](architecture.md)
and [scripts/README.md](../scripts/README.md).

## Scope

- Moved backend modules into administration, orders, production, accounting,
  shared and infrastructure packages; kept `app.main:app` stable.
- Grouped Python QA runners under `scripts/qa/`; updated import paths, CLI
  invocations, repository-root resolution and Playwright fixture startup.
- Moved frontend screens/helpers under the matching domain directories and
  updated route composition, component imports and file-based unit tests.
- Moved report fonts with their renderer and reviewed-route JSON with the audit
  module. Updated handler module identities in both route inventories without
  changing HTTP method/path or policy coverage.
- Added structure/entrypoint/asset regression tests. No schema migration, business
  policy change, new framework or microservice split was introduced.

## Cleanup

Removed 124 root-level generated entries: previous `phase2*` console logs and
disposable full-clone result directories plus `.mypy_cache/`. Preserved original
failures and retests already recorded in the twenty scenario archives and the
credential-free historical evidence. Raw local log paths in historical entries
are now historical references, not promises that the raw log is retained.

Removed the one-shot relocation/repair scripts after their work completed.
Generated Vite output, Playwright result folders and Python bytecode caches are
removed after final validation. Reusable QA/VM/operator scripts are retained:
they are referenced, tested tools, not abandoned one-off scripts. The original
SQL dump, legacy PHP, working databases, dependencies, lockfiles, tests,
migrations and protected financial snapshots are not cleanup targets.

## Validation and corrections

- Frontend: 33/33 unit tests; production build passed.
- Browser: 46 passed / 1 opt-in skip; registration opt-in separately 1/1 passed.
- Historical full import: 11/11 passed, no skips, source dump unchanged, owned
  container removed. Current credential-free JSON evidence is committed.
- Price ties: 1/1 on InnoDB and 1/1 MyISAM, no skips.
- Last-admin concurrency: 2/2 on each engine, no skips.
- Completion checks: 34 run per engine, OK with 4 explicit inherited SQLite
  zero-date skips; the MySQL-specific cases executed on both engines.
- Relocated permission-audit and route-matrix checks: 21/21 passed.
- Structure/entrypoints/assets: 2/2 passed; focused deployment, harness and audit
  controls passed 17/17.
- Scenario 06 through the relocated runner: 26/26 passed.

Initial full validation exposed old mock target strings for calculation atomicity
and old Python module identities in route inventories. Both were corrected at
the source/test boundary, without adding stale-path wrappers or weakening policy
assertions. Final full-backend and atomicity outcomes are appended below once
complete. No remote changes or production deployment are part of this work.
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
