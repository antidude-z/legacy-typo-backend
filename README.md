# Typography backend

## Project structure

See [C4-aligned architecture](docs/architecture.md) for the mapping from the user's
service-design PDF to `app/administration/`, `app/orders/`, `app/production/`,
`app/accounting/`, `app/shared/`, and `app/infrastructure/`.
The stable HTTP entry point remains `app.main:app`. QA commands now live under
`scripts.qa`, for example `uv run python -m scripts.qa.phase2_qa --scenario 06`.
Use these package paths instead of the flat paths in older historical run logs.

## Staff admission and registration

Public registration is disabled by default on both aliases. Only set
`PUBLIC_REGISTRATION_ENABLED=true` if pending self-registration is required.
Such accounts receive no role or business access. Provision staff through the
authorized employee editor or assign an existing role through the operator CLI.
Business endpoints require an active, non-fired account with an existing role
containing permissions; individual endpoint permissions still apply separately.
Roleless and empty-permission accounts retain login, logout and password recovery.
Review unassigned accounts without changing them using
`uv run python -m app.administration.audit_pending_accounts`. Output contains IDs and state,
not credentials. No account is deleted automatically; registration age cannot
be inferred because the mapped user schema has no creation timestamp.

## Final regression commands

From `backend/` run `uv sync --frozen`, then
`uv run python -W error -m unittest discover -s tests -q`.
The local suite deliberately skips opt-in MySQL tests when no test URL is set.
From `frontend/` run `npm ci`, `npx playwright install chromium`, `npm test`,
`npm run build`, and `npm run test:e2e -- --reporter=line`.

For the actual MySQL suite, from the VM Compose directory build a fresh locked
image and pass its name explicitly, so QA does not inherit stale dependencies:

```sh
docker build -t rework-finalqa backend
QA_BASE_IMAGE=rework-finalqa python3 backend/scripts/mysql_fullclone_qa.py \
  --dump /root/legacy/dump_full.sql \
  --confirm RESET-typography_fullclone_test
```

This destroys/reset only the named QA clone. Do not run concurrent clone QA
jobs. Inspect `qa-results/tests.json`, `access-boundary.json`, and
`working-integrity.json`; successful tests alone do not establish business or
visual acceptance. Test setup creates temporary accounts and fixtures only in
the clone. Running checkout tests/builds does not deploy working containers.

Remaining acceptance limits: sampled Chromium coverage; no physical printing,
business approval of totals, real SMTP delivery, or organizational TLS approval.
Use the manual acceptance list in `../MIGRATION.md`. No PHP runtime is used.

## Runtime regression check

### Calculation currency contract

Effective price selection uses quantity threshold descending, effective date
descending, then **price-row ID descending**. The final key is the user-approved
2026-11-30 rule for exact ties (SC06-D01), not a rule inferred from PHP. Deleted,
future-dated, and above-quantity rows are excluded before ordering. This applies
to live price resolution only: catalog changes never refresh a previously saved
blank paper/material price or rewrite historical snapshots automatically.

Persisted order and blank calculations are **RUB-only**. The `currency` argument
on `calculate_order` and `calculate_blank` is retained for caller compatibility,
but any value other than `RUB` raises `ValueError` before calculation or writes.
HTTP recalculation already explicitly uses RUB. Stored `paper_price` snapshots
(including manual overrides), negotiated order totals and persisted costs have
no currency discriminator and are interpreted as RUB; recalculation never refreshes
the stored unit price from the catalog. Reports/payroll consume these RUB values.

Read-only component price helpers, including `calculate_wide_printer`, may resolve
prices into a requested target currency. Like the archived `Price::inCurrency`,
they use the current exchange rate, not the historical price date's rate. Their
alternate-currency outputs must not be mixed with RUB snapshots or persisted as
order/blank costs. Multi-currency persisted calculations require a separate
storage/report contract; they are not an advertised capability of this migration.

`uv run python -W error -m unittest discover -s tests -q` runs the backend suite
with warnings treated as errors. The frozen lock includes Python 3.14-compatible
FastAPI/Starlette, SQLAlchemy and Uvicorn; TestClient uses `httpx2`. SQL DATETIME
values remain naive UTC through `app.shared.clock.utc_now`, not local time. CLI audit
and import engines are explicitly disposed. `requirements.txt` is a generated
runtime-only export; Docker continues to install the frozen `uv.lock`.

