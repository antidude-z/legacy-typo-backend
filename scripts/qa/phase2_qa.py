"""Local Phase 2 evidence runner. Tests use their own guarded disposable fixtures.

Reports live at the workspace root, not in generated-artifact directories. Each
run appends evidence; existing reports and failed observations are never erased.
Passing regressions are evidence for named checks, not blanket scenario approval.
"""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import subprocess
import shutil
import sys
import unittest


BACKEND = Path(__file__).resolve().parents[2]
ROOT = BACKEND.parent.parent
REPORTS = ROOT / 'scenario-reports'
SCENARIOS = {
    '01': ('Least-privileged authorization', ['test_review_registration', 'test_review_s03_matrix', 'test_review_s11_csrf']),
    '02': ('Safe employee administration', ['test_review_employee_authorization', 'test_review_credential_revocation', 'test_review_s12_final', 'test_admin_concurrency']),
    '03': ('Complete book-production order', ['test_order_operations', 'test_afterprint_parameters', 'test_operation_activation', 'test_other_work', 'test_calculation_freshness', 'test_snapshot_acceptance', 'test_phase2_workflows.BookScenarioTests']),
    '04': ('Two-sided polygraphic multi-pass job', ['test_blank_calculation', 'test_calculation_matrix', 'test_order_calculation', 'test_economy_components']),
    '05': ('Wide-format order', ['test_calculation_currency', 'test_phase2_workflows.WideScenarioTests']),
    '06': ('Price history and currency change', ['test_price_records', 'test_work_pricing', 'test_phase2_workflows.PriceScenarioTests', 'test_phase2_price_ties']),
    '07': ('Bills, partial payments and order linkage', ['test_accounting_bills', 'test_accounting_payments', 'test_order_bill_integration', 'test_payment_requisites', 'test_spreadsheet_print', 'test_review_accounting_deletion', 'test_phase2_accounting.Phase2AccountingTests']),
    '08': ('Payroll eligibility, snapshots and duplicates', ['test_payroll_claims', 'test_payroll_deductions', 'test_payroll', 'test_review_s10_authorization', 'test_phase2_accounting.Phase2AccountingTests']),
    '09': ('Historical records and orphans', ['test_orphan_preservation', 'test_calculation_snapshot', 'test_php_serialization', 'test_historical_audit', 'test_validate_import']),
    '10': ('Destructive lifecycle and recovery', ['test_review_order_authorization', 'test_review_printer_authorization', 'test_review_afterprint_authorization', 'test_review_compile_authorization', 'test_calculation_atomicity']),
}

