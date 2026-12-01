# Commands

Run Python commands from the backend repository root with `uv run python -m ...`.

| Purpose | Command |
|---|---|
| Schema status / upgrade | `app.infrastructure.migrate status` / `app.infrastructure.migrate upgrade` |
| Historical import | `app.infrastructure.import_dump --help` |
| Verify historical import | `app.infrastructure.validate_import --help` |
| Account admission audit | `app.administration.audit_pending_accounts --help` |
| Assign a role (operator-only) | `app.administration.assign_role --help` |
| Payroll claims audit | `app.accounting.audit_payroll_claims --help` |
| Security audit tooling | `app.administration.security_audit --help` |
| Scenario regression batches | `scripts.qa.phase2_qa --help` |
| Fresh local historical MySQL clone | `scripts.qa.mysql_local_fullclone_qa --help` |
| Fresh MySQL domain regressions | `scripts.qa.s04_mysql_qa --help` |
| Isolated browser fixture | `scripts.qa.browser_fixture --help` |
| Managed local browser QA | `scripts.qa.browser_local_qa --help` |

`assign-role.sh` is the Docker-host wrapper for the role-assignment CLI, not a
web endpoint. All QA implementation scripts are grouped in `qa/`; local Docker
and isolated-VM tools are both retained because they target different environments.
Review database guards, environment variables and confirmations before executing
tools. Help output is not authorization to point reset/import tools at production.

There are no old-path wrapper modules. Update local task configurations from
`scripts.<name>` to `scripts.qa.<name>` and from flat `app.<name>` to the feature
packages documented in `../docs/architecture.md`.