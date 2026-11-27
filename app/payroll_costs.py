"""Read-only adapters for legacy/current commission deduction snapshots."""
from decimal import Decimal, InvalidOperation


def number(value):
    try:
        result = Decimal(str(value or 0))
        return result if result.is_finite() else Decimal('0')
    except (InvalidOperation, ValueError, TypeError):
        return Decimal('0')


def records(value):
    if isinstance(value, dict):
        return value.values()
    return value if isinstance(value, (list, tuple)) else ()


def stage_materials(value):
    """Traverse only documented wrappers; never sum work/summary costs."""
    if not isinstance(value, dict):
        for child in records(value):
            yield from stage_materials(child)
        return
    if 'stages' in value:
        for stage in records(value['stages']):
            if isinstance(stage, dict):
                for material in records(stage.get('materials')):
                    if isinstance(material, dict):
                        yield material
    elif 'steps' in value:
        yield from stage_materials(value['steps'])
    elif 'details' in value:
        yield from stage_materials(value['details'])
    else:
        # Legacy afterprint: assignment ID -> iteration ID -> stages.
        for child in value.values():
            if isinstance(child, (dict, list, tuple)):
                yield from stage_materials(child)


def normalize_deductions(snapshot):
    """Canonical cost entries, independent of PHP map keys or JSON list indexes."""
    works = [item for key in ('design', 'redaction') for item in records(snapshot.get(key))
             if isinstance(item, dict)]
    materials, contractors = [], []
    for blank in records(snapshot.get('blanks')):
        if not isinstance(blank, dict):
            continue
        details = blank.get('details', {})
        if not isinstance(details, dict):
            continue
        if isinstance(details.get('paper'), dict):
            materials.append(details['paper'])
        if isinstance(details.get('imagesetter'), dict):
            contractors.append(details['imagesetter'])
        materials.extend(stage_materials(details.get('afterprint')))
    # Compilation belongs to the order, not each blank; never multiply by blank count.
    materials.extend(stage_materials(snapshot.get('compile')))
    return {'materials': materials, 'works': works, 'contractors': contractors}


def deduction_totals(snapshot):
    entries = normalize_deductions(snapshot)
    return tuple(sum((number(item.get('cost')) for item in entries[key]), Decimal('0'))
                 for key in ('materials', 'works', 'contractors'))


def commission(total, materials, works, contractors, percent):
    return (number(total) - number(materials) - number(works) - number(contractors)) * number(percent) / 100