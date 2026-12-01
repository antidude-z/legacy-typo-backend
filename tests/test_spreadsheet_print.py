"""F15: inspect emitted BIFF records and evaluated built-in print names."""
from io import BytesIO
from struct import unpack_from
from types import SimpleNamespace
import unittest

import xlrd
from xlrd.compdoc import CompDoc

from app.shared.reports import build_design_xls, build_economy_xls, build_payment_xls
from app.shared.spreadsheet_print import ReportWorkbook, apply_report_print
from tests import test_reports as fixtures


def biff_records(content):
    stream = CompDoc(content).get_named_stream('Workbook')
    offset = 0
    while offset + 4 <= len(stream):
        opcode, size = unpack_from('<HH', stream, offset)
        if opcode == 0 and size == 0:
            break
        yield opcode, stream[offset + 4:offset + 4 + size]
        offset += 4 + size


class SpreadsheetPrintTests(unittest.TestCase):
    def test_all_builders_emit_paper_orientation_scaling_ranges_and_titles(self):
        order = SimpleNamespace(id=1, title='Synthetic', order_type='poly', printing=10,
                                volume=1, format='A4', total=100, manager=None, customer=None,
                                bill=None, order_date=None, deadline=None)
        bill = SimpleNamespace(number='PRINT', bill_date=None)
        actor = SimpleNamespace(surname='', name='Operator', phone='')
        for paper, code in (('A3', 8), ('A4', 9)):
            for orientation in ('P', 'L'):
                for kind in ('economy', 'wide', 'design', 'payment'):
                    with self.subTest(paper=paper, orientation=orientation, kind=kind):
                        report = SimpleNamespace(id='order_economy_wide' if kind == 'wide' else 'order_' + kind,
                                                 title='Print report', format=paper, orientation=orientation)
                        if kind in ('economy', 'wide'):
                            content = build_economy_xls(order, report, {})
                            repeat = (0, 4)
                        elif kind == 'design':
                            content = build_design_xls(order, report, [], {})
                            repeat = (0, 1)
                        else:
                            content = build_payment_xls(bill, report, [order] * 90, {}, actor)
                            repeat = (19, 20)  # includes missing-requisites warning row
                        book = xlrd.open_workbook(file_contents=content)
                        sheet = book.sheet_by_index(0)
                        area = book.name_map['print_area'][0]
                        self.assertEqual(area.scope, 0)
                        self.assertEqual(area.area2d(clipped=False)[1:], (0, sheet.nrows, 0, 8))
                        titles = book.name_map['print_titles'][0]
                        self.assertEqual(titles.area2d(clipped=False)[1:], (*repeat, 0, 256))
                        records = dict(biff_records(content))
                        setup = unpack_from('<6H', records[0xA1])
                        self.assertEqual(setup[0], code)
                        self.assertEqual(setup[3:5], (1, 0))
                        self.assertEqual(bool(setup[5] & 2), orientation == 'P')
                        self.assertTrue(unpack_from('<H', records[0x81])[0] & 0x100)
                        self.assertEqual(unpack_from('<d', records[0x26])[0], 0.5)
                        self.assertEqual(unpack_from('<d', records[0x28])[0], 0.75)

    def test_multiple_sheets_repeat_save_and_invalid_settings(self):
        book = ReportWorkbook()
        for index in range(2):
            sheet = book.add_sheet(f"Sheet {index}'s")
            sheet.write(0, 0, 'Header')
            sheet.write(8, 7, 'Last cell')
            apply_report_print(book, sheet, SimpleNamespace(format='A4', orientation='P'), 8, (0, 0))
        for _ in range(2):
            output = BytesIO()
            book.save(output)
            result = xlrd.open_workbook(file_contents=output.getvalue())
            self.assertEqual([name.scope for name in result.name_map['print_area']], [0, 1])
            for name in result.name_map['print_area']:
                self.assertEqual(name.area2d(clipped=False)[1:], (0, 9, 0, 8))
        for paper, orientation in (('A5', 'P'), ('A4', 'bad')):
            with self.assertRaisesRegex(Exception, 'Неподдерживаемый'):
                apply_report_print(book, sheet, SimpleNamespace(format=paper, orientation=orientation), 8, (0, 0))


class SpreadsheetPrintRouteTests(unittest.TestCase):
    setUp = fixtures.ReportTests.setUp
    tearDown = fixtures.ReportTests.tearDown
    seed = fixtures.ReportTests.seed

    def test_saved_settings_reach_export_and_xlsx_is_not_advertised(self):
        from app.infrastructure.models import Report
        self.seed()
        for paper, orientation in (('A3', 'L'), ('A4', 'P')):
            response = self.client.patch('/api/report-settings/order_economy', json={
                'title': 'Economy', 'format': paper, 'orientation': orientation})
            self.assertEqual(response.status_code, 200)
            response = self.client.get('/reports/order_economy/item/1')
            self.assertEqual(response.status_code, 200)
            setup = unpack_from('<6H', dict(biff_records(response.content))[0xA1])
            self.assertEqual(setup[0], {'A3': 8, 'A4': 9}[paper])
            self.assertEqual(bool(setup[5] & 2), orientation == 'P')
        report = self.db.get(Report, 'order_economy')
        report.kind = 'xlsx'
        self.db.commit()
        actions = self.client.get('/api/reports/for/orders/1').json()['items']
        self.assertFalse(next(row for row in actions if row['id'] == report.id)['available'])
        for method in ('GET', 'POST'):
            response = self.client.request(method, '/reports/order_economy/item/1')
            self.assertEqual(response.status_code, 501)
            self.assertNotEqual(response.headers.get('content-type'), 'application/vnd.ms-excel')