### Calculation persistence and storage engines

`calculate_order` computes all components and serializes the complete snapshot
before assigning any blank costs. A single service-level commit persists all
blank costs and the order snapshot; calculation, serialization or flush failures
roll back that transaction. `calculate_blank` commits only its standalone result,
never when called by whole-order calculation. Both services accept `persist=False`
for a read-only preview (no assignments, flush or commit). Persisted calls own
their session transaction: invoke them after saving inputs, not alongside unrelated
pending edits. This does not make the frontend save/recalculate two-request
sequence transactional or serialize concurrent catalog/input edits.

Persistence requires SQLite or **InnoDB** for the affected `orders`/`blanks`
tables. Imported MyISAM or mixed-engine calculation storage is explicitly rejected
with `transactional_calculation_storage_required` (HTTP 422), before calculated
values are assigned. MyISAM cannot roll back a partial multi-table write or crash;
one SQLAlchemy commit does not change that. Read-only previews and existing stored
snapshots remain available. No automatic engine conversion or historical rewrite
is performed: inventory, backup, approve and migrate affected tables separately
before enabling persisted recalculation on an older MyISAM deployment. Direct
DBA writes/DDL and crash recovery remain operational responsibilities.

Run `python -m scripts.qa.s04_mysql_qa --finding F21` for guarded disposable Docker
InnoDB/MyISAM regression checks; never point mutation tests at a working database.

## Production security

Set `APP_ENV=production`, a random `SESSION_SECRET` (32+ characters),
`APP_URL=https://YOUR_HOST`, and `SESSION_SECURE=true`. Startup rejects unsafe
production settings. Serve only through HTTPS with a private/loopback frontend
bind and no public MySQL/backend ports. Keep `.env` mode 0600 and rotate temporary
VM/root credentials. Never commit dumps, mail outboxes, credentials or backups.

Production requires a session-bound CSRF token/header for every unsafe request,
including login/reset forms; `/api/csrf-token` initializes it. Non-browser callers
must obtain a session/token too: no cookie-absence bypass applies in production.
Diagnostics require the permission-administration gate; `/health` remains public.
Login throttles are atomic across workers sharing `/app/data/login-limits.db`.
This is a single-host volume solution, not a multi-host/network-filesystem store.

SMTP uses verified STARTTLS; set `RESET_MAIL_MODE=smtp`, `MAIL_HOST`, `MAIL_PORT`,
`MAIL_FROM` and credentials. Otherwise explicitly leave resets disabled.
Never trust arbitrary forwarded headers: no wildcard `FORWARDED_ALLOW_IPS`.
Current Nginx overwrites forwarded headers; an outer TLS terminator must be
configured with explicit trusted hops before relying on client IP/scheme.
Throttling may conservatively group users behind Nginx until trusted real-IP
forwarding is configured. End-to-end HTTPS/SMTP delivery remains operator QA.

## MySQL migration and recovery runbook

### Local disposable historical qualification (no VM required)

From the actual backend repository (`rework/legacy-typo-backend`):

```powershell
.\.venv\Scripts\python.exe -W error -m scripts.qa.mysql_local_fullclone_qa `
  --dump ..\dump_full.sql --confirm RESET-typography_fullclone_test `
  --output ..\..\qa-local-fullclone-results
```

Requires local Docker with the `mysql:8.0` image and enough memory for a tmpfs
database. The output directory must not already exist. The harness creates its
own container, publishes MySQL on a random loopback-only port, and imports the
read-only dump using database-restricted credentials. It never discovers Compose
services or connects to the VM/working database. It removes its container in
`finally` and compares source SHA-256 before/after. After abrupt termination,
inspect containers named `typography-local-fullclone-*` before retrying.

`imported.json` and `upgraded.json` contain counts and all-original-column row
digests for every source table (not source/customer/credential data). Numeric
representations are normalized only in the digest query to permit lossless type
widening; zero dates, NULL, snapshots and source text remain distinct. The harness
checks recorded source counts, first/repeated compatibility upgrades, and repeated
bootstrap preservation of accounts, exact role grants, prices, orders, money and
payroll snapshots. Catalog additions are not mistaken for unchanged whole-database
state. `summary.json`, `tests.json`, and `tests.log` retain outcomes.

