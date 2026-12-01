# Development deployment — 2026-12-01

Target SSH: 192.168.0.104:8156. Application: http://192.168.0.104:8080.
Deployed backend c231ae9 and frontend 65faf3c from exact local Git bundles,
before remote publication. Images: c4-candidate-backend:c231ae9 and
c4-candidate-frontend:65faf3c. No secrets are included in this report.

## Safety and rollback

Existing Compose project rework, database typography_restored, MySQL volume
rework_mysql_data and backend volume rework_backend_data were preserved.
The MySQL container ID remained unchanged. Only backend/frontend were recreated.
The existing development HTTP cookie mode, APP_URL and authentication-abuse
settings were retained; this is not a production TLS acceptance claim.

Private backups on server: /root/backups/c4-20261201/.
Includes lock-consistent compressed SQL, hash, backend-data archive and original
private container/configuration metadata. gzip integrity verified; no destructive
restore was performed. Previous images remain available.

Resolved deployment configuration (contains secrets, mode0600):
/root/backups/c4-20261201/deployed-compose.json.
Use this file, project rework, project directory /root/rework and profile mysql
for subsequent restarts. Do not run an old checkout's default Compose command:
it can select stale images. Rollback application configuration is alongside it as
rollback-compose.json; data restore requires a separate controlled decision.
Release source and validation logs: /root/releases/c4-20261201/.

## Validation

- Both images built successfully on the server.
- Isolated Compose QA passed fresh build/healthy startup, SPA/API proxy checks,
  MySQL restart persistence, container recreation persistence and backend restart
  recovery; its containers/volumes were removed by the owned QA runner.
- Server regression ran1359 tests,365 opt-in skips, with8 environment errors:
  repository-layout tests lacked scripts/deploy/sibling frontend in runtime image.
  No application assertion failures. All affected modules rerun with correct
  read-only workspace mounts:10 tests OK in2.030s. Initial log retained, not hidden.
- Restricted clone of the current development database: authenticated API reads
  for orders, bills, employee/printer catalogs, payroll form, two historical order
  and bill details and two passport PDFs returned200. Initial probe used unsupported
  payroll list URL405 and an order without snapshot422; corrected form endpoint
  and orders with saved calculations passed. No QA user created in working DB.
- After cutover backend/frontend/MySQL healthy; loopback HTTP /, /auth/login,
  /orders, /api/session and built JS returned200. Guest business/report requests
  returned401. Persistent volume identities and original MySQL container verified.
- Direct workstation HTTP to LAN8080 timed out. SSH8156 and server-local8080 work;
  LAN client access/firewall remains an explicit environment limitation.

Local prior complete validation:1361 tests OK365 opt-in skips, frontend33/33,
browser46passed/1 opt-in skip plus registration1/1, historical MySQL11/11.
No mutating regression suite was pointed at the working database.
