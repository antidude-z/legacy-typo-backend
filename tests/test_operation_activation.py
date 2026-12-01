"""F07 activation and historical markup defaults with real sessions."""
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import select

from app.infrastructure.models import Compile, Order, OrderMarkup, OtherWork, Prepress, Price, Redaction
from tests.test_review_employee_authorization import EmployeeAuthorizationReviewTests


class OperationActivationTests(EmployeeAuthorizationReviewTests):
    def setUp(self):
        super().setUp()
        self.grant('view_menu_orders', 'edit_orders', 'delete_orders')
        self.db.add_all([
            Order(id=10, title='Activation', order_type='book', status_id=1, printing=10),
            Prepress(id=1, title='Design'), Redaction(id=1, title='Editing'),
            Compile(id=1, title='Binding', production_book=True), OtherWork(id=1, title='Delivery'),
        ])
        for identity, kind in enumerate(['Prepress','Redaction','Compile','OtherWork'],1):
            self.db.add(Price(id=identity, priceable_type=f'App\\{kind}', priceable_id=1,
                              amount=4, currency='RUB', actual_since=date(2020,1,1), actual_from=0))
        self.db.commit()

    def test_each_operation_activates_and_contributes_preserving_percentage(self):
        for operation, foreign_key, component, base in [
            ('prepresses','prepress_id','design',8), ('redactions','redaction_id','redaction',8),
            ('compiles','compile_id','compile',80), ('others','other_work_id','other_works',8),
        ]:
            with self.subTest(operation=operation):
                row = OrderMarkup(order_id=10,markup_type=component,value=25,active=False)
                self.db.add(row); self.db.commit()
                response = self.client.post(f'/api/orders/10/{operation}',headers=self.headers,
                                            json={foreign_key:1,'quantity':2,'price_id':4 if operation=='others' else None})
                self.assertEqual(response.status_code,200,response.text)
                self.assertEqual(response.json()['markup']['type'],component)
                self.db.refresh(row)
                self.assertTrue(row.active)
                self.assertEqual(row.value,25)
                calculated = self.client.post('/api/orders/10/recalculate',headers=self.headers)
                self.assertEqual(calculated.status_code,200,calculated.text)
                self.assertEqual(Decimal(calculated.json()['markups'][component]['total']), Decimal(base)*Decimal('1.25'))
                row.active=False
                self.db.commit()
                response = self.client.patch(f'/api/orders/10/{operation}/{response.json()["id"]}',
                                              headers=self.headers,json={'quantity':3})
                self.assertEqual(response.status_code,200,response.text)
                self.db.refresh(row)
                self.assertTrue(row.active)
                self.assertEqual(row.value,25)

    def test_missing_historical_rows_upsert_and_default_reads_do_not_write(self):
        response = self.client.get('/api/orders/10')
        self.assertEqual(len(response.json()['markups']),9)
        self.assertIsNone(self.db.scalar(select(OrderMarkup)))
        response = self.client.post('/api/orders/10/prepresses',headers=self.headers,
                                    json={'prepress_id':1,'quantity':2})
        self.assertEqual(response.status_code,200,response.text)
        markup = self.db.scalar(select(OrderMarkup))
        self.assertEqual(markup.markup_type,'design')
        self.assertTrue(markup.active)
        self.assertEqual(markup.value,10)
        response = self.client.put('/api/orders/10',headers=self.headers,
                                   json={'markups':[{'type':'paper','value':35,'active':True}]})
        self.assertEqual(response.status_code,200,response.text)
        paper = self.db.scalar(select(OrderMarkup).where(OrderMarkup.markup_type=='paper'))
        self.assertEqual(paper.value,35)
        self.assertTrue(paper.active)

    def test_invalid_operation_does_not_activate_and_delete_does_not_deactivate(self):
        response = self.client.post('/api/orders/10/prepresses',headers=self.headers,
                                    json={'prepress_id':1,'quantity':-1})
        self.assertEqual(response.status_code,422)
        self.assertIsNone(self.db.scalar(select(OrderMarkup)))
        response = self.client.post('/api/orders/10/prepresses',headers=self.headers,
                                    json={'prepress_id':1,'quantity':2})
        path = f'/api/orders/10/prepresses/{response.json()["id"]}'
        self.assertEqual(self.client.delete(path,headers=self.headers).status_code,200)
        self.assertTrue(self.db.scalar(select(OrderMarkup)).active)

    def test_trashed_markup_is_not_modified_or_reused(self):
        old = OrderMarkup(order_id=10,markup_type='design',value=80,active=False,deleted_at=datetime(2020,1,1))
        self.db.add(old); self.db.commit()
        response = self.client.post('/api/orders/10/prepresses',headers=self.headers,
                                    json={'prepress_id':1,'quantity':2})
        self.assertEqual(response.status_code,200,response.text)
        self.db.refresh(old)
        self.assertFalse(old.active)
        self.assertEqual(old.value,80)
        current = self.db.scalar(select(OrderMarkup).where(OrderMarkup.deleted_at.is_(None)))
        self.assertTrue(current.active)
        self.assertEqual(current.value,10)