Historical MyISAM storage remains MyISAM: HTTP persisted recalculation must return
422 without changing previous costs/snapshots. This qualifies safe rejection and
sampled historical reads/documents, **not** approval to enable MyISAM persisted
calculations, monetary parity for every historical record, or production cutover.

See [docs/mysql-runbook.md](docs/mysql-runbook.md) for the consolidated import,
upgrade, seeding, validation, clone backup/restore, and operator-controlled rollback
sequence. Clone recovery tooling refuses working-database credentials and targets.

## Schema drift checks

Run `uv run python -m app.infrastructure.schema_audit --output data/schema-drift.json` for a
read-only model/database inventory of types, decimal precision, nullability,
defaults, indexes, uniqueness, and foreign keys. Client-side defaults are listed
separately from database defaults; differences are not automatically repaired.
From the VM Compose directory, `python3 backend/scripts/mysql_schema_qa.py`
checks tracked upgrades and their repeat execution using a clone-only account.
Results are in `qa-results/schema-drift.json`; working-table checksum checks are
in `qa-results/schema-working-integrity.json`.

Migration `2026-11-19-06` preserves decimal work quantities in existing SQLite
tables and permits non-order history rows without an order ID. SQLite rebuilds
retain extra columns, indexes, and triggers and refuse incoming foreign keys;
back up custom deployments before upgrading. MySQL upgrades widen markup-type
storage, temporarily relaxing legacy zero-date checks only for the DDL session.

Synchronize deployments through GitHub: push backend `fix/mysql-runtime` and
frontend `main`, then pull the matching branches with `git pull --ff-only` on
the VM. Preserve local VM edits before pulling. Updating a checkout does not
rebuild running containers or apply upgrades to the working database.

## MySQL runtime regression checks

The image installs the frozen `uv.lock`, including PyMySQL RSA authentication
support. Migration `2026-11-19-01` adds deployed-schema compatibility columns
and maps order history identifiers; it temporarily relaxes zero-date validation
only for its own DDL connection and restores the original SQL mode afterward.

Set `MYSQL_TEST_URL` to a dedicated database named `typography_runtime_test`
or `typography_imported_test`,
then run `uv run python -m unittest tests.test_mysql_runtime -v`. The test
creates fixtures and leaves them in that test database for inspection. Never
use a business database. Without this variable the MySQL integration test skips.

For the existing full clone, set `MYSQL_TEST_URL` to the dedicated
`typography_fullclone_test` database and run `uv run python -m app.infrastructure.run_mysql_tests`.
The runner checks the target name and configured `DATABASE_URL`, reports test
results without printing credentials, and refuses skipped tests. It mutates the
clone and does not create or reset it. Use separate test credentials restricted
to that database; hostname aliases cannot be reliably detected by the guard.

### Repeatable full-data QA on the Docker VM

From the Compose directory (`/root/rework` on the validation VM):

```sh
python3 backend/scripts/mysql_fullclone_qa.py \
  --dump /root/legacy/dump_full.sql \
  --confirm RESET-typography_fullclone_test
```

This uses the existing `rework-backend` image and running `backend`/`mysql`
services. It builds a separate QA image, creates a temporary clone-only MySQL
account, resets **only** `typography_fullclone_test`, imports the read-only dump,
and executes the integration suite (including compatibility migrations).
The application services are not rebuilt or restarted. Expect several minutes
and sufficient disk for another database copy. The VM's working database is
`typography_restored`; do not repurpose the hard-coded test database for business.

Logs and JSON diagnostics are in `qa-results/`: `reset.log`, `reset.json`,
`tests.log`, `tests.json`, and `working-integrity.json`. Credentials are temporary,
mode 0600, and removed with the test account in `finally`. A directory lock
prevents concurrent runs. After abrupt process termination, inspect for surviving
QA containers/accounts before removing `qa-fullclone.lock` and retrying.

