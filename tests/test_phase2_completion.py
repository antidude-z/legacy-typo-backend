"""Remaining Phase 2 boundaries, derived from archived PHP, real sessions only."""
from decimal import Decimal
import unittest

from app.models import Blank, Order, PayrollOrder
from app.php_serialization import dumps
from tests.test_phase2_accounting import Phase2AccountingTests
from tests.test_review_employee_authorization import EmployeeAuthorizationReviewTests


class LegacyPayrollRulesTests(Phase2AccountingTests):
    def test_negative_margin_and_explicit_paid_reopening_follow_legacy(self):
        self.seed()
        order = self.db.get(Order, 95101)
        order.calc_details = dumps({'blanks': {1: {'details': {'paper': {'cost': 200}}}}})
        self.db.commit()
        identity = self.payroll()
        path = f'/api/reports/payrolls/{identity}'
        item = self.client.get(path).json()['item']
        self.assertEqual(Decimal(item['orders'][0]['salary']), Decimal('-3'))
        self.assertEqual(self.client.patch(path, headers=self.headers,
            json={'status': 'paid', 'salary': '10'}).status_code, 200)
        paid = self.client.get(path).json()['item']
        order.total = 300
        self.db.commit()
        self.assertEqual(self.client.get(path).json()['item'], paid)
        # Legacy update changes status even when paid, but ignores money edits.
        self.assertEqual(self.client.patch(path, headers=self.headers,
            json={'status': 'calc', 'salary': '999'}).status_code, 200)
        reopened = self.client.get(path).json()['item']
        self.assertEqual(Decimal(reopened['salary']), Decimal('10'))
        self.assertEqual(Decimal(reopened['orders'][0]['salary']), Decimal('3'))
        self.assertEqual(self.db.query(PayrollOrder).filter_by(order_id=95101).count(), 1)


class HistoricalLimitsTests(unittest.TestCase):
    mysql = False
    setUp = EmployeeAuthorizationReviewTests.setUp
    tearDown = EmployeeAuthorizationReviewTests.tearDown
    grant = EmployeeAuthorizationReviewTests.grant
    snapshot = EmployeeAuthorizationReviewTests.snapshot

    def test_unrelated_and_unchanged_historical_values_survive_full_form_save(self):
        self.grant('view_menu_orders', 'edit_orders')
        if self.mysql:
            # Explicit owned legacy-schema fixture, not truncation by sql_mode.
            from sqlalchemy import text
            self.db.execute(text('ALTER TABLE blanks MODIFY title VARCHAR(100)'))
            self.db.execute(text('ALTER TABLE orders MODIFY format VARCHAR(100), MODIFY volume VARCHAR(100)'))
        order = Order(id=96001, title='Historical', printing=-12, total=-5,
                      order_type='poly', status_id=1, format='x' * 60, volume='v' * 60)
        blank = Blank(id=96001, order_id=96001, title='b' * 60,
                      details_per_sheet=1, details_per_blank=1, different_details=1, cutting=1)
        self.db.add_all([order, blank]); self.db.commit()
        path = '/api/orders/96001'
        response = self.client.put(path, headers=self.headers, json={
            'title': 'Unrelated edit', 'printing': -12, 'total': '-5.00',
            'format': 'x' * 60, 'volume': 'v' * 60})
        self.assertEqual(response.status_code, 200, response.text)
        self.db.expire_all()
        self.assertEqual((order.printing, order.total, order.format, order.volume),
                         (-12, Decimal('-5'), 'x' * 60, 'v' * 60))
        blank_path = path + '/blanks/96001'
        response = self.client.patch(blank_path, headers=self.headers,
            json={'title': 'b' * 60, 'comments': 'Unrelated note'})
        self.assertEqual(response.status_code, 200, response.text)
        blank.details_per_sheet = 0
        blank.different_details = 0
        self.db.commit()
        response = self.client.patch(blank_path, headers=self.headers, json={
            'title': 'b' * 60, 'comments': 'Historical full form',
            'details_per_sheet': 0, 'different_details': 0, 'details_per_blank': 1,
            'colors_front': 1, 'colors_back': 0, 'cutting': 1})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual((blank.details_per_sheet, blank.different_details), (0, 0))
        before = self.snapshot()
        for payload in ({'printing': -13}, {'total': '-6'}, {'format': 'y' * 60}):
            self.assertEqual(self.client.put(path, headers=self.headers, json=payload).status_code, 422)
            self.assertEqual(self.snapshot(), before)

    def test_wide_finishing_material_snapshot_and_component_values(self):
        from app.models import BlankAfterprint
        from app.orders import calculate_order
        from tests.phase2_production_fixture import seed_production_references
        seed_production_references(self.db)
        order = Order(id=97002, title='P2 wide finishing', order_type='wide',
            status_id=1, printing=2, width=2, height=1.5, total=3000)
        blank = Blank(id=97002, order_id=97002, title='P2 wide blank',
            width=2, height=1.5, material_id=97001, paper_price=4,
            printer_id=97001, printer_process_id=97001)
        self.db.add_all([order, blank, BlankAfterprint(blank_id=97002,
            afterprint_id=97001, active=True, parameters=dumps({97001: 1}))])
        self.db.commit()
        result = calculate_order(self.db, order, persist=False)
        # Finishing2*3=6; print adds waste2 =>4 sheets, area3,
        # ceil(4*3/10)=2 payments*2=4; material4*3*4=48.
        self.assertEqual(Decimal(result['components']['afterprint']), 6)
        self.assertEqual(Decimal(result['components']['print']), 4)
        self.assertEqual(Decimal(result['components']['paper']), 48)
        detail = result['blanks'][97002]['details']
        self.assertEqual(Decimal(detail['afterprint'][0]['steps'][0]['details']['stages'][0]['materials'][0]['cost']), 8)
        self.assertEqual(order.total, 3000)


