"""F12 independent expected-value XLS acceptance; no legacy runtime required."""
from copy import deepcopy
from types import SimpleNamespace
import unittest
import xlrd

from app.reports import build_economy_xls
from app.models import Order, Report
from app.php_serialization import dumps
from tests.test_review_employee_authorization import EmployeeAuthorizationReviewTests


def snapshot():
    return {'markups': {key: {'markup': percent, 'active': active} for key, percent, active in (
        ('paper', 20, True), ('print', 0, False), ('imagesetter', 50, True),
        ('afterprint', 10, False), ('design', -10, False), ('compile', 25, True))},
        'blanks': {1: {'cost': 99999, 'details': {'title': 'Panel',
            'paper': {'cost': 100, 'material_count': 5, 'measure': 'm2'},
            'imagesetter': {'cost': 4, 'plates': 2}, 'print': {'cost': 10},
            'afterprint': {31: {0: {'stages': {1: {'title': 'Setup', 'fitting': True, 'cost': 2, 'payment_count': 1},
                2: {'title': 'Finishing', 'cost': 8, 'payment_count': 10,
                    'materials': {7: {'title': 'Glue', 'measure': 'ml', 'quantity': 3, 'price': 100, 'cost': 300}}}}}}}}}},
        'design': [{'title': 'Layout', 'quantity': 1, 'cost': 10}],
        'compile': {4: {'title': 'Binding', 'quantity': 2, 'printing': 10, 'cost': 8}},
        'other_works': [{'title': 'Packing', 'cost': 3}]}


def sheet_for(data, wide=False):
    order = SimpleNamespace(id=1, title='Order', bill=None, customer=None, printing=10,
                            total=999, volume='', format='', order_type='wide' if wide else 'poly')
    report = SimpleNamespace(title='Economy', id='order_economy_wide' if wide else 'order_economy',
                             format='A4', orientation='P')
    return xlrd.open_workbook(file_contents=build_economy_xls(order, report, data)).sheet_by_index(0)


def amount(sheet, label):
    return next(sheet.cell_value(row, 7) for row in range(sheet.nrows) if sheet.cell_value(row, 0) == label)


class EconomyComponentTests(unittest.TestCase):
    def test_review_reproduction_paper_100_print_10_is_130(self):
        data = {'markups': {'paper': {'markup': 20, 'active': True}, 'print': {'markup': 0}},
                'blanks': {1: {'cost': 110, 'details': {'paper': {'cost': 100}, 'print': {'cost': 10}}}}}
        self.assertEqual(amount(sheet_for(data), 'ИТОГО рассчитанная стоимость'), 130)

    def test_component_subtotals_inactive_coefficients_and_materials_not_extra_charges(self):
        data = snapshot()
        before = deepcopy(data)
        for wide in (False, True):
            sheet = sheet_for(data, wide)
            # 120 paper + 6 plates + 10 print + 11 finishing + 9 design + 10 binding + 3 other.
            self.assertEqual(amount(sheet, 'ИТОГО рассчитанная стоимость'), 169)
            self.assertAlmostEqual(amount(sheet, 'Стоимость за 1 шт.'), 16.9)
            totals = []
            for row in range(sheet.nrows):
                if sheet.cell_value(row, 6) == 'ИТОГО':
                    totals.append(sheet.cell_value(row, 7))
            self.assertEqual(totals, [120, 6, 10, 11, 9, 0, 10, 3])
            values = [value for row in sheet._cell_values for value in row]
            self.assertIn('Panel / Setup / Приладка', values)
            self.assertIn('Glue', values)
            self.assertIn('ml', values)
            self.assertIn('нет', values)
        self.assertEqual(data, before)

    def test_multiple_blanks_and_canonical_iterations_are_not_double_counted(self):
        data = snapshot()
        data['blanks'][2] = deepcopy(data['blanks'][1])
        info = data['blanks'][1]['details']
        info['print_iterations'] = [{'index': i, 'details': {'stages': [{'title': 'Print', 'cost': 5}]}} for i in (0, 1)]
        # Two blanks: (120+6+10+11)*2 plus 9+10+3 work = 316.
        self.assertEqual(amount(sheet_for(data), 'ИТОГО рассчитанная стоимость'), 316)

    def test_aggregate_only_snapshot_is_diagnosed_not_guessed(self):
        sheet = sheet_for({'blanks': {1: {'cost': 100, 'details': {'title': 'Old'}}}})
        self.assertEqual(amount(sheet, 'ИТОГО рассчитанная стоимость'), 0)
        self.assertTrue(any('компонентные стоимости неизвестны' in str(value)
                            for row in sheet._cell_values for value in row))

    def test_formula_text_and_nonfinite_costs_are_safe(self):
        sheet = sheet_for({'design': [{'title': '=BAD()', 'cost': 'NaN'}]})
        self.assertEqual(amount(sheet, 'ИТОГО рассчитанная стоимость'), 0)
        self.assertIn("'=BAD()", [value for row in sheet._cell_values for value in row])


class EconomyAPITests(EmployeeAuthorizationReviewTests):
    def test_export_preserves_snapshot_sale_total_and_enforces_reader_permission(self):
        self.db.add_all([Order(id=89601, title='F12', order_type='poly', status_id=1,
                              printing=10, total=999, calc_details=dumps(snapshot())),
                         Report(id='order_economy', title='Economy', program='ipc', kind='xls',
                                model='App\\Order', model_title='Order')])
        self.db.commit()
        raw = self.db.get(Order, 89601).calc_details
        path = '/reports/order_economy/item/89601'
        self.assertEqual(self.client.get(path).status_code, 403)
        self.grant('view_menu_orders')
        for method in ('GET', 'POST'):
            response = self.client.request(method, path, headers=self.headers)
            self.assertEqual(response.status_code, 200, response.content[:200])
            sheet = xlrd.open_workbook(file_contents=response.content).sheet_by_index(0)
            self.assertEqual(amount(sheet, 'ИТОГО рассчитанная стоимость'), 169)
        self.assertEqual(self.db.get(Order, 89601).calc_details, raw)
        self.assertEqual(self.db.get(Order, 89601).total, 999)