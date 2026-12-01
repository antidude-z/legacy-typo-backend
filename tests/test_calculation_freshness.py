"""F06 snapshot freshness without rewriting historical calculations on reads."""
from decimal import Decimal

from app.infrastructure.models import Blank, OrderMarkup, Report
from app.orders.orders import calculation_freshness, calculate_order
from tests.test_blank_price_snapshot import BlankPriceSnapshotTests


class CalculationFreshnessTests(BlankPriceSnapshotTests):
    def test_invalid_form_is_rejected_before_order_changes(self):
        from app.infrastructure.models import Order
        for payload in [{'printing':0}, {'printing':'bad'}, {'order_date':'bad'},
                        {'total':'NaN'}, {'markups':[{'type':'paper','value':'NaN'}]}]:
            response = self.client.put('/api/orders/10',headers=self.headers,json={'title':'Must not save',**payload})
            self.assertEqual(response.status_code,422,response.text)
            self.db.expire_all()
            self.assertEqual(self.db.get(Order,10).title,'Price test')

    def test_save_calculate_current_inputs_and_stale_report_denial(self):
        response = self.create()
        self.assertEqual(response.status_code, 200, response.text)
        self.db.add(OrderMarkup(order_id=10, markup_type='paper', value=0, active=True))
        self.db.add(Report(id='order_transcript', title='Transcript', model='App\\Order', kind='html', program='ipc'))
        self.db.commit()
        response = self.client.put('/api/orders/10', headers=self.headers, json={
            'printing':200, 'markups':[{'type':'paper','value':25,'active':True}]})
        self.assertEqual(response.status_code, 200, response.text)
        response = self.client.post('/api/orders/10/recalculate', headers=self.headers)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(Decimal(response.json()['markups']['paper']['total']), Decimal('1750'))
        self.assertEqual(self.client.get('/api/orders/10').json()['calculation']['freshness'], 'current')
        self.assertEqual(self.client.get('/reports/order_transcript/item/10').status_code, 200)
        self.assertEqual(self.client.put('/api/orders/10',headers=self.headers,json={'printing':300}).status_code,200)
        self.assertEqual(self.client.get('/api/orders/10').json()['calculation']['freshness'], 'stale')
        self.assertEqual(self.client.get('/reports/order_transcript/item/10').status_code, 409)
        self.assertEqual(self.client.post('/api/orders/10/recalculate',headers=self.headers).status_code,200)
        self.assertEqual(self.client.get('/api/orders/10').json()['calculation']['freshness'], 'current')
        self.assertEqual(self.client.get('/reports/order_transcript/item/10').status_code,200)

    def test_child_change_and_historical_reads(self):
        from app.infrastructure.models import Order
        order = self.db.get(Order,10)
        order.calc_details = 'a:1:{s:8:"printing";i:100;}'
        self.db.commit()
        original = order.calc_details
        response = self.client.get('/api/orders/10')
        self.assertEqual(response.json()['calculation']['freshness'], 'historical_unknown')
        self.db.refresh(order)
        self.assertEqual(order.calc_details,original)
        calculate_order(self.db,order)
        self.assertEqual(calculation_freshness(self.db,order),'current')
        self.assertEqual(self.create().status_code,200)
        self.db.refresh(order)
        self.assertEqual(calculation_freshness(self.db,order),'stale')