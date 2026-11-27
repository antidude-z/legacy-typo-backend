"""Snapshot-only economy rows. Legacy report coefficients ignore active flags."""
from decimal import Decimal

from .calculation_snapshot import normalize_snapshot, print_iterations, production_materials
from .payroll_costs import number, records


LABELS = {'paper': 'Бумага / основной материал', 'imagesetter': 'Фотовывод',
          'print': 'Печать', 'afterprint': 'Постпечать', 'design': 'Дизайн/препресс',
          'redaction': 'Редактура', 'compile': 'Сборка', 'other_works': 'Прочие работы'}


def mapping(value):
    return value if isinstance(value, dict) else {}


def economy_rows(snapshot):
    details = normalize_snapshot(snapshot)
    markups = mapping(details.get('markups'))
    rows, diagnostics = [], []

    def add(key, title, quantity, unit, cost):
        markup = mapping(markups.get(key))
        percent = number(markup.get('markup'))
        base = number(cost)
        rows.append([LABELS[key], title, quantity, unit, base, percent,
                     'нет' if markup.get('active') in (False, 0, '0') else ('да' if markup.get('active') else 'неизвестно'),
                     base * (1 + percent / 100)])

    for blank in records(details.get('blanks')):
        if not isinstance(blank, dict):
            continue
        info = mapping(blank.get('details'))
        components = mapping(info.get('components'))
        title = str(info.get('title', ''))
        for key in ('paper', 'imagesetter'):
            part = mapping(info.get(key))
            if 'cost' in part or key in components:
                add(key, title + ' / ' + str(part.get('title', LABELS[key])),
                    part.get('material_count', part.get('paper_list_count', part.get('plates', ''))),
                    part.get('measure', ''), part.get('cost', components.get(key)))
        printing = mapping(info.get('print'))
        iterations = print_iterations(info)
        stages = [(iteration, stage) for iteration in iterations if isinstance(iteration, dict)
                  for stage in records(mapping(iteration.get('details')).get('stages')) if isinstance(stage, dict)]
        if 'print' in components:
            print_cost = number(components['print'])
        elif 'cost' in printing:
            print_cost = number(printing['cost'])
        else:
            print_cost = sum((number(stage.get('cost')) for _, stage in stages), Decimal(0))
        stage_total = sum((number(stage.get('cost')) for _, stage in stages), Decimal(0))
        if stages and stage_total == print_cost:
            for iteration, stage in stages:
                add('print', f"{title} / проход {iteration.get('index', '')} / {stage.get('title', '')}",
                    stage.get('payment_count', ''), '', stage.get('cost'))
        elif print_cost or 'print' in components or 'cost' in printing:
            add('print', title, '', '', print_cost)
            if stages:
                diagnostics.append(title + ': детализация печати неполная; использован сохранённый итог печати.')
        finishing = []
        for work in records(info.get('afterprint')):
            if not isinstance(work, dict):
                continue
            for step in records(work.get('steps')):
                if isinstance(step, dict):
                    owner = mapping(step.get('details', step))
                    finishing.extend(stage for stage in records(owner.get('stages')) if isinstance(stage, dict))
        after_cost = number(components.get('afterprint')) if 'afterprint' in components else sum(
            (number(stage.get('cost')) for stage in finishing), Decimal(0))
        if finishing and sum((number(stage.get('cost')) for stage in finishing), Decimal(0)) == after_cost:
            for stage in finishing:
                suffix = ' / Приладка' if stage.get('fitting') else ''
                add('afterprint', title + ' / ' + str(stage.get('title', '')) + suffix,
                    stage.get('payment_count', ''), '', stage.get('cost'))
        elif after_cost or 'afterprint' in components:
            add('afterprint', title, '', '', after_cost)
        if not components and 'cost' in blank and not any('cost' in mapping(info.get(key)) for key in ('paper', 'imagesetter', 'print')) and not stages and not finishing:
            diagnostics.append(title + ': есть только общий итог заготовки; компонентные стоимости неизвестны и не распределены.')

    for key in ('design', 'redaction', 'compile', 'other_works'):
        for work in records(details.get(key)):
            if isinstance(work, dict):
                quantity = work.get('quantity', '')
                if key == 'compile' and 'printing' in work:
                    quantity = number(quantity) * number(work['printing'])
                add(key, work.get('title', ''), quantity, '', work.get('cost'))
    materials = [[item.get('title', ''), item.get('measure', ''), item.get('quantity', ''),
                  item.get('price', ''), item.get('cost', '')] for item in production_materials(details)]
    return rows, materials, diagnostics