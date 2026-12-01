"""F14 synthetic requisites; these are not accounting-approved bank details."""
from datetime import datetime
from io import BytesIO
import unittest

import xlrd
from sqlalchemy import select

from app.infrastructure.models import ReportParam
from app.accounting.payment_requisites import PAYMENT_ALIASES
from tests import test_review_report_authorization as fixtures


class PaymentRequisitesTests(unittest.TestCase):
    mysql = False
    setUp = fixtures.ReportAuthorizationReviewTests.setUp
    tearDown = fixtures.ReportAuthorizationReviewTests.tearDown
    grant = fixtures.ReportAuthorizationReviewTests.grant
    snapshot = fixtures.ReportAuthorizationReviewTests.snapshot

    def payload(self):
        return {'title': 'Payment', 'format': 'A4', 'orientation': 'P',
                'payment_requisites': {alias: f'00 synthetic {alias}\nSecond line' for alias in PAYMENT_ALIASES}}

    def configure(self):
        self.grant('view_menu_options_reports', 'view_accounting_bills')
        payload = self.payload()
        response = self.client.patch('/api/report-settings/order_payment', json=payload, headers=self.headers)
        self.assertEqual(response.status_code, 200, response.text)
        return payload

    def workbook(self, response):
        self.assertEqual(response.status_code, 200, response.text[:100] if response.status_code != 200 else '')
        return xlrd.open_workbook(file_contents=response.content).sheet_by_index(0)

    def test_settings_roundtrip_get_post_exports_and_no_read_writes(self):
        payload = self.configure()
        for _ in range(2):
            self.assertEqual(self.client.patch('/api/report-settings/order_payment', json=payload, headers=self.headers).status_code, 200)
        rows = self.db.scalars(select(ReportParam).where(ReportParam.report_id == 'order_payment')).all()
        self.assertEqual(len(rows), 21)  # 20 requisites plus original boss signatory
        detail = self.client.get('/api/report-settings/order_payment').json()
        self.assertEqual(detail['item']['payment_requisites'], payload['payment_requisites'])
        before = self.snapshot()
        for method in ('GET', 'POST'):
            sheet = self.workbook(self.client.request(method, '/reports/order_payment/item/51', headers=self.headers))
            cells = [cell for row in sheet._cell_values for cell in row if isinstance(cell, str)]
            for value in payload['payment_requisites'].values():
                self.assertTrue(any(value in cell for cell in cells), value)
            self.assertIn('Hidden signatory', cells)
            self.assertFalse(any('НЕ ДЛЯ ОПЛАТЫ' in cell for cell in cells))
            self.assertEqual(self.snapshot(), before)

    def test_missing_and_deleted_requisites_are_explicit_not_legacy_defaults(self):
        self.grant('view_accounting_bills')
        before = self.snapshot()
        sheet = self.workbook(self.client.get('/reports/order_payment/item/51'))
        text = '\n'.join(str(cell) for row in sheet._cell_values for cell in row)
        self.assertIn('НЕ ДЛЯ ОПЛАТЫ', text)
        self.assertIn('НЕ ЗАПОЛНЕНО', text)
        self.assertNotIn('30626НИНЖ70', text)
        self.assertEqual(self.snapshot(), before)
        self.configure()
        row = self.db.scalar(select(ReportParam).where(ReportParam.alias == 'recipient_bik'))
        row.deleted_at = datetime(2026, 1, 1)
        self.db.commit()
        sheet = self.workbook(self.client.get('/reports/order_payment/item/51'))
        self.assertTrue(any('НЕ ДЛЯ ОПЛАТЫ' in str(cell) for values in sheet._cell_values for cell in values))

    def test_invalid_and_unauthorized_settings_do_not_write(self):
        payload = self.payload()
        before = self.snapshot()
        self.assertEqual(self.client.patch('/api/report-settings/order_payment', json=payload, headers=self.headers).status_code, 403)
        self.assertEqual(self.snapshot(), before)
        self.grant('view_menu_options_reports')
        before = self.snapshot()
        for bad in ({}, {'unknown': 'x'}, {**payload['payment_requisites'], 'recipient_bik': 123},
                    {**payload['payment_requisites'], 'recipient_bik': 'x' * 2001}):
            response = self.client.patch('/api/report-settings/order_payment', json={**payload, 'payment_requisites': bad}, headers=self.headers)
            self.assertEqual(response.status_code, 422, response.text)
            self.assertEqual(self.snapshot(), before)

    def test_duplicate_configuration_fails_before_writes(self):
        payload = self.configure()
        self.db.add(ReportParam(report_id='order_payment', alias='recipient_bik', title='Duplicate', value='Other'))
        self.db.commit()
        before = self.snapshot()
        response = self.client.patch('/api/report-settings/order_payment', json=payload, headers=self.headers)
        self.assertEqual(response.status_code, 409)
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.client.get('/reports/order_payment/item/51').status_code, 409)
        self.assertEqual(self.snapshot(), before)

    def test_scoped_parameter_editor_validates_and_exports_requisites(self):
        self.configure()
        row = self.db.scalar(select(ReportParam).where(ReportParam.alias == 'recipient_bik'))
        path = f'/api/report-settings/order_payment/params/{row.id}'
        before = self.snapshot()
        response = self.client.patch(path, json={'title': row.title, 'value': 'x' * 2001}, headers=self.headers)
        self.assertEqual(response.status_code, 422)
        self.assertEqual(self.snapshot(), before)
        response = self.client.patch(path, json={'title': row.title, 'value': '001234567'}, headers=self.headers)
        self.assertEqual(response.status_code, 200)
        sheet = self.workbook(self.client.get('/reports/order_payment/item/51'))
        self.assertTrue(any('БИК: 001234567' == cell for values in sheet._cell_values for cell in values))