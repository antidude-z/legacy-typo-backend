"""Phase 2 integrated workflows: real sessions, synthetic data, exact values."""
from datetime import date
from decimal import Decimal
from io import BytesIO

from pypdf import PdfReader
import xlrd

from app.infrastructure.models import (Afterprint, AfterprintStage, Bill, Blank, Compile, Customer,
    Material, Order, OrderStatus, Paper, Prepress, Price, Printer,
    PrinterProcess, PrinterProcessStage, Rate, Redaction, Report)
from app.orders.orders import calculation_input_errors, resolve_price
from tests.test_review_employee_authorization import EmployeeAuthorizationReviewTests


class BookScenarioTests(EmployeeAuthorizationReviewTests):
    def test_complete_book_entry_copy_lifecycle_and_artifacts(self):
        self.grant('view_menu_orders', 'edit_orders', 'delete_orders', 'view_trashed', 'restore_trashed')
        self.db.add_all([
            OrderStatus(id=1, title='Draft', sequence=1), Customer(id=92001, title='SC03 customer'),
            Bill(id=92001, number='SC03 bill', amount=5000),
            Paper(id=92001, title='SC03 paper', weight=80),
            Prepress(id=92001, title='SC03 design'), Redaction(id=92001, title='SC03 redaction'),
            Compile(id=92001, title='SC03 binding', production_book=True),
            Afterprint(id=92001, title='SC03 finishing', production_book=True),
            AfterprintStage(id=92001, afterprint_id=92001, title='SC03 cut', together=1),
        ])
        for kind, amount in [('Paper', 7), ('Prepress', 4), ('Redaction', 3), ('Compile', 2), ('AfterprintStage', 1)]:
            self.db.add(Price(priceable_type='App\\' + kind, priceable_id=92001,
                              amount=amount, currency='RUB', actual_since=date(2000, 1, 1)))
        for identity, kind in [('order_transcript', 'html'), ('order_passport', 'pdf'),
                               ('order_economy', 'xls'), ('order_design', 'xls')]:
            self.db.add(Report(id=identity, title=identity, kind=kind, model='App\\Order', program='ipc', format='A4', orientation='P'))
        self.db.commit()
        created = self.client.post('/api/orders/add/book', headers=self.headers,
                                   data={'order_title': 'SC03 complete book', 'order_printing': 10, 'order_total': '5000', 'order_volume': '16'})
        self.assertEqual(created.status_code, 200, created.text)
        order_id = created.json()['id']
        path = f'/api/orders/{order_id}'
        saved = self.client.put(path, headers=self.headers, json={
            'customer_id': 92001, 'bill_id': 92001, 'user_id': self.actor.id,
            'order_date': '2024-01-02', 'deadline': '2024-02-03', 'comment': 'SC03 production instructions'})
        self.assertEqual(saved.status_code, 200, saved.text)
        blank_ids = []
        for title, imposition in [('SC03 cover', {'details_per_sheet': 1}),
                                   ('SC03 pages', {'pages_per_sheet': 2, 'details_per_sheet': 0})]:
            response = self.client.post(path + '/blanks', headers=self.headers, json={
                'title': title, 'paper_id': 92001, 'colors_front': 4, 'colors_back': 4,
                'details_per_blank': 1, 'different_details': 1, 'cutting': 1,
                'comments': 'SC03 blank instructions', **imposition})
            self.assertEqual(response.status_code, 200, response.text)
            blank_ids.append(response.json()['id'])
        for operation, values in [('prepresses', {'prepress_id': 92001, 'quantity': 2}),
                                  ('redactions', {'redaction_id': 92001, 'quantity': 3}),
                                  ('compiles', {'compile_id': 92001, 'quantity': 1}),
                                  ('others', {'title': 'SC03 courier', 'amount': '5', 'currency': 'RUB', 'quantity': 2})]:
            response = self.client.post(path + '/' + operation, headers=self.headers, json=values)
            self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(self.client.put(path, headers=self.headers,
            json={'markups': [{'type': 'paper', 'value': 20, 'active': True}]}).status_code, 200)
        response = self.client.post(path + '/recalculate', headers=self.headers)
        self.assertEqual(response.status_code, 200, response.text)
        result = response.json()
        # 10 cover sheets + ceil(10/2)=5 page sheets, each at stored RUB 7.
        for component, expected in [('paper', 105), ('design', 8), ('redaction', 9), ('compile', 20), ('other_works', 10)]:
            self.assertEqual(Decimal(result['components'][component]), expected)
        self.assertEqual(Decimal(result['result']), Decimal('177.7'))
        detail = self.client.get(path).json()['order']
        self.assertEqual(detail['volume'], '16')
        self.assertEqual(detail['bill_id'], 92001)
        self.assertEqual(detail['customer_id'], 92001)
        self.assertEqual(Decimal(detail['total']), 5000)
        pdf = self.client.get(f'/reports/order_passport/item/{order_id}')
        self.assertEqual(pdf.status_code, 200)
        text = '\n'.join(page.extract_text() for page in PdfReader(BytesIO(pdf.content)).pages)
        for expected in ('SC03 cover', 'SC03 pages', 'SC03 production instructions', 'SC03 blank instructions'):
            self.assertIn(expected, text)
        for kind in ('order_economy', 'order_design'):
            exported = self.client.get(f'/reports/{kind}/item/{order_id}')
            self.assertEqual(exported.status_code, 200, exported.text if exported.status_code != 200 else '')
            workbook = xlrd.open_workbook(file_contents=exported.content)
            self.assertGreater(workbook.sheet_by_index(0).nrows, 5)
        self.assertEqual(self.client.get(f'/reports/order_transcript/item/{order_id}').status_code, 200)
        copied = self.client.post(path + '/copy', headers=self.headers, json={'title': 'SC03 independent copy'})
        self.assertEqual(copied.status_code, 200, copied.text)
        copy_id = copied.json()['id']
        self.assertEqual(self.client.put(f'/api/orders/{copy_id}', headers=self.headers, json={'total': '6000'}).status_code, 200)
        self.assertEqual(self.db.get(Order, order_id).total, 5000)
        blank_path = path + f'/blanks/{blank_ids[0]}'
        self.assertEqual(self.client.delete(blank_path, headers=self.headers).status_code, 200)
        self.assertEqual(self.client.post(blank_path + '/restore', headers=self.headers).status_code, 200)
        self.assertIsNone(self.db.get(Blank, blank_ids[0]).deleted_at)


