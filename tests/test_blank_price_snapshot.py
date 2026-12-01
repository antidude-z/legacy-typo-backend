"""F04 real-session API tests, isolated SQLite only."""
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import select

from app.infrastructure.models import Afterprint, AfterprintStage, Blank, BlankAfterprint, Material, Order, Paper, Price, Rate, Printer, PrinterProcess
from tests.test_review_employee_authorization import EmployeeAuthorizationReviewTests


class BlankPriceSnapshotTests(EmployeeAuthorizationReviewTests):
    def setUp(self):
        super().setUp()
        self.grant('view_menu_orders', 'edit_orders')
        self.db.add_all([
            Order(id=10, title='Price test', order_type='poly', printing=100, status_id=1),
            Order(id=11, title='Wide price test', order_type='wide', printing=2, status_id=1),
            Paper(id=1, title='Seven'), Paper(id=2, title='Nine'),
            Paper(id=3, title='Missing'), Paper(id=4, title='Free'),
            Paper(id=5, title='Deleted', deleted_at=datetime(2020, 1, 1)),
            Material(id=1, title='Wide material', production_wide=True),
            Material(id=2, title='Wrong production', production_souvenir=True),
        ])
        for kind, identity, amount in [('Paper', 1, 7), ('Paper', 2, 9), ('Paper', 4, 0), ('Material', 1, 12)]:
            self.db.add(Price(priceable_type=f'App\\{kind}', priceable_id=identity,
                              amount=amount, currency='RUB', actual_from=0, actual_since=date(2020, 1, 1)))
        self.db.commit()

    def create(self, **values):
        return self.client.post('/api/orders/10/blanks', headers=self.headers,
                                json={'title':'Snapshot', 'paper_id':1, 'details_per_sheet':1, **values})

    def test_catalog_snapshot_cost_and_unrelated_update(self):
        response = self.create()
        self.assertEqual(response.status_code, 200, response.text)
        path = f'/api/orders/10/blanks/{response.json()["id"]}'
        self.assertEqual(Decimal(self.client.get(path).json()['item']['paper_price']), Decimal('7'))
        calculated = self.client.post(path + '/recalculate', headers=self.headers)
        self.assertEqual(calculated.status_code, 200, calculated.text)
        self.assertEqual(Decimal(calculated.json()['details']['paper']['cost']), Decimal('700'))
        self.assertEqual(self.client.patch(path, headers=self.headers, json={'paper_price':'3,50'}).status_code, 200)
        self.db.scalar(select(Price).where(Price.priceable_id==1, Price.priceable_type=='App\\Paper')).amount = 99
        self.db.commit()
        response = self.client.patch(path, headers=self.headers, json={'title':'Unrelated'})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(Decimal(self.client.get(path).json()['item']['paper_price']), Decimal('3.50'))
        # Full editor save without an explicit override also preserves the snapshot.
        values = self.client.get(path).json()['item']
        values.pop('paper_price')
        self.assertEqual(self.client.patch(path, headers=self.headers, json=values).status_code, 200)
        self.assertEqual(Decimal(self.client.get(path).json()['item']['paper_price']), Decimal('3.50'))
        self.assertEqual(self.client.patch(path, headers=self.headers, json={'paper_id':2}).status_code, 200)
        self.assertEqual(Decimal(self.client.get(path).json()['item']['paper_price']), Decimal('9'))

    def test_missing_price_is_distinct_from_free_and_override(self):
        response = self.create(paper_id=3)
        self.assertEqual(response.status_code, 422)
        self.assertEqual(response.json()['error'], 'missing_blank_price')
        self.assertIsNone(self.db.scalar(select(Blank)))
        for identity, override in [(4, {}), (3, {'paper_price':0})]:
            response = self.create(paper_id=identity, **override)
            self.assertEqual(response.status_code, 200, response.text)
            item = self.db.get(Blank, response.json()['id'])
            self.assertEqual(item.paper_price, 0)

    def test_invalid_selection_and_price_do_not_mutate(self):
        for values in [{'paper_id':999}, {'paper_id':5}, {'paper_id':-1},
                       {'material_id':1}, {'paper_id':None,'material_id':2},
                       *({'paper_price':p} for p in [-1, '', None, True, 'NaN','Infinity','oops', '100000000'])]:
            response = self.create(**values)
            self.assertEqual(response.status_code, 422, (values,response.text))
            self.assertIsNone(self.db.scalar(select(Blank)))

    def test_order_and_blank_validation_rejects_new_orphans_and_bad_dates(self):
        order = self.db.get(Order, 10)
        before = (order.title, order.customer_id, order.bill_id, order.order_date)
        for payload in ({'customer_id': 99999}, {'bill_id': 99999}, {'user_id': 99999}, {'status_id': 99999}, {'order_date': 'not-a-date'}):
            response = self.client.put('/api/orders/10', headers=self.headers, json=payload)
            self.assertEqual(response.status_code, 422, (payload, response.text))
            self.db.expire_all()
            order = self.db.get(Order, 10)
            self.assertEqual((order.title, order.customer_id, order.bill_id, order.order_date), before)
        self.db.add_all([Printer(id=1, title='Press', production_poly=True), PrinterProcess(id=1, printer_id=1, title='Process')])
        self.db.commit()
        response = self.create(printer_id=99999)
        self.assertEqual(response.status_code, 422, response.text)
        response = self.create(printer_id=1, printer_process_id=99998)
        self.assertEqual(response.status_code, 422, response.text)
        self.assertIsNone(self.db.scalar(select(Blank)))

    def test_order_copy_rejects_new_orphan_references(self):
        for field in ('customer_id', 'bill_id', 'user_id', 'status_id'):
            response = self.client.post('/api/orders/10/copy', headers=self.headers,
                                        json={field: 99999})
            self.assertEqual(response.status_code, 422, (field, response.text))
            self.assertEqual(self.db.query(Order).count(), 2)

    def test_recalculate_malformed_historical_inputs_returns_422_without_writes(self):
        response = self.create()
        self.assertEqual(response.status_code, 200, response.text)
        blank = self.db.get(Blank, response.json()['id'])
        blank.details_per_sheet = 0
        blank.pages_per_sheet = 0
        blank.cost = Decimal('17.50')
        self.db.add_all([
            Afterprint(id=1, title='Malformed finish'),
            AfterprintStage(id=1, afterprint_id=1, title='Bad divisor', together=0),
            BlankAfterprint(blank_id=blank.id, afterprint_id=1, active=True, parameters='not serialized'),
        ])
        order = self.db.get(Order, 10)
        order.calc_details = 'historical bytes'
        self.db.commit()
        response = self.client.post('/api/orders/10/recalculate', headers=self.headers)
        self.assertEqual(response.status_code, 422, response.text)
        self.assertEqual(response.json()['error'], 'invalid_calculation_input')
        self.db.expire_all()
        self.assertEqual(self.db.get(Blank, blank.id).cost, Decimal('17.50'))
        self.assertEqual(self.db.get(Order, 10).calc_details, 'historical bytes')

    def test_wide_material_snapshot_and_replacement_override(self):
        response = self.client.post('/api/orders/11/blanks', headers=self.headers,
                                    json={'title':'Wide','material_id':1,'width':2,'height':3})
        self.assertEqual(response.status_code, 200, response.text)
        path = f'/api/orders/11/blanks/{response.json()["id"]}'
        self.assertEqual(Decimal(self.client.get(path).json()['item']['paper_price']), Decimal('12'))
        response = self.client.patch(path, headers=self.headers, json={'paper_price':5})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(Decimal(self.client.get(path).json()['item']['paper_price']), Decimal('5'))
        response = self.client.patch(path, headers=self.headers, json={'paper_id':1,'material_id':None})
        self.assertEqual(response.status_code, 422)
        self.assertEqual(Decimal(self.client.get(path).json()['item']['paper_price']), Decimal('5'))

    def test_current_price_currency_and_effective_date(self):
        self.db.add_all([
            Rate(actual_since=date(2020, 1, 1), usd=90, eur=100),
            Price(priceable_type='App\\Paper', priceable_id=2, amount=2, currency='USD',
                  actual_from=0, actual_since=date.today()),
            Price(priceable_type='App\\Paper', priceable_id=2, amount=999, currency='RUB',
                  actual_from=0, actual_since=date(2099, 1, 1)),
        ])
        self.db.commit()
        response = self.create(paper_id=2)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(self.db.get(Blank, response.json()['id']).paper_price, Decimal('180'))

    def test_historical_deleted_selection_and_override_survive_unrelated_edit(self):
        self.db.add(Blank(id=20, order_id=10, title='Historical', paper_id=5, paper_price=6))
        self.db.commit()
        path = '/api/orders/10/blanks/20'
        response = self.client.patch(path, headers=self.headers, json={'title':'Retained','paper_id':5})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(Decimal(self.client.get(path).json()['item']['paper_price']), Decimal('6'))
        response = self.client.patch(path, headers=self.headers, json={'paper_id':2,'paper_price':'4.25'})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(Decimal(self.client.get(path).json()['item']['paper_price']), Decimal('4.25'))