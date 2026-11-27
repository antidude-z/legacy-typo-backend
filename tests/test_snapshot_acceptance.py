"""F11 real-session acceptance on disposable SQLite or guarded MySQL."""
from datetime import date
from decimal import Decimal
from io import BytesIO

from pypdf import PdfReader

from app.models import (Order, Blank, Paper, PaperFormat, Printer, PrinterField,
    PrinterProcess, PrinterProcessStage, Price, Afterprint, AfterprintStage,
    AfterprintStageMaterial, BlankAfterprint, Material, Measure, Compile,
    CompileStage, CompileStageMaterial, OrderCompile, Report)
from app.php_serialization import loads, dumps
from tests.test_review_employee_authorization import EmployeeAuthorizationReviewTests


def seed_snapshot_order(db, order_id=89501):
    db.add_all([
        Order(id=order_id, title='F11 multi imposition', order_type='poly', status_id=1, printing=100),
        PaperFormat(id=89501, title='Large sheet', width=640, height=900),
        Paper(id=89501, title='F11 paper', format_id=89501, weight=80),
        Printer(id=89501, title='F11 press', production_poly=True),
        PrinterField(id=89501, printer_id=89501, paper_format_id=89501, pieces=2,
                     width=300, height=400, paper_width=320, paper_height=450),
        PrinterProcess(id=89501, title='F11 process', printer_id=89501, colors_front=1, colors_back=0),
        PrinterProcessStage(id=89501, title='F11 print stage', printer_process_id=89501,
                            together=1, colors=1, waste=1),
        Blank(id=89501, order_id=order_id, title='F11 blank', printer_id=89501,
              paper_id=89501, paper_price=2, different_details=2, details_per_sheet=1,
              details_per_blank=1, cutting=2),
        Measure(id=89501, title='F11 unit', short='F11-unit'),
        Material(id=89501, title='F11 finishing glue', measure_id=89501),
        Material(id=89502, title='F11 binding thread', measure_id=89501),
        Afterprint(id=89501, title='F11 finishing', production_poly=True),
        AfterprintStage(id=89501, afterprint_id=89501, title='F11 finish stage', together=1),
        AfterprintStageMaterial(afterprint_stage_id=89501, material_id=89501, quantity=1),
        BlankAfterprint(blank_id=89501, afterprint_id=89501, active=True, parameters=dumps({1: 1})),
        Compile(id=89501, title='F11 binding', fitting=0),
        CompileStage(id=89501, compile_id=89501, title='F11 bind stage', together=1),
        CompileStageMaterial(compile_stage_id=89501, material_id=89502, quantity=1),
        OrderCompile(order_id=order_id, compile_id=89501, quantity=1),
    ])
    for kind, identity, amount in [('PrinterProcessStage', 89501, 10), ('AfterprintStage', 89501, 2),
                                  ('Compile', 89501, 3), ('Material', 89501, 4), ('Material', 89502, 5)]:
        db.add(Price(priceable_type='App\\' + kind, priceable_id=identity, amount=amount,
                     actual_since=date(2020, 1, 1), actual_from=0, currency='RUB'))
    db.commit()


class SnapshotAcceptanceTests(EmployeeAuthorizationReviewTests):
    def test_api_roundtrip_passport_and_read_only_historical_adapter(self):
        self.grant('view_menu_orders', 'edit_orders')
        seed_snapshot_order(self.db)
        self.db.add(Report(id='order_passport', title='F11 passport', kind='pdf', program='ipc',
                           model='App\\Order', model_title='Order', format='A4', orientation='P'))
        self.db.commit()
        response = self.client.post('/api/orders/89501/recalculate', headers=self.headers)
        self.assertEqual(response.status_code, 200, response.text)
        result = response.json()
        detail = result['blanks']['89501']['details']
        self.assertEqual(len(detail['print_iterations']), 2)
        self.assertEqual(Decimal(result['components']['print']), 1020)
        self.assertEqual(detail['paper']['print_list_size'], '320x450')
        self.assertEqual(detail['components']['print'], result['components']['print'])
        self.assertEqual(detail['afterprint'][0]['steps'][0]['details']['payment_count'], '50')
        self.assertEqual(detail['afterprint'][0]['steps'][0]['details']['stages'][0]['materials'][0]['measure'], 'F11-unit')
        stored_bytes = self.db.get(Order, 89501).calc_details
        stored = loads(stored_bytes)
        self.assertEqual(stored['_snapshot_version'], 2)
        reopened = self.client.get('/api/orders/89501').json()['calculation']['snapshot']
        self.assertEqual(len(reopened['blanks']['89501']['details']['print_iterations']), 2)
        self.assertEqual(reopened['work_details']['compile'][0]['stages'][0]['materials']['89502']['measure'], 'F11-unit')
        pdf = self.client.get('/reports/order_passport/item/89501')
        self.assertEqual(pdf.status_code, 200, pdf.text if pdf.status_code != 200 else '')
        text = '\n'.join(page.extract_text() for page in PdfReader(BytesIO(pdf.content)).pages)
        for expected in ('320x450', 'F11 finishing glue', 'F11 binding thread', 'F11-unit'):
            self.assertIn(expected, text)
        self.assertEqual(self.db.get(Order, 89501).calc_details, stored_bytes)
        historical = dumps({'blanks': {89501: {'details': {'print': {0: {'stages': {}}, 1: {'stages': {}}}}}}})
        self.db.get(Order, 89501).calc_details = historical
        self.db.commit()
        adapted = self.client.get('/api/orders/89501').json()['calculation']['snapshot']
        self.assertEqual(len(adapted['blanks']['89501']['details']['print_iterations']), 2)
        self.assertEqual(adapted['source_snapshot_version'], 0)
        self.assertEqual(self.db.get(Order, 89501).calc_details, historical)