class LinkedLifecycleTests(unittest.TestCase):
    mysql = False
    setUp = EmployeeAuthorizationReviewTests.setUp
    tearDown = EmployeeAuthorizationReviewTests.tearDown
    grant = EmployeeAuthorizationReviewTests.grant
    snapshot = EmployeeAuthorizationReviewTests.snapshot

    def test_linked_production_bill_payroll_recovery_and_reference_lifecycle(self):
        from datetime import date
        from io import BytesIO
        from unittest.mock import patch
        import xlrd
        from app.models import Bill, OrderStatus, Payment, Report
        from tests.phase2_production_fixture import seed_production_references
        from app.orders import calculate_order
        self.grant('view_menu_orders', 'edit_orders', 'view_accounting_bills',
            'edit_accounting_bills', 'view_menu_reports_payrolls', 'edit_reports_payrolls',
            'view_menu_references_paper', 'view_menu_references_printers',
            'view_menu_references_afterprints', 'view_menu_references_compiles')
        seed_production_references(self.db)
        self.db.add_all([OrderStatus(id=1, title='P2 draft', sequence=1),
            Bill(id=97001, number='P2 linked bill', amount=5000, paid=True, closed=True, filed=True),
            Order(id=97001, title='P2 linked production', order_type='book', status_id=1,
                  printing=10, total=5000, user_id=self.target.id, bill_id=97001),
            Payment(id=97001, bill_id=97001, amount=100, payment_date=date(2024, 1, 1)),
            Report(id='order_economy', title='P2 economy', kind='xls', model='App\\Order', program='ipc'),
            Report(id='order_passport', title='P2 passport', kind='pdf', model='App\\Order', program='ipc')])
        self.db.commit()
        path = '/api/orders/97001'
        blank = self.client.post(path + '/blanks', headers=self.headers, json={
            'title': 'P2 linked blank', 'paper_id': 97001, 'printer_id': 97001,
            'colors_front': 4, 'colors_back': 4, 'details_per_sheet': 1,
            'afterprints': [{'id': 97001, 'active': True, 'parameters': {'97001': '1'}}]})
        self.assertEqual(blank.status_code, 200, blank.text)
        children = [path + f"/blanks/{blank.json()['id']}"]
        for operation, payload in [('prepresses', {'prepress_id': 97001, 'quantity': 2}),
            ('redactions', {'redaction_id': 97001, 'quantity': 3}),
            ('compiles', {'compile_id': 97001, 'quantity': 1}),
            ('others', {'title': 'P2 courier', 'amount': 5, 'quantity': 2, 'currency': 'RUB'})]:
            response = self.client.post(path + '/' + operation, headers=self.headers, json=payload)
            self.assertEqual(response.status_code, 200, response.text)
            children.append(path + '/' + operation + '/' + str(response.json()['id']))
        calculated = self.client.post(path + '/recalculate', headers=self.headers)
        self.assertEqual(calculated.status_code, 200, calculated.text)
        result = calculated.json()
        self.assertEqual(Decimal(result['components']['design']), 8)
        self.assertEqual(Decimal(result['components']['redaction']), 9)
        self.assertEqual(Decimal(result['components']['other_works']), 10)
        self.assertGreater(Decimal(result['components']['print']), 0)
        # Two colors per pass, 4/4 => two repeats per side; each adds four waste
        # sheets. ceil((10+4)/10)*2 =4 payments at RUB2, repeated per side.
        self.assertEqual(Decimal(result['components']['print']), 16)
        self.assertEqual(Decimal(result['components']['paper']), 126)  #18 sheets*7
        self.assertEqual(Decimal(result['components']['afterprint']), 30)  #10*3
        for report in ('order_economy', 'order_passport'):
            artifact = self.client.get(f'/reports/{report}/item/97001')
            self.assertEqual(artifact.status_code, 200)
            if report == 'order_passport':
                from pypdf import PdfReader
                content = '\n'.join(page.extract_text() for page in PdfReader(BytesIO(artifact.content)).pages)
                for label in ('P2 linked blank', 'P2 finish stage', 'P2 binding stage', 'P2 material'):
                    self.assertIn(label, content)
            else:
                rows = xlrd.open_workbook(file_contents=artifact.content).sheet_by_index(0)._cell_values
                self.assertTrue(any('P2 linked blank' in str(row) for row in rows))
                self.assertTrue(any(126 in row for row in rows))
        payroll = self.client.post('/api/reports/payrolls', headers=self.headers,
            json={'manager_id': self.target.id, 'year': 2026, 'month': 6})
        self.assertEqual(payroll.status_code, 200, payroll.text)
        payroll_path = '/api/reports/payrolls/' + str(payroll.json()['id'])
        self.assertEqual(self.client.patch(payroll_path, headers=self.headers,
            json={'status': 'paid'}).status_code, 200)
        paid = self.client.get(payroll_path).json()['item']
        references = ['/api/references/paper/97001',
            '/api/references/printers/97001/processes/97001/stages/97001',
            '/api/references/afterprints/97001/stages/97001',
            '/api/references/compiles/97001/stages/97001']
        bill_path = '/api/accounting/bills/97001'
        targets = children + [bill_path + '/payments/97001', bill_path, path] + references
        before = self.snapshot()
        for target in targets:
            response = self.client.delete(target, headers=self.headers)
            self.assertEqual(response.status_code, 403, (target, response.text))
        self.assertEqual(before, self.snapshot())
        self.grant('delete_orders', 'delete_accounting_bills', 'view_trashed',
            'restore_trashed', 'delete_trashed', 'delete_reference_paper',
            'delete_reference_printers', 'delete_reference_afterprints', 'delete_reference_compiles')
        for target in targets:
            response = self.client.delete(target, headers=self.headers)
            self.assertEqual(response.status_code, 200, (target, response.text))
            response = self.client.post(target + '/restore', headers=self.headers)
            self.assertEqual(response.status_code, 200, (target, response.text))
            self.assertEqual(self.client.get(payroll_path).json()['item'], paid)
        self.assertEqual(self.db.get(Order, 97001).bill_id, 97001)
        before = self.snapshot()
        original = __import__('app.orders', fromlist=['calculate_blank']).calculate_blank
        def fail_after_computation(*args, **kwargs):
            original(*args, **kwargs)
            raise ValueError('P2 induced computation failure')
        with patch('app.orders.calculate_blank', side_effect=fail_after_computation):
            with self.assertRaisesRegex(ValueError, 'induced'):
                calculate_order(self.db, self.db.get(Order, 97001))
        self.assertEqual(self.snapshot(), before)
        exported = self.client.get('/reports/payrolls/' + str(payroll.json()['id']) + '/export')
        self.assertEqual(exported.status_code, 200)
        cells = xlrd.open_workbook(file_contents=exported.content).sheet_by_index(0)._cell_values
        self.assertTrue(any('P2 linked production' in row for row in cells))
        for child in children:
            self.assertEqual(self.client.delete(child, headers=self.headers).status_code, 200)
            permanent = child + '/permanent' if '/blanks/' in child else child
            self.assertEqual(self.client.delete(permanent, headers=self.headers).status_code, 200)
        self.assertEqual(self.client.get(payroll_path).json()['item'], paid)
        employee = f'/api/employee-references/{self.target.id}'
        before = self.snapshot()
        self.assertEqual(self.client.delete(employee, headers=self.headers).status_code, 403)
        self.assertEqual(self.snapshot(), before)
        self.grant('view_menu_references_users', 'user_delete', 'user_edit')
        self.assertEqual(self.client.delete(employee, headers=self.headers).status_code, 200)
        self.assertEqual(self.client.post(employee + '/restore', headers=self.headers).status_code, 200)