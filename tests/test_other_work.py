"""F08 real-session API regressions on disposable in-memory SQLite."""
from datetime import date, datetime
from decimal import Decimal
from unittest.mock import patch

import xlrd
from sqlalchemy import select

from app.infrastructure.models import Order, OrderOtherWork, OtherWork, Price, Rate, Report
from tests.test_review_employee_authorization import EmployeeAuthorizationReviewTests


class OtherWorkTests(EmployeeAuthorizationReviewTests):
    def setUp(self):
        super().setUp()
        self.grant('view_menu_orders', 'edit_orders')
        self.db.add_all([Order(id=10, title='Bespoke', order_type='poly', printing=10, status_id=1),
                         Order(id=11, title='Peer', order_type='poly', printing=10, status_id=1),
                         Rate(usd=100, eur=110, actual_since=date(2020, 1, 1))])
        self.db.commit()
        self.payload = {'title': 'Outsourced binding', 'amount': '12,50', 'currency': 'RUB', 'quantity': 2}

    def create(self):
        response = self.client.post('/api/orders/10/others', headers=self.headers, json=self.payload)
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()['id']

    def calculation(self, order_id=10):
        response = self.client.post(f'/api/orders/{order_id}/recalculate', headers=self.headers)
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()

    def test_bespoke_create_edit_totals_report_and_freshness(self):
        identity = self.create()
        listed = self.client.get('/api/orders/10/operations').json()['operations']['others'][0]
        self.assertEqual(listed['title'], self.payload['title'])
        self.assertEqual(Decimal(listed['amount']), Decimal('12.50'))
        self.assertEqual(Decimal(self.calculation()['result']), Decimal('27.5'))
        assignment = self.db.get(OrderOtherWork, identity)
        price_id = assignment.price_id
        response = self.client.patch(f'/api/orders/10/others/{identity}', headers=self.headers,
                                    json={'title': 'Courier', 'amount': '2', 'currency': 'USD', 'quantity': 3})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(assignment.price_id, price_id)
        self.assertEqual(self.client.get('/api/orders/10').json()['calculation']['freshness'], 'stale')
        calculated = self.calculation()
        self.assertEqual(Decimal(calculated['components']['other_works']), 600)
        self.assertEqual(Decimal(calculated['result']), 660)
        self.db.add(Report(id='order_economy', title='Economy', model='App\\Order', kind='xls', program='ipc', form=False))
        self.db.commit()
        report = self.client.get('/reports/order_economy/item/10')
        self.assertEqual(report.status_code, 200, report.text if report.status_code != 200 else '')
        sheet = xlrd.open_workbook(file_contents=report.content).sheet_by_index(0)
        row = next(row for row in sheet._cell_values if 'Courier' in row)
        self.assertIn(660, row)

    def test_copy_keeps_assigned_price_and_edit_is_independent(self):
        identity = self.create()
        source = self.db.get(OrderOtherWork, identity)
        # A newer catalog row must not replace the explicit assigned price on copy.
        self.db.add(Price(priceable_type='App\\OtherWork', priceable_id=source.other_work_id,
                          amount=999, currency='EUR', actual_since=date.today(), actual_from=0))
        self.db.commit()
        response = self.client.post('/api/orders/10/copy', headers=self.headers, json={'title': 'Copy'})
        self.assertEqual(response.status_code, 200, response.text)
        target_id = response.json()['id']
        copied = self.db.scalar(select(OrderOtherWork).where(OrderOtherWork.order_id == target_id))
        self.assertNotEqual(copied.other_work_id, source.other_work_id)
        self.assertNotEqual(copied.price_id, source.price_id)
        self.assertEqual(self.db.get(Price, copied.price_id).amount, Decimal('12.50'))
        response = self.client.patch(f'/api/orders/{target_id}/others/{copied.id}', headers=self.headers,
                                    json={'title': 'Copy only', 'amount': 20, 'currency': 'EUR'})
        self.assertEqual(response.status_code, 200, response.text)
        self.db.expire_all()
        self.assertEqual(self.db.get(OtherWork, source.other_work_id).title, 'Outsourced binding')
        self.assertEqual(self.db.get(Price, source.price_id).amount, Decimal('12.50'))
        self.assertEqual(Decimal(self.calculation(target_id)['components']['other_works']), 4400)

    def test_shared_history_detaches_on_edit_including_trashed_assignments(self):
        identity = self.create()
        source = self.db.get(OrderOtherWork, identity)
        peer = OrderOtherWork(order_id=11, other_work_id=source.other_work_id, price_id=source.price_id,
                              quantity=1, deleted_at=datetime(2020, 1, 1))
        self.db.add(peer); self.db.commit()
        old_work, old_price = source.other_work_id, source.price_id
        response = self.client.patch(f'/api/orders/10/others/{identity}', headers=self.headers,
                                    json={'title': 'Detached', 'amount': 99, 'currency': 'RUB'})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertNotEqual(source.other_work_id, old_work)
        self.assertNotEqual(source.price_id, old_price)
        self.assertEqual(self.db.get(OtherWork, peer.other_work_id).title, 'Outsourced binding')
        self.assertEqual(self.db.get(Price, peer.price_id).amount, Decimal('12.50'))

    def test_edit_recovers_when_assigned_price_row_was_removed(self):
        identity = self.create()
        assignment = self.db.get(OrderOtherWork, identity)
        price = self.db.get(Price, assignment.price_id)
        price.deleted_at = datetime(2024, 1, 1)
        self.db.commit()
        response = self.client.patch(f'/api/orders/10/others/{identity}', headers=self.headers,
                                     json={'title': 'Recovered', 'amount': '8', 'currency': 'RUB'})
        self.assertEqual(response.status_code, 200, response.text)
        self.db.refresh(assignment)
        self.assertNotEqual(assignment.price_id, price.id)
        self.assertEqual(self.db.get(Price, assignment.price_id).amount, Decimal('8.00'))

    def test_invalid_forms_preserve_all_tables(self):
        identity = self.create()
        for invalid in [{'amount': ''}, {'amount': '-1'}, {'amount': 'NaN'}, {'amount': '1.001'}, {'amount': '100000000'},
                        {'currency': 'GBP'}, {'title': ''}, {'title': 'x'*51}, {'quantity': '1.5'},
                        {'quantity': 2147483648}, {'price_id': 999}, {'other_work_id': 999}]:
            with self.subTest(invalid=invalid):
                before = self.snapshot()
                for method, path in [('POST', '/api/orders/10/others'),
                                     ('PATCH', f'/api/orders/10/others/{identity}')]:
                    response = self.client.request(method, path, headers=self.headers, json={**self.payload, **invalid})
                    self.assertEqual(response.status_code, 422, response.text)
                    self.assertEqual(self.snapshot(), before)
        before = self.snapshot()
        response = self.client.post('/api/orders/10/others', headers=self.headers,
                                    json={'other_work_id': 1, 'quantity': 2})
        self.assertEqual(response.status_code, 422)
        self.assertEqual(self.snapshot(), before)

    def test_denied_cross_parent_and_transaction_failure(self):
        identity = self.create()
        before = self.snapshot()
        response = self.client.patch(f'/api/orders/11/others/{identity}', headers=self.headers, json=self.payload)
        self.assertEqual(response.status_code, 404)
        self.assertEqual(self.snapshot(), before)
        permission = next(p for p in self.role.permissions if p.id == 'edit_orders')
        self.role.permissions.remove(permission); self.db.commit()
        before = self.snapshot()
        response = self.client.post('/api/orders/10/others', headers=self.headers, json=self.payload)
        self.assertEqual(response.status_code, 403)
        self.assertEqual(self.snapshot(), before)
        self.role.permissions.append(permission); self.db.commit()
        before = self.snapshot()
        with patch('app.main.activate_operation_markup', side_effect=ValueError('injected_failure')):
            response = self.client.post('/api/orders/10/others', headers=self.headers, json=self.payload)
        self.assertEqual(response.status_code, 422)
        self.assertEqual(self.snapshot(), before)

    def test_orphan_price_is_diagnostic_and_explicitly_repairable(self):
        self.db.add(OrderOtherWork(order_id=10, other_work_id=999, price_id=998, quantity=1))
        self.db.commit()
        listed = self.client.get('/api/orders/10/operations').json()['operations']['others'][0]
        self.assertTrue(listed['missing_work'])
        self.assertTrue(listed['missing_price'])
        response = self.client.patch(f'/api/orders/10/others/{listed["id"]}', headers=self.headers, json=self.payload)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(Decimal(self.calculation()['components']['other_works']), 25)

    def test_zero_price_is_valid_and_price_only_edit_invalidates_snapshot(self):
        self.payload['amount'] = '0'
        identity = self.create()
        self.assertEqual(Decimal(self.calculation()['result']), 0)
        response = self.client.patch(f'/api/orders/10/others/{identity}', headers=self.headers,
                                    json={'amount': '5'})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(self.client.get('/api/orders/10').json()['calculation']['freshness'], 'stale')
        self.assertEqual(Decimal(self.calculation()['components']['other_works']), 10)
