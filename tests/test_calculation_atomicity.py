"""F21: disposable real-session fixtures and mid-calculation/write failures."""
import os
from decimal import Decimal
from unittest.mock import patch

from sqlalchemy import event

from app.infrastructure.models import Afterprint, Blank, BlankAfterprint, Order, Paper
from app.orders.orders import calculate_blank, calculate_order
from app.shared.php_serialization import loads
from tests.test_review_employee_authorization import EmployeeAuthorizationReviewTests


class CalculationAtomicityTests(EmployeeAuthorizationReviewTests):
    def setUp(self):
        super().setUp()
        self.grant('view_menu_orders', 'edit_orders')
        self.order = Order(id=91001, title='Atomic order', order_type='poly', printing=100,
                           status_id=1, total=999, calc_details='previous snapshot')
        self.db.add_all([
            self.order, Paper(id=91001, title='Paper'),
            Blank(id=91001, order_id=91001, title='First', paper_id=91001,
                  paper_price=2, details_per_sheet=1, cost=11),
            Blank(id=91002, order_id=91001, title='Second', paper_id=91001,
                  paper_price=3, details_per_sheet=1, cost=22),
        ])
        self.db.commit()

    def transactional(self):
        return not self.mysql or os.getenv('S03_MYSQL_ENGINE', 'InnoDB') == 'InnoDB'

    def assert_old_values(self):
        self.db.expire_all()
        self.assertEqual(self.db.get(Blank, 91001).cost, 11)
        self.assertEqual(self.db.get(Blank, 91002).cost, 22)
        self.assertEqual(self.db.get(Order, 91001).calc_details, 'previous snapshot')
        self.assertEqual(self.db.get(Order, 91001).total, 999)

    def test_second_blank_failure_preserves_first_even_if_caller_commits(self):
        original = calculate_blank
        seen = []

        def fail_second(db, blank, *args, **kwargs):
            seen.append(blank.id)
            if blank.id == 91002:
                raise ValueError('injected second blank failure')
            return original(db, blank, *args, **kwargs)

        with patch('app.orders.orders.calculate_blank', side_effect=fail_second):
            with self.assertRaisesRegex(ValueError, 'second blank'):
                calculate_order(self.db, self.order)
        self.assertEqual(seen, [91001, 91002])
        self.db.commit()
        self.assert_old_values()

    def test_serialization_failure_happens_before_any_cost_write(self):
        with patch('app.orders.orders.php_dumps', side_effect=ValueError('snapshot serialization failed')):
            with self.assertRaisesRegex(ValueError, 'serialization failed'):
                calculate_order(self.db, self.order)
        self.db.commit()
        self.assert_old_values()

    def test_malformed_historical_second_blank_preserves_all_costs(self):
        self.db.add_all([
            Afterprint(id=91001, title='Malformed historical finishing'),
            BlankAfterprint(blank_id=91002, afterprint_id=91001, active=True,
                            parameters='undecodable historical parameters'),
        ])
        self.db.commit()
        with self.assertRaises(ValueError):
            calculate_order(self.db, self.order)
        self.db.commit()
        self.assert_old_values()

    def test_preview_has_no_pending_changes_and_no_commit(self):
        with patch.object(self.db, 'commit', side_effect=AssertionError('preview committed')):
            result = calculate_order(self.db, self.order, persist=False)
            single = calculate_blank(self.db, self.db.get(Blank, 91001), self.order, persist=False)
        self.assertEqual(Decimal(result['blanks'][91001]['cost']), 200)
        self.assertEqual(Decimal(result['blanks'][91002]['cost']), 300)
        self.assertEqual(single['result'], 200)
        self.assertFalse(self.db.dirty)
        self.db.commit()
        self.assert_old_values()

    def test_success_one_commit_or_nontransactional_rejection(self):
        with patch.object(self.db, 'commit', wraps=self.db.commit) as commit:
            if not self.transactional():
                with self.assertRaisesRegex(ValueError, 'transactional_calculation_storage_required'):
                    calculate_order(self.db, self.order)
                self.assertEqual(commit.call_count, 0)
                self.assert_old_values()
                with self.assertRaisesRegex(ValueError, 'transactional_calculation_storage_required'):
                    calculate_blank(self.db, self.db.get(Blank, 91001), self.order)
                self.assert_old_values()
                return
            calculate_order(self.db, self.order)
            self.assertEqual(commit.call_count, 1)
        self.db.expire_all()
        snapshot = loads(self.db.get(Order, 91001).calc_details)
        for identity, cost in ((91001, 200), (91002, 300)):
            self.assertEqual(self.db.get(Blank, identity).cost, cost)
            self.assertEqual(Decimal(snapshot['blanks'][identity]['cost']), cost)
        self.assertEqual(self.db.get(Order, 91001).total, 999)

    def test_flush_failure_rolls_back_already_executed_cost_updates(self):
        if not self.transactional():
            self.skipTest('MyISAM persistence is rejected before writes, not rollback-capable')
        updates = []

        def fail_snapshot(connection, cursor, statement, parameters, context, executemany):
            if statement.lstrip().upper().startswith('UPDATE'):
                updates.append(statement)
                if len(updates) == 2:
                    raise RuntimeError('injected snapshot write failure')

        event.listen(self.engine, 'before_cursor_execute', fail_snapshot)
        try:
            with self.assertRaisesRegex(RuntimeError, 'snapshot write failure'):
                calculate_order(self.db, self.order)
        finally:
            event.remove(self.engine, 'before_cursor_execute', fail_snapshot)
        self.assertEqual(len(updates), 2)
        self.db.commit()
        self.assert_old_values()

    def test_http_failure_after_first_blank_returns_422_without_changes(self):
        original = calculate_blank

        def fail_second(db, blank, *args, **kwargs):
            if blank.id == 91002:
                raise ValueError('injected late failure')
            return original(db, blank, *args, **kwargs)

        with patch('app.orders.orders.calculate_blank', side_effect=fail_second):
            response = self.client.post('/api/orders/91001/recalculate', headers=self.headers)
        self.assertEqual(response.status_code, 422, response.text)
        self.assertEqual(response.json()['error'], 'invalid_calculation_input')
        self.assert_old_values()

    def test_http_order_and_blank_persistence_engine_contract(self):
        for path in ('/api/orders/91001/recalculate', '/api/orders/91001/blanks/91001/recalculate'):
            response = self.client.post(path, headers=self.headers)
            self.assertEqual(response.status_code, 200 if self.transactional() else 422, response.text)
            if not self.transactional():
                self.assertIn('transactional_calculation_storage_required', response.json()['details'])
                self.assert_old_values()
