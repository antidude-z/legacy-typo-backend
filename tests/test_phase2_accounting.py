"""SC07/08/09: real-session accounting boundaries on disposable fixtures."""
from datetime import date
from decimal import Decimal
import unittest

from sqlalchemy import text
import xlrd

from app.infrastructure.models import Bill, Order, Payment
from tests.test_review_employee_authorization import EmployeeAuthorizationReviewTests


class Phase2AccountingTests(unittest.TestCase):
    mysql = False
    setUp = EmployeeAuthorizationReviewTests.setUp
    tearDown = EmployeeAuthorizationReviewTests.tearDown
    grant = EmployeeAuthorizationReviewTests.grant
    snapshot = EmployeeAuthorizationReviewTests.snapshot

    def seed(self):
        self.grant('view_accounting_bills', 'edit_accounting_bills', 'delete_accounting_bills',
                   'view_trashed', 'restore_trashed', 'view_menu_reports_payrolls', 'edit_reports_payrolls')
        self.db.add(Bill(id=95101, number='SC07 edge bill', bill_date=date(2024, 1, 1), amount=100,
                         paid=True, closed=True, filed=True))
        self.db.add(Order(id=95101, title='SC08 linked order', order_type='poly', printing=10,
                          status_id=1, bill_id=95101, user_id=self.target.id, total=100))
        self.db.commit()

    def payroll(self):
        response = self.client.post('/api/reports/payrolls', headers=self.headers,
            json={'manager_id': self.target.id, 'year': 2026, 'month': 4})
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()['id']

    def test_partial_exact_over_and_signed_adjustment_preserve_manual_flags(self):
        self.seed()
        base = '/api/accounting/bills/95101/payments'
        for amount, expected in [('25.50', '25.50'), ('74.50', '100'), ('1', '101'), ('-1', '100')]:
            response = self.client.post(base, headers=self.headers,
                                       json={'amount': amount, 'payment_date': '2024-01-02'})
            self.assertEqual(response.status_code, 200, response.text)
            bill = self.client.get('/api/accounting/bills/95101').json()['item']
            self.assertEqual(Decimal(bill['paid_sum']), Decimal(expected))
            self.assertTrue(bill['paid'])
            self.assertTrue(bill['closed'])
            self.assertTrue(bill['filed'])
        before = self.snapshot()
        for invalid in ('NaN', 'Infinity', '1.001', '100000000'):
            response = self.client.post(base, headers=self.headers,
                                       json={'amount': invalid, 'payment_date': '2024-01-02'})
            self.assertEqual(response.status_code, 422, response.text)
            self.assertEqual(self.snapshot(), before)

    def test_deleted_bill_releases_draft_claim_and_restore_reestablishes_eligibility(self):
        self.seed()
        identity = self.payroll()
        path = f'/api/reports/payrolls/{identity}'
        self.assertEqual(len(self.client.get(path).json()['item']['orders']), 1)
        self.assertEqual(self.client.delete('/api/accounting/bills/95101', headers=self.headers).status_code, 200)
        self.assertEqual(self.db.get(Order, 95101).bill_id, 95101)
        self.assertEqual(self.client.get(path).json()['item']['orders'], [])
        self.assertEqual(self.client.post('/api/accounting/bills/95101/restore', headers=self.headers).status_code, 200)
        self.assertEqual(len(self.client.get(path).json()['item']['orders']), 1)

    def test_mysql_zero_dates_render_without_mutation(self):
        if not self.mysql:
            self.skipTest('MySQL zero-date storage requires owned Docker fixture')
        self.seed()
        self.db.add(Payment(id=95101, bill_id=95101, amount=25, payment_date=date(2024, 1, 2)))
        self.db.commit()
        # Historical MySQL dates cannot be represented by Python datetime.date.
        with self.engine.begin() as connection:
            connection.execute(text("SET SESSION sql_mode = ''"))
            connection.execute(text("UPDATE bills SET bill_date='0000-00-00' WHERE id=95101"))
            connection.execute(text("UPDATE payments SET payment_date='0000-00-00' WHERE id=95101"))
        self.db.expire_all()
        before = self.snapshot()
        for path in ('/api/accounting/bills', '/api/accounting/bills/95101',
                     '/api/accounting/bills/search?search=SC07',
                     '/api/accounting/bills/95101/payments/95101'):
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200, response.text)
            self.assertNotIn('0000-00-00', response.text)
        self.assertEqual(self.snapshot(), before)

    def test_deleted_bill_does_not_rewrite_paid_payroll_snapshot(self):
        self.seed()
        identity = self.payroll()
        path = f'/api/reports/payrolls/{identity}'
        response = self.client.patch(path, headers=self.headers,
                                     json={'status': 'paid', 'salary': '10', 'markups': {}})
        self.assertEqual(response.status_code, 200, response.text)
        before = self.client.get(path).json()['item']
        self.assertEqual(self.client.delete('/api/accounting/bills/95101', headers=self.headers).status_code, 200)
        self.assertEqual(self.client.get(path).json()['item'], before)
        exported = self.client.get(f'/reports/payrolls/{identity}/export')
        self.assertEqual(exported.status_code, 200)
        cells = xlrd.open_workbook(file_contents=exported.content).sheet_by_index(0)._cell_values
        self.assertTrue(any('SC08 linked order' in row for row in cells))
        self.assertTrue(any(3 in row for row in cells))
        self.assertEqual(self.client.get(path).json()['item'], before)

    def test_invalid_payroll_edit_payloads_reject_without_writes(self):
        self.seed()
        identity = self.payroll()
        path = f'/api/reports/payrolls/{identity}'
        item_id = self.client.get(path).json()['item']['orders'][0]['id']
        before = self.snapshot()
        for payload in ({'salary': 'garbage'}, {'salary': 'NaN'}, {'salary': 'Infinity'},
                        {'salary': '1.001'}, {'salary': '100000000'},
                        {'status': []}, {'markups': []}, {'markups': {'not-an-id': 3}},
                        {'markups': {'99999999999999999999999999': 3}},
                        {'markups': {str(item_id): 'garbage'}},
                        {'markups': {str(item_id): 'NaN'}},
                        {'markups': {str(item_id): '3.001'}}):
            response = self.client.patch(path, headers=self.headers, json=payload)
            self.assertEqual(response.status_code, 422, (payload, response.text))
            self.assertEqual(self.snapshot(), before)

    def test_mysql_zero_dates_flow_into_payroll_and_paid_exports(self):
        if not self.mysql:
            self.skipTest('Requires owned MySQL historical DATE fixture')
        self.seed()
        with self.engine.begin() as connection:
            connection.execute(text("SET SESSION sql_mode = ''"))
            connection.execute(text("UPDATE bills SET bill_date='0000-00-00' WHERE id=95101"))
            connection.execute(text("UPDATE orders SET order_date='0000-00-00' WHERE id=95101"))
        self.db.expire_all()
        identity = self.payroll()
        path = f'/api/reports/payrolls/{identity}'
        response = self.client.get(path)
        self.assertEqual(response.status_code, 200, response.text)
        item = response.json()['item']['orders'][0]
        self.assertEqual((item['bill_date'], item['order_date']), ('', ''))
        self.assertEqual(self.client.get(f'/reports/payrolls/{identity}/export').status_code, 200)
        self.assertEqual(self.client.patch(path, headers=self.headers,
            json={'status': 'paid'}).status_code, 200)
        # Existing paid legacy snapshots can themselves contain raw zero dates.
        with self.engine.begin() as connection:
            connection.execute(text("SET SESSION sql_mode = ''"))
            connection.execute(text("UPDATE payroll_orders SET bill_date='0000-00-00', order_date='0000-00-00'"))
        self.db.expire_all()
        before = self.snapshot()
        self.assertEqual(self.client.get(path).status_code, 200)
        exported = self.client.get(f'/reports/payrolls/{identity}/export')
        self.assertEqual(exported.status_code, 200)
        cells = xlrd.open_workbook(file_contents=exported.content).sheet_by_index(0)
        self.assertEqual(cells.cell_value(3, 4), '')
        self.assertEqual(cells.cell_value(3, 6), '')
        self.assertEqual(self.snapshot(), before)

    def test_valid_percent_only_edit_preserves_salary_and_rejects_foreign_rows(self):
        self.seed()
        identity = self.payroll()
        path = f'/api/reports/payrolls/{identity}'
        item_id = self.client.get(path).json()['item']['orders'][0]['id']
        self.assertEqual(self.client.patch(path, headers=self.headers,
            json={'salary': '123.45'}).status_code, 200)
        self.assertEqual(self.client.patch(path, headers=self.headers,
            json={'markups': {str(item_id): '5.5'}}).status_code, 200)
        item = self.client.get(path).json()['item']
        self.assertEqual(Decimal(item['salary']), Decimal('123.45'))
        self.assertEqual(Decimal(item['orders'][0]['salary']), Decimal('5.50'))
        before = self.snapshot()
        response = self.client.patch(path, headers=self.headers, json={
            'salary': '456', 'markups': {str(item_id): 7, '99999999': 3}})
        self.assertEqual(response.status_code, 422, response.text)
        self.assertEqual(self.snapshot(), before)
