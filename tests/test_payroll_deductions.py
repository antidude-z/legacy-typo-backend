"""F10 independent expected values for historical/current deduction snapshots."""
from decimal import Decimal
from datetime import date
from types import SimpleNamespace
import unittest

import xlrd
from sqlalchemy import select

from app.infrastructure.models import Order, PayrollOrder
from app.accounting.payroll import _costs
from app.accounting.payroll_costs import commission, deduction_totals
from app.shared.php_serialization import dumps
from tests.test_payroll_claims import PayrollClaimTests


def snapshot(current=False):
    stage = {'cost': 900, 'materials': {51: {'cost': 7}}}
    finishing = ({'id': 1, 'steps': [{'result': 900, 'details': {'stages': [stage]}}]}
                 if current else {41: {0: {'stages': {31: stage}}}})
    return {'design': {11: {'cost': 3}}, 'redaction': [{'cost': 2}],
            'compile': {21: {'cost': 800, 'stages': {22: {'materials': {52: {'cost': 5}}}}}},
            'blanks': {1: {'cost': 9999, 'details': {'paper': {'cost': 10},
                'imagesetter': {'cost': 4}, 'afterprint': [finishing] if current else finishing}},
                2: {'details': {'paper': {'cost': 20}, 'imagesetter': {'cost': 6}}}},
            'other_works': [{'cost': 1000}], 'markups': {'paper': {'total': 1000}}}


class DeductionAdapterTests(unittest.TestCase):
    def test_known_snapshot_shapes_and_php_roundtrip(self):
        for current in (False, True):
            with self.subTest(current=current):
                raw = dumps(snapshot(current))
                self.assertEqual(_costs(SimpleNamespace(calc_details=raw)),
                                 (Decimal(42), Decimal(5), Decimal(10)))
                self.assertEqual(commission(200, 42, 5, 10, 3), Decimal('4.29'))

    def test_review_minimal_reproduction_and_compilation_without_blanks(self):
        data = snapshot()
        del data['blanks'][2]
        self.assertEqual(deduction_totals(data)[0], 22)
        data['blanks'] = []
        self.assertEqual(deduction_totals(data)[0], 5)

    def test_multiple_iterations_list_stages_materials_and_no_summary_double_count(self):
        data = snapshot(True)
        step = {'details': {'stages': [{'materials': [{'cost': '2.50'}, {'cost': '1.50'}]}]}}
        data['blanks'][1]['details']['afterprint'][0]['steps'].append(step)
        self.assertEqual(deduction_totals(data), (46, 5, 10))

    def test_empty_malformed_and_nonfinite_values_do_not_crash(self):
        for raw in ('', 'invalid', 'a:0:{}'):
            self.assertEqual(_costs(SimpleNamespace(calc_details=raw)), (0, 0, 0))
        self.assertEqual(deduction_totals({'blanks': [None, {'details': 'bad'}],
                                         'compile': 'bad', 'design': [None, {'cost': 'NaN'}]}), (0, 0, 0))
        self.assertEqual(commission(10, 20, 0, 0, 3), Decimal('-0.3'))


class PayrollDeductionTests(PayrollClaimTests):
    def test_real_calculation_snapshot_finishing_and_compilation_materials(self):
        from app.infrastructure.models import (Afterprint, AfterprintStage, AfterprintStageMaterial, Blank,
            BlankAfterprint, Compile, CompileStage, CompileStageMaterial, Material,
            OrderCompile, Paper, Price)
        from app.orders.orders import calculate_order
        order = self.db.get(Order, 40)
        order.order_date = date(2024, 1, 1)
        self.db.add_all([
            Paper(id=1, title='Paper', weight=80), Material(id=1, title='Glue'),
            Afterprint(id=1, title='Finishing'),
            AfterprintStage(id=1, afterprint_id=1, title='Finish stage', together=1),
            AfterprintStageMaterial(afterprint_stage_id=1, material_id=1, quantity=1),
            Compile(id=1, title='Binding', fitting=0),
            CompileStage(id=1, compile_id=1, title='Binding stage', together=1, waste=0),
            CompileStageMaterial(compile_stage_id=1, material_id=1, quantity=1),
            OrderCompile(order_id=40, compile_id=1, quantity=1),
            Blank(id=1, order_id=40, title='First', paper_id=1, paper_price=1,
                  details_per_sheet=1, different_details=1, details_per_blank=1, cutting=1),
            Blank(id=2, order_id=40, title='Second', paper_id=1, paper_price=1,
                  details_per_sheet=1, different_details=1, details_per_blank=1, cutting=1),
            BlankAfterprint(blank_id=1, afterprint_id=1, active=True, parameters=dumps({1: 1})),
            Price(priceable_type='App\\Material', priceable_id=1, amount=2, currency='RUB',
                  actual_from=0, actual_since=date(2020, 1, 1)),
        ])
        self.db.commit()
        calculate_order(self.db, order)
        # Paper 2*10=20; finishing glue 10*2=20; binding glue 10*2=20, counted once.
        self.assertEqual(_costs(order), (60, 0, 0))

    def test_create_percent_edit_reopen_export_and_paid_preservation(self):
        order = self.db.get(Order, 40)
        order.total = 200
        order.calc_details = dumps(snapshot())
        self.db.commit()
        identity = self.create()
        claim = self.db.scalar(select(PayrollOrder))
        self.assertEqual((claim.materials, claim.works, claim.contractors, claim.salary),
                         (42, 5, 10, Decimal('4.29')))
        response = self.client.patch(f'/api/reports/payrolls/{identity}', headers=self.headers,
                                    json={'salary': 100, 'status': 'calc', 'markups': {str(claim.id): 5}})
        self.assertEqual(response.status_code, 200, response.text)
        self.db.refresh(claim)
        self.assertEqual(claim.salary, Decimal('7.15'))
        order.calc_details = dumps(snapshot(True))
        self.db.commit()
        result = self.client.get(f'/api/reports/payrolls/{identity}').json()['item']
        self.assertEqual(Decimal(result['orders'][0]['salary']), Decimal('7.15'))
        report = self.client.get(f'/reports/payrolls/{identity}/export')
        self.assertEqual(report.status_code, 200)
        sheet = xlrd.open_workbook(file_contents=report.content).sheet_by_index(0)
        self.assertEqual(sheet.row_values(3)[8:11], [42, 5, 10])
        self.assertAlmostEqual(sheet.cell_value(3, 12), 7.15)
        self.assertAlmostEqual(sheet.cell_value(6, 12), 107.15)
        response = self.client.patch(f'/api/reports/payrolls/{identity}', headers=self.headers,
                                    json={'status': 'paid', 'salary': 100, 'markups': {str(claim.id): 5}})
        self.assertEqual(response.status_code, 200)
        # Preserve even an old paid salary inconsistent with the corrected formula.
        claim.salary = 99
        self.db.commit()
        before = [tuple(row) for row in self.db.execute(select(PayrollOrder))]
        order.total = 900
        order.calc_details = dumps({})
        self.db.commit()
        self.assertEqual(self.client.get(f'/api/reports/payrolls/{identity}').status_code, 200)
        paid = self.client.get(f'/reports/payrolls/{identity}/export')
        self.assertEqual(xlrd.open_workbook(file_contents=paid.content).sheet_by_index(0).cell_value(3, 12), 99)
        self.assertEqual([tuple(row) for row in self.db.execute(select(PayrollOrder))], before)