Both commands reject global/cross-database grants. The workflow also proves
working-database access is denied and compares working orders/bills/payments
checksums before and after. Concurrent business edits can change checksums and
fail this check; schedule a quiet validation window. Checksums cover these three
tables only; restricted database grants provide the mutation boundary.

Standalone reset is available via `python -m app.infrastructure.mysql_clone_reset DUMP
--confirm RESET-typography_fullclone_test --report reset.json`, with
`MYSQL_TEST_DEFAULTS_FILE` pointing to a protected MySQL client option file.
Dump SQL is executed only by this opt-in command using clone-restricted grants;
the reset is destructive/nontransactional and may leave a partial clone on error.
Never use production credentials. The QA-only client disables TLS inside the
isolated Docker network; this is not an external MySQL connection configuration.

The imported-schema test uses a schema-only copy of the historical database,
not a full historical-data clone. MySQL compatibility upgrades permit NULL in
columns declared optional by the ORM and in obsolete polymorphic action fields;
existing values are retained. Back up MySQL before applying these DDL changes,
which are not transactional on legacy MyISAM tables.


FastAPI/SQLAlchemy backend for the migrated typography application. SQLite is
the local default; production deployment should use MySQL populated from the
preserved legacy dump.

## Requirements

- Python 3.14 and `uv`.
- Node 26 for the frontend.
- Docker Engine and Compose for container deployment.

## Local development

```powershell
cd rework\backend
uv sync
uv run python -m app.infrastructure.migrate upgrade
uv run python -m app.infrastructure.bootstrap
uv run uvicorn app.main:app --reload
```

The default database is `data/typography.db`. Set `DATABASE_URL` to use another
database. Never use the working SQLite file as an importer target.

## Production MySQL migration

`rework/dump_full.sql` is the legacy source dump. The safe `app.infrastructure.import_dump`
converter is for disposable SQLite analysis only; it never executes SQL and is
not the production MySQL import procedure.

1. Back up the target MySQL server and create a disposable import database.
2. Confirm MySQL version, charset, timezone, credentials, and empty target.
3. Import `dump_full.sql` with the approved MySQL client/server procedure.
4. Exclude Laravel bookkeeping decisions from application data migration.
5. Review row counts, orphan relationships, dates, decimals, soft deletes, and
   serialized calculation fields using the reconciliation/audit tools.
6. Point the backend at the validated database:

```text
DATABASE_URL=mysql+pymysql://typography:password@mysql:3306/typography
```

7. Apply tracked upgrades and idempotent catalog initialization:

```powershell
uv run python -m app.infrastructure.migrate upgrade
uv run python -m app.infrastructure.bootstrap
uv run python -m app.infrastructure.diagnostics --output data/diagnostics.json
```

8. Run the backend/frontend suites and complete the browser, report-output,
   backup/rollback, and cutover checks in `rework/MIGRATION.md`.

The application never imports or overwrites historical data at startup.

## Controlled dump analysis

```powershell
uv run python -m app.infrastructure.schema_inventory ..\dump_full.sql --output docs\schema-inventory.json
uv run python -m app.infrastructure.reconcile_dump ..\dump_full.sql --output docs\dump-reconciliation.json
uv run python -m app.infrastructure.import_dump ..\dump_full.sql --target ..\data\dump-test.db --dry-run --limit 100
uv run python -m app.infrastructure.validate_import ..\data\dump-test.db --output docs\import-validation.json
uv run python -m app.infrastructure.historical_audit ..\data\dump-test.db --output docs\historical-audit.json
```

These tools use disposable SQLite files and are not a production import path.

## Docker deployment

From `rework`:

```powershell
docker compose config --quiet
docker compose up --build
```

The default stack uses persistent SQLite and serves the frontend on port 8080;
the backend is on port 8000. To run the MySQL profile:

```powershell
docker compose --profile mysql up --build
```

Set `DATABASE_URL` and MySQL credentials through the deployment environment.
Never commit secrets. Validate health, persistence, restart, proxying, and
rollback before production cutover.

## Validation

```powershell
uv run python -m unittest discover -s tests -q
cd ..\frontend
npm install
npm test
npm run build
```

The backend and frontend are separate Git repositories. The full migration and
retirement checklist is `rework/MIGRATION.md`.