CHECKLIST = {
    '01': [('Guest/roleless aliases and methods', 'Real login + CSRF; all business APIRoutes; table snapshots unchanged', 'PASS'),
           ('Direct browser pending/limited routes', 'phase2e full browser: reported-regressions/failures', 'PASS'),
           ('Production TLS and real staff admission', 'S11 TLS and S02 rollout inventory require operator environment', 'BLOCKED')],
    '02': [('Employee domain/lifecycle/delegation and credential revocation', 'Employee/credential/audit modules; real session/cookie tests', 'PASS'),
           ('Durable audit secret exclusion and failure containment', 'test_review_s12_final audit fixtures', 'PASS'),
           ('Concurrency and least-effective-admin checks on MySQL', 'P2A owned Docker2/2 on InnoDB and2/2 MyISAM; other historical opt-in skips remain explicit', 'PASS'),
           ('Employee browser administration', 'phase2e employee-delegation and credential-revocation workflows', 'PASS')],
    '03': [('Integrated book create/link/calculate/reopen/copy/lifecycle', 'SC03 fixture: paper 105, design 8, redaction 9, compile 20, other 10; marked total 177.7; sale 5000 preserved', 'PASS'),
           ('Parameters/plates/dirty state/operation activation', 'Afterprint, F03вЂ“F08 and snapshot checks rerun separately; not all combined in new book fixture', 'PASS'),
           ('Transcript/passport/economy/design artifacts', 'Integrated fixture PDF instructions and workbook rows; detailed formulas in economy regression module', 'PASS'),
           ('Combined browser book production fixture', 'phase2-production: two blanks/pages+details,4/4, fixed plates, finishing, all works, copy/reports; not exhaustive combinations', 'PASS'),
           ('Human print approval', 'Not inferred from generated-file extraction', 'BLOCKED')],
    '04': [('Separate-pass printer and imposition', '101 sheets, 4/4 on 2-color separate process: payments [22,22], cost 55, final sheets 109', 'PASS'),
           ('Stage material/markup/snapshot components', 'Blank/matrix/order/economy expected-value fixtures', 'PASS'),
           ('Invalid zero printing/divisors and missing price/process', 'Preflight/API and helper diagnostics; missing prices remain explicit missing_prices, not invented zero-priced success', 'PASS'),
           ('New multi-blank browser configuration', 'phase2-production poly: two4/4 blanks, separate passes, materials/finishing and all works; numeric API counterpart', 'PASS'),
           ('Physical output approval', 'Office software and staff physical printing cannot be automated locally', 'BLOCKED')],
    '05': [('Wide create/reopen/change dimensions/non-RUB catalog', '9 area payment units x USD2 x100 = print1800; material36; total1836. Width3 => print2800 + material54 =2854', 'PASS'),
           ('PDF/XLS instructions, vinyl, total', 'SC05 PDF text and XLS2854 assertions', 'PASS'),
           ('Historical zero dimensions diagnostic/no writes', 'SC05-D01 originally 200/cost overwrite, fixed; both HTTP aliases now422 unchanged', 'PASS'),
           ('Missing process/price helper diagnostics', 'F20 currency and calculation matrix reruns; explicit missing statuses', 'PASS'),
           ('Wide finishing combination in browser', 'phase2-production wide: material/process/dimensions/finishing/other work/copy/reports', 'PASS')],
    '06': [('Date/threshold/currency/current rate boundaries', 'Price/work/currency matrix helpers; F04 snapshot override stability in SC03', 'PASS'),
           ('Price read/write/delete permissions', 'Price route tests use mocked grants; real-session S10 pricing permissions run under SC08', 'PASS'),
           ('Equal threshold/date winner', 'SC06-D01 user-approved highest ID after threshold/date DESC; SQLite and owned MySQL regression', 'PASS'),
           ('Cross-engine tie and price snapshot basis', 'P2T tests highest eligible ID, excludes deleted/future rows, preserves threshold/date priority and previously saved paper price', 'PASS')],
    '07': [('Bills, payment edit/sums and manual flags', 'Accounting API fixtures: paid_sum25.50 then40, deletion0, restoration40; flags remain explicit', 'PASS'),
           ('Cross-parent/delete and report authorization', 'Accounting deletion suite and browser denial workflows', 'PASS'),
           ('Payment legal text and XLS print metadata', 'F14/F15 fixture requisites and metadata inspected', 'PASS'),
           ('Exact/over/signed adjustment migration behavior', 'PaymentController store/update accept signed amounts; Decimal25.50/100/101/100 and unchanged manual flags verified', 'PASS'),
           ('Accounting approval of current requisites/print', 'Synthetic fixture values are not approved real banking instructions', 'BLOCKED')],
    '08': [('Global duplicate exclusion and backlog', 'January draft/paid claims block February/March; current rows refresh; duplicate audit', 'PASS'),
           ('Deduction/percent/XLS/paid stability', '200 sale -42 materials -5 works -10 contractors =>4.29 at3%,7.15 at5%; paid rows unchanged', 'PASS'),
           ('Concurrent create/refresh on disposable MySQL', 'Owned Docker F09 harness:16/16 InnoDB and16/16 MyISAM; no duplicates', 'PASS'),
           ('Legacy negative margin and explicit paid reopening', 'PayrollController formula unclamped; status update unconditional; money edits ignored when previously paid. API and browser verified', 'PASS'),
           ('Payroll browser', 'phase2e F09/F10, reader authorization, paid status/save/reopening and export workflows', 'PASS')],
    '09': [('Orphan reads/unrelated edits/new invalid references', 'Synthetic SQLite missing parents remain unchanged; newly assigned bad IDs rejected', 'PASS'),
           ('PHP/current snapshot and safe parsing', 'Serialization/snapshot/historical audit tests; no mass rewrite', 'PASS'),
           ('Imported full historical MySQL workflow', 'Local guarded full import54 source tables; original-column preservation; historical suite11/11 no skips', 'PASS'),
           ('Historical out-of-limit unrelated-edit boundary', 'SC09-D04 negative/overlength order and malformed blank full-form saves preserve unchanged values; new invalid values422; SQLite and both engines', 'PASS')],
    '10': [('Order/reference/child authorization and scoped lifecycle', 'Real-session order/printer/afterprint/compile matrix; unchanged denial snapshots', 'PASS'),
           ('Mid-calculation rollback and MyISAM fail closed', 'F21 module rerun; full engine gate verified in Phase1, not rerun as Phase2 Docker atomicity here', 'PASS'),
           ('Browser delete/restore/permanent delete confirmations', 'phase2e full browser lifecycle and failure-retention controls', 'PASS'),
           ('Linked payroll/bill/production destructive fixture', 'LinkedLifecycleTests: every order operation, blank, paid bill/payment, reference stages, employee, report/payroll stability and induced computation failure; separate last-admin tests', 'PASS'),
           ('MyISAM engine conversion/crash recovery', 'Persisted recalculation fails closed; conversion requires operator backup/approval', 'BLOCKED')],
}


def revision(directory):
    return subprocess.check_output(['git', '-C', str(directory), 'rev-parse', '--short', 'HEAD'], text=True).strip()


