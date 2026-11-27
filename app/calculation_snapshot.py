"""Read-only versioned calculation DTO adapters. Never repair stored snapshots."""
from copy import deepcopy
import json

from .payroll_costs import records, stage_materials
from .php_serialization import loads


SCHEMA = 'typography.calculation.v2'
VERSION = 2


def print_iterations(details):
    """Read canonical, PHP numeric-keyed legacy, or early rework print details."""
    if 'print_iterations' in details:
        return list(records(details['print_iterations']))
    printing = details.get('print', {})
    if not isinstance(printing, dict):
        return []
    if 'stages' in printing:
        # Early rework saved only the last run: do not invent missing iterations.
        return [{'index': None, 'details': printing, 'completeness': 'unknown'}]
    return [{'index': key, 'details': value, 'completeness': 'historical'}
            for key, value in printing.items()
            if str(key).isdigit() and isinstance(value, dict)]


def normalize_snapshot(snapshot):
    """Return an additive DTO copy; unknown/legacy fields remain intact.

    Unknown historical dimensions/units remain unknown, never filled from live
    catalog prices or fabricated from the last run. Source version is explicit.
    """
    result = deepcopy(snapshot) if isinstance(snapshot, dict) else {}
    result['source_snapshot_version'] = result.get('_snapshot_version', 0)
    result['snapshot_version'] = VERSION
    for blank in records(result.get('blanks')):
        if not isinstance(blank, dict) or not isinstance(blank.get('details'), dict):
            continue
        details = blank['details']
        details['print_iterations'] = print_iterations(details)
        for iteration in details['print_iterations']:
            if isinstance(iteration, dict) and isinstance(iteration.get('details'), dict):
                iteration['details']['stages'] = list(records(iteration['details'].get('stages')))
        afterprints = []
        for identity, work in (details.get('afterprint', {}).items() if isinstance(details.get('afterprint'), dict)
                               else enumerate(records(details.get('afterprint')))):
            if not isinstance(work, dict):
                continue
            steps = list(records(work.get('steps', work)))
            for step in steps:
                if not isinstance(step, dict):
                    continue
                stage_owner = step.get('details', step)
                if isinstance(stage_owner, dict):
                    stage_owner['stages'] = list(records(stage_owner.get('stages')))
                    for stage in stage_owner['stages']:
                        if isinstance(stage, dict):
                            stage['materials'] = list(records(stage.get('materials')))
            afterprints.append({**work, 'id': work.get('id', identity), 'steps': steps})
        details['afterprint'] = afterprints
    result['work_details'] = {key: list(records(result.get(key)))
                              for key in ('design', 'redaction', 'compile', 'other_works')}
    for row in result['work_details']['compile']:
        if isinstance(row, dict):
            row['stages'] = list(records(row.get('stages')))
    result['missing'] = list(records(result.get('missing')))
    return result


def read_snapshot(raw):
    if not raw or len(raw) > 5_000_000:
        return None
    try:
        value = json.loads(raw) if raw.lstrip().startswith('{') else loads(raw)
        return normalize_snapshot(value) if isinstance(value, dict) else None
    except (ValueError, UnicodeError, ArithmeticError, RecursionError):
        return None


def production_materials(snapshot):
    """Material consumption entries, including order-level compilation once."""
    if not isinstance(snapshot, dict):
        return
    for blank in records(snapshot.get('blanks')):
        if isinstance(blank, dict) and isinstance(blank.get('details'), dict):
            yield from stage_materials(blank['details'].get('afterprint'))
    yield from stage_materials(snapshot.get('compile'))