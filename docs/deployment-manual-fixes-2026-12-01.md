# Manual-report fixes: development deployment, 2026-12-01

Candidate application revisions: backend `c9febd7`, frontend `d9df6ae`.
Target: SSH192.168.0.104:8156; application HTTP192.168.0.104:8080.
Release sources/logs: `/root/releases/manual-20261201/`.

## Safety

Private backups: `/root/backups/manual-20261201/`, owner-only permissions.
Lock-consistent compressed SQL and backend-data archive passed gzip and SHA256
verification. Private container/config metadata is retained; no destructive
restore is claimed. Credentials and resolved config must never enter Git.

Retain Compose project `rework`, directory `/root/rework`, profile `mysql`.
New resolved configuration: backup directory's `deployed-compose.json`.
Rollback: sibling `rollback-compose.json`; retains previous application images.
Use the resolved configuration, not old checkout defaults. Recreate only backend
and frontend, with `--no-deps`; do not recreate MySQL or remove volumes.

## Pre-cutover checks

- Server built both exact bundled application revisions successfully.
- Candidate authenticated disposable MySQL clone: new printer/process/stage
  chain, future-payment422, today's exact12.34 aggregate, authorization inventory,
  orders/bills/staff/payroll reads and two historical PDF passports passed.
- Working orders/bills/payments checksums unchanged. Temporary database and
  database-restricted account removed in finally. No application test writes to
  the working database.
- Local targeted browser rerun:10/10 manual-report and book/poly/wide workflows.
- Prior complete local evidence:1378 backend tests OK365 opt-in skips,
  53 browser passes1 skip,33 frontend unit passes and build success.

## Network and external acceptance

Workstation direct LAN8080 still times out. Server listener is0.0.0.0:8080;
server-local HTTP works. This is not proof of intended-client accessibility;
firewall/routing acceptance remains open. No firewall changes were made.
TLS, real banking/physical print and destructive recovery acceptance remain
separate. Rotate the shared SSH root password and configure key-based access.

## Cutover result

`CUTOVER_VALIDATED_OK`: backend/frontend/MySQL all healthy. Only application
containers recreated; original MySQL container ID and both persistent volume
mounts unchanged. Server-local root/login/orders/reference bookmark/session and
built assets return200; unauthenticated orders/staff/bills/passport return401.
Running images: `manual-backend:c9febd7`, `manual-frontend:d9df6ae`.

Candidate-image full regression:1378 tests in1482.892s,365 opt-in skips,
no assertion failures but2 missing-workspace-file errors. The Compose file was
then mounted read-only and all5 deployment-module tests passed. Original error
log and corrective log retained. This is not reported as a clean single full run.
No schema migration, price/grant change or historical recalculation performed.