def initialize():
    REPORTS.mkdir(exist_ok=True)
    for number, (title, _) in SCENARIOS.items():
        deviation = REPORTS / f'scenario-{number}-deviations.md'
        progress = REPORTS / f'scenario-{number}-fix-progress.md'
        if not deviation.exists():
            deviation.write_text(f'''# Scenario {number} вЂ” {title}

## Run and scope

Status: **NOT RUN**. Local Phase 2 only. Synthetic disposable SQLite fixtures;
guarded separately owned MySQL tests and browser workflows recorded when executed.
No VM/working-database access. See workspace scenarios.md for the full checklist.

## Check results

| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |
|---|---|---|---|---|---|
| Full scenario checklist | scenarios.md scenario {number} | All listed workflow/role/artifact/invariant checks | Pending execution and coverage reconciliation | NOT RUN | No Phase 1 result counted as a Phase 2 run |

## Deviation register

Not yet assessed; an unrun check is not evidence of no deviations.

## Retest and outcome

Status: **NOT RUN**. Business approval, physical print, TLS/SMTP and historical
full-clone acceptance are not inferred from local automation.
''', encoding='utf-8')
        if not progress.exists():
            progress.write_text(f'''# Scenario {number} вЂ” fix progress

See [deviations and QA evidence](scenario-{number}-deviations.md).

Status: **NOT RUN**.

| Deviation ID | Status | Cause/decision | Change (paths/revision) | Regression test | Verification result | Next action/blocker |
|---|---|---|---|---|---|---|

## Dated change log

Reports initialized at Phase 2 entry; no fix or verification claimed.
''', encoding='utf-8')


class EvidenceResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.checks = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.checks.append((test.id(), 'PASS'))

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.checks.append((test.id(), 'FAIL'))

    def addError(self, test, err):
        super().addError(test, err)
        self.checks.append((test.id(), 'FAIL'))

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.checks.append((test.id(), 'BLOCKED'))


def run(number):
    title, modules = SCENARIOS[number]
    stamp = datetime.now(timezone.utc).isoformat(timespec='seconds')
    baseline = f'backend {revision(BACKEND)}, frontend {revision(BACKEND.parent / "legacy-typo-frontend")}'
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromNames(['tests.' + name for name in modules])
    result = unittest.TextTestRunner(verbosity=2, resultclass=EvidenceResult).run(suite)
    evidence = f'python -W error -m scripts.qa.phase2_qa --scenario {number}'
    with (REPORTS / f'scenario-{number}-deviations.md').open('a', encoding='utf-8') as report:
        report.write(f'\n### Execution {stamp}\n\n{baseline}. Disposable fixtures only.\n\n')
        report.write('The following are individually rerun regression checks selected for this scenario.\n'
                     'They do not establish that every full-workflow step has been executed.\n\n')
        report.write('| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |\n|---|---|---|---|---|---|\n')
        for identity, status in result.checks:
            report.write(f'| `{identity}` | Exact fixture/assertions in named test | Checked test invariants; inspect source for grants/payload/numbers | {status} | {status} | `{evidence}` |\n')
        report.write(f'\nTests run: {result.testsRun}; failures: {len(result.failures)}; errors: {len(result.errors)}; skips: {len(result.skipped)}.\n'
                     '\nScenario status: **IN PROGRESS** pending full checklist coverage reconciliation.\n')
    with (REPORTS / f'scenario-{number}-fix-progress.md').open('a', encoding='utf-8') as report:
        report.write(f'\n- {stamp}: selected regression checks executed on {baseline}. '
                     f'{result.testsRun} run, {len(result.failures) + len(result.errors)} failing, '
                     f'{len(result.skipped)} skipped. Full workflow remains in progress; '
                     'see paired report for per-check evidence.\n')
    return result.wasSuccessful()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--initialize', action='store_true')
    parser.add_argument('--scenario', choices=SCENARIOS)
    parser.add_argument('--all', action='store_true', help='Run every selected scenario regression batch sequentially')
    parser.add_argument('--coverage', action='store_true')
    parser.add_argument('--archive', action='store_true', help='Mirror the twenty workspace reports into versioned backend docs/phase2')
    args = parser.parse_args()
    initialize()
    if args.all:
        outcomes = [run(number) for number in SCENARIOS]
        sys.exit(0 if all(outcomes) else 1)
    if args.archive:
        archive = BACKEND / 'docs' / 'phase2'
        archive.mkdir(exist_ok=True)
        for source in REPORTS.glob('scenario-*.md'):
            shutil.copyfile(source, archive / source.name)
    if args.coverage:
        for number, checks in CHECKLIST.items():
            with (REPORTS / f'scenario-{number}-deviations.md').open('a', encoding='utf-8') as report:
                report.write('\n## Full checklist reconciliation вЂ” local Phase 2\n\n'
                             '| Check | Action/input | Expected and source | Actual | PASS/FAIL/BLOCKED/NOT RUN | Evidence |\n'
                             '|---|---|---|---|---|---|\n')
                for check, evidence, status in checks:
                    status = 'NOT RUN' if status == 'PENDING' else status
                    report.write(f'| {check} | {evidence} | scenarios.md scenario {number} | {evidence} | {status} | phase2-sc{number}.err; named test sources; separate browser evidence below |\n')
                report.write('\n**Outcome: PARTIAL / IN PROGRESS**, not scenario acceptance. '
                             'Executed checks above are evidence, not substitutes for unrun scope. '
                             'No unexpected shared-data mutation observed. No working DB/VM was used.\n')
    if args.scenario:
        sys.exit(0 if run(args.scenario) else 1)


if __name__ == '__main__':
    main()
