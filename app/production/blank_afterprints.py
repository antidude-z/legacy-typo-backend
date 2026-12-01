"""Safe afterprint parameter storage boundary; no PHP objects are decoded."""
import json
from decimal import Decimal

from sqlalchemy import select

from app.infrastructure.models import Afterprint, AfterprintParameter, AfterprintParameterValue, BlankAfterprint
from app.shared.php_serialization import dumps, loads


def decode_parameters(raw):
    if raw in (None, ''):
        return {}
    if not isinstance(raw, str) or len(raw.encode('utf-8')) > 65536:
        raise ValueError('invalid_afterprint_parameters')
    try:
        value = loads(raw, max_bytes=65536) if raw.startswith('a:') else json.loads(raw)
        if isinstance(value, list):
            value = dict(enumerate(value))
        if not isinstance(value, dict):
            value = {'0': value}  # Supported historical numeric scalar.
        result = {}
        for key, scalar in value.items():
            if not isinstance(scalar, (str, int, float, Decimal)) or isinstance(scalar, bool):
                raise ValueError('invalid_afterprint_parameters')
            if not isinstance(scalar, str) and not Decimal(str(scalar)).is_finite():
                raise ValueError('invalid_afterprint_parameters')
            result[str(key)] = str(scalar)
        return result
    except (ValueError, TypeError, UnicodeError, ArithmeticError):
        raise ValueError('invalid_afterprint_parameters') from None


def serialize_afterprint(row):
    result = {'id': row.afterprint_id, 'title': row.afterprint.title if row.afterprint else '',
              'active': row.active}
    try:
        result['parameters'] = decode_parameters(row.parameters)
        result['parameter_order'] = list(result['parameters'])
        result['parameters_error'] = None
    except ValueError:
        result.update(parameters=None, parameter_order=[], parameters_error='undecodable_historical_parameters')
    return result


def normalize_afterprints(db, entries, order_type, blank_id=None):
    if not isinstance(entries, list) or len(entries) > 1000:
        raise ValueError('invalid_afterprints')
    result, seen = [], set()
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError('invalid_afterprint')
        identity = entry.get('id')
        if isinstance(identity, bool) or not str(identity).isdigit():
            raise ValueError('invalid_afterprint')
        identity = int(identity)
        if identity in seen:
            raise ValueError('duplicate_afterprint')
        seen.add(identity)
        existing = db.scalar(select(BlankAfterprint).where(
            BlankAfterprint.blank_id == blank_id, BlankAfterprint.afterprint_id == identity,
            BlankAfterprint.deleted_at.is_(None))) if blank_id else None
        reference = db.get(Afterprint, identity)
        if not existing and (reference is None or reference.deleted_at is not None or
                             not getattr(reference, f'production_{order_type}', False)):
            raise ValueError('invalid_afterprint')
        active = entry.get('active', existing.active if existing else False)
        if not isinstance(active, bool):
            raise ValueError('invalid_afterprint_active')
        parameters = db.scalars(select(AfterprintParameter).where(
            AfterprintParameter.afterprint_id == identity,
            AfterprintParameter.deleted_at.is_(None)).order_by(AfterprintParameter.id)).all()
        definitions = {str(p.id): p for p in parameters}
        try:
            historical = decode_parameters(existing.parameters) if existing else {}
        except ValueError:
            historical = None
        if 'parameters' not in entry and existing:
            # Never erase or reinterpret omitted historical values, even malformed ones.
            stored = existing.parameters
        else:
            supplied = entry.get('parameters', {})
            if not isinstance(supplied, dict) or len(supplied) > 1000:
                raise ValueError('invalid_afterprint_parameters')
            order = entry.get('parameter_order', list(supplied))
            if not isinstance(order, list) or any(not isinstance(k, str) for k in order) or len(set(order)) != len(order) or set(order) != set(supplied):
                raise ValueError('invalid_afterprint_parameter_order')
            values = {}
            for key in order:
                value = supplied[key]
                if isinstance(value, bool) or not isinstance(value, (str, int, float)):
                    raise ValueError('invalid_afterprint_parameter_value')
                if not isinstance(value, str) and not Decimal(str(value)).is_finite():
                    raise ValueError('invalid_afterprint_parameter_value')
                value = str(value)
                if len(value.encode('utf-8')) > 4096:
                    raise ValueError('invalid_afterprint_parameter_value')
                unchanged = historical is not None and historical.get(key) == value
                if key not in definitions and not unchanged:
                    raise ValueError('unknown_afterprint_parameter')
                if key in definitions and definitions[key].parameter_type == 'select' and not unchanged:
                    choices = db.scalars(select(AfterprintParameterValue).where(
                        AfterprintParameterValue.afterprint_parameter_id == int(key),
                        AfterprintParameterValue.deleted_at.is_(None))).all()
                    if value not in {str(v.id) for v in choices}:
                        raise ValueError('invalid_afterprint_parameter_choice')
                values[key] = value
            if historical is None:
                raise ValueError('undecodable_historical_parameters')
            # Existing order is semantic; preserve it even after a browser object reorder.
            if existing:
                values = {**{k: values[k] for k in historical if k in values},
                          **{k: v for k, v in values.items() if k not in historical}}
            if active and (not existing or not existing.active):
                for key, definition in definitions.items():
                    if key not in values:
                        default = definition.value or ''
                        if definition.parameter_type == 'select':
                            choices = db.scalars(select(AfterprintParameterValue).where(
                                AfterprintParameterValue.afterprint_parameter_id == definition.id,
                                AfterprintParameterValue.deleted_at.is_(None)).order_by(
                                    AfterprintParameterValue.weight, AfterprintParameterValue.id)).all()
                            default = str(next((c.id for c in choices if str(c.id) == default), choices[0].id if choices else ''))
                        values[key] = default
            stored = existing.parameters if existing and values == historical and list(values) == list(historical) else dumps(values)
            if stored and len(stored.encode('utf-8')) > 65536:
                raise ValueError('invalid_afterprint_parameters')
        result.append({'id': identity, 'active': active, 'parameters': stored})
    return result