class WideScenarioTests(EmployeeAuthorizationReviewTests):
    def test_historical_wide_dimension_diagnostics_cover_each_field(self):
        order = Order(id=93003, title='Historical diagnostics', order_type='wide',
                      status_id=1, printing=2, width=2, height=1)
        blank = Blank(id=93003, order_id=93003, title='Historical blank', width=2, height=1)
        self.db.add_all([order, blank])
        self.db.commit()
        for row, prefix in ((order, 'order'), (blank, 'blank:93003')):
            for field in ('width', 'height'):
                original = getattr(row, field)
                for invalid in (None, 0, -1):
                    setattr(row, field, invalid)
                    self.assertIn(f'{prefix}.{field} must be positive', calculation_input_errors(self.db, order))
                setattr(row, field, original)

    def test_historical_zero_dimensions_are_readable_but_recalculation_is_rejected(self):
        self.grant('view_menu_orders', 'edit_orders')
        order = Order(id=93002, title='SC05 historical zero dimensions', order_type='wide',
                      status_id=1, printing=2, width=0, height=1, calc_details='old snapshot')
        blank = Blank(id=93002, order_id=93002, title='SC05 malformed blank',
                      width=0, height=1, paper_price=4, cost=17)
        self.db.add_all([order, blank])
        self.db.commit()
        self.assertEqual(self.client.get('/api/orders/93002').status_code, 200)
        before = self.snapshot()
        for path in ('/api/orders/93002/recalculate', '/api/orders/93002/blanks/93002/recalculate'):
            response = self.client.post(path, headers=self.headers)
            self.assertEqual(response.status_code, 422, response.text)
            self.assertEqual(response.json()['error'], 'invalid_calculation_input')
            self.assertEqual(self.snapshot(), before)

    def test_wide_entry_reopen_dimensions_currency_reports_and_invalid_input(self):
        self.grant('view_menu_orders', 'edit_orders')
        self.db.add_all([
            OrderStatus(id=1, title='Draft', sequence=1), Material(id=93001, title='SC05 vinyl', production_wide=True),
            Printer(id=93001, title='SC05 wide press', production_wide=True),
            PrinterProcess(id=93001, printer_id=93001, title='SC05 process'),
            PrinterProcessStage(id=93001, printer_process_id=93001, title='SC05 print stage', together=1, waste=1),
            Rate(usd=100, eur=125, actual_since=date(2000, 1, 1)),
            Price(priceable_type='App\\Material', priceable_id=93001, amount=4, currency='RUB', actual_since=date(2000, 1, 1)),
            Price(priceable_type='App\\PrinterProcessStage', priceable_id=93001, amount=2, currency='USD', actual_since=date(2000, 1, 1)),
        ])
        for identity, kind in [('order_passport_wide', 'pdf'), ('order_economy_wide', 'xls')]:
            self.db.add(Report(id=identity, title=identity, kind=kind, model='App\\Order', program='ipc', format='A4', orientation='P'))
        self.db.commit()
        created = self.client.post('/api/orders/add/wide', headers=self.headers,
            data={'order_title': 'SC05 wide', 'order_printing': 2, 'order_width': '2', 'order_height': '1.5', 'order_total': '3000'})
        self.assertEqual(created.status_code, 200, created.text)
        order_id = created.json()['id']
        path = f'/api/orders/{order_id}'
        payload = {'title': 'SC05 banner', 'material_id': 93001, 'printer_id': 93001,
                   'printer_process_id': 93001, 'width': '2', 'height': '1.5', 'comments': 'SC05 hem all edges'}
        response = self.client.post(path + '/blanks', headers=self.headers, json=payload)
        self.assertEqual(response.status_code, 200, response.text)
        blank_id = response.json()['id']
        self.assertEqual(self.client.put(path, headers=self.headers, json={'markups': [
            {'type': component, 'value': 0, 'active': True} for component in ('paper', 'print')]}).status_code, 200)
        response = self.client.post(path + '/recalculate', headers=self.headers)
        self.assertEqual(response.status_code, 200, response.text)
        result = response.json()
        self.assertEqual(Decimal(result['components']['print']), 1800)
        self.assertEqual(Decimal(result['components']['paper']), 36)
        self.assertEqual(Decimal(result['result']), 1836)
        self.assertEqual(Decimal(self.client.get(path).json()['order']['volume']), 3)
        blank_path = path + f'/blanks/{blank_id}'
        for field in ('width', 'height'):
            before = self.snapshot()
            response = self.client.patch(blank_path, headers=self.headers, json={**payload, field: 0})
            self.assertEqual(response.status_code, 422, response.text)
            self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.client.patch(blank_path, headers=self.headers, json={**payload, 'width': '3'}).status_code, 200)
        self.assertEqual(self.client.put(path, headers=self.headers, json={'width': '3', 'height': '1.5'}).status_code, 200)
        result = self.client.post(path + '/recalculate', headers=self.headers).json()
        self.assertEqual(Decimal(result['components']['print']), 2800)  # ceil(3 * 4.5) * RUB 200
        self.assertEqual(Decimal(result['components']['paper']), 54)
        pdf = self.client.get(f'/reports/order_passport_wide/item/{order_id}')
        self.assertEqual(pdf.status_code, 200)
        text = '\n'.join(page.extract_text() for page in PdfReader(BytesIO(pdf.content)).pages)
        self.assertIn('SC05 hem all edges', text)
        self.assertIn('SC05 vinyl', text)
        xls = self.client.get(f'/reports/order_economy_wide/item/{order_id}')
        self.assertEqual(xls.status_code, 200)
        cells = xlrd.open_workbook(file_contents=xls.content).sheet_by_index(0)._cell_values
        self.assertTrue(any(2854 in row for row in cells))


class PriceScenarioTests(EmployeeAuthorizationReviewTests):
    def test_equal_threshold_date_ties_choose_highest_id(self):
        self.db.add(Paper(id=94001, title='SC06 deterministic tie'))
        for identity, amount in [(94001, 7), (94002, 9)]:
            self.db.add(Price(id=identity, priceable_type='App\\Paper', priceable_id=94001,
                              amount=amount, currency='RUB', actual_from=10, actual_since=date(2024, 1, 1)))
        self.db.commit()
        # User-approved SC06-D01 policy: newest ID breaks exact ties only.
        for _ in range(3):
            result = resolve_price(self.db, 'App\\Paper', 94001, 10, date(2024, 1, 1))
            self.assertEqual(result['price_id'], 94002)
            self.assertEqual(result['amount'], 9)
