"""Approved exact-tie rule, eligibility precedence, and snapshot preservation."""
from datetime import date, datetime
from decimal import Decimal
import unittest

from app.models import Order, Paper, Price
from app.orders import calculate_order, resolve_price
from tests import test_review_employee_authorization as fixtures


class PriceTieTests(unittest.TestCase):
    mysql = False
    setUp = fixtures.EmployeeAuthorizationReviewTests.setUp
    tearDown = fixtures.EmployeeAuthorizationReviewTests.tearDown
    grant = fixtures.EmployeeAuthorizationReviewTests.grant
    snapshot = fixtures.EmployeeAuthorizationReviewTests.snapshot

    def test_highest_id_breaks_only_exact_eligible_ties_and_keeps_saved_snapshot(self):
        self.grant('view_menu_orders', 'edit_orders')
        self.db.add(Paper(id=98001, title='SC06 tied paper'))
        for identity, amount, threshold, effective, deleted in [
            (98001, 7, 0, date(2020, 1, 1), None),
            (98002, 9, 0, date(2020, 1, 1), None),
            (98003, 90, 0, date(2020, 1, 1), datetime(2024, 1, 1)),
            (98004, 40, 100, date(2020, 1, 1), None),
            (98005, 50, 0, date(2099, 1, 1), None),
            (98006, 6, 0, date(2019, 1, 1), None),
        ]:
            self.db.add(Price(id=identity, priceable_type='App\\Paper', priceable_id=98001,
                amount=amount, currency='RUB', actual_from=threshold,
                actual_since=effective, deleted_at=deleted))
        self.db.commit()
        for quantity, expected_id in [(0, 98002), (99, 98002), (100, 98004)]:
            result = resolve_price(self.db, 'App\\Paper', 98001, quantity, date(2024, 1, 1))
            self.assertEqual(result['price_id'], expected_id)
        created = self.client.post('/api/orders/add/poly', headers=self.headers,
            data={'order_title': 'SC06 snapshot stability', 'order_printing': 10})
        self.assertEqual(created.status_code, 200, created.text)
        path = '/api/orders/' + str(created.json()['id'])
        blank = self.client.post(path + '/blanks', headers=self.headers,
            json={'title': 'Tied stock', 'paper_id': 98001, 'details_per_sheet': 1})
        self.assertEqual(blank.status_code, 200, blank.text)
        blank_path = path + '/blanks/' + str(blank.json()['id'])
        self.db.add(Price(id=98007, priceable_type='App\\Paper', priceable_id=98001,
            amount=11, currency='RUB', actual_from=0, actual_since=date(2020, 1, 1)))
        self.db.commit()
        before = self.snapshot()
        for _ in range(3):
            result = resolve_price(self.db, 'App\\Paper', 98001, 10, date(2024, 1, 1))
            self.assertEqual((result['price_id'], result['amount']), (98007, Decimal(11)))
            saved = self.client.get(blank_path).json()['item']
            self.assertEqual(Decimal(saved['paper_price']), 9)
        response = self.client.get('/api/prices/App%5CPaper/98001?quantity=10&price_date=2024-01-01')
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()['price_id'], 98007)
        preview = calculate_order(self.db, self.db.get(Order, created.json()['id']), persist=False)
        self.assertEqual(Decimal(preview['components']['paper']), 90)  #10*saved9, not live11
        self.assertEqual(self.snapshot(), before)