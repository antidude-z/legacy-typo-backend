"""F09 real-session eligibility, preservation and concurrent claim regressions."""
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from app.infrastructure.db import Base, get_db
from app.main import app
from app.infrastructure.models import Bill, Order, Payroll, PayrollOrder
from app.accounting.payroll_safety import duplicate_claims
from tests.test_review_employee_authorization import EmployeeAuthorizationReviewTests


class PayrollClaimTests(EmployeeAuthorizationReviewTests):
    def setUp(self):
        super().setUp()
        self.grant('view_menu_reports_payrolls', 'edit_reports_payrolls')
        self.db.add(Bill(id=30, number='Backlog', paid=True, closed=True, filed=True, amount=100))
        self.db.add(Order(id=40, title='Old eligible order', status_id=1, order_type='poly',
                          user_id=self.target.id, bill_id=30, total=100, printing=10,
                          order_date=date(2020, 1, 1)))
        self.db.commit()

    def create(self, month=1):
        response = self.client.post('/api/reports/payrolls', headers=self.headers,
                                    json={'manager_id': self.target.id, 'year': 2026, 'month': month})
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()['id']

    def test_paid_and_unpaid_claims_block_new_period_and_backlog_remains_eligible(self):
        first = self.create()
        self.assertEqual(self.create(), first)
        claim = self.db.scalar(select(PayrollOrder))
        self.assertEqual(claim.order_id, 40)
        second = self.create(2)
        self.assertEqual(self.client.get(f'/api/reports/payrolls/{second}').json()['item']['orders'], [])
        response = self.client.patch(f'/api/reports/payrolls/{first}', headers=self.headers,
                                    json={'status': 'paid', 'markups': {}, 'salary': 10})
        self.assertEqual(response.status_code, 200)
        third = self.create(3)
        self.assertEqual(self.client.get(f'/api/reports/payrolls/{third}').json()['item']['orders'], [])
        before = [tuple(row) for row in self.db.execute(select(PayrollOrder)).all()]
        self.assertEqual(self.client.get(f'/reports/payrolls/{first}/export').status_code, 200)
        self.assertEqual(before, [tuple(row) for row in self.db.execute(select(PayrollOrder)).all()])
        self.assertEqual(duplicate_claims(self.db), [])

    def test_current_rows_refresh_keep_percent_and_release_ineligible_claims(self):
        first = self.create()
        claim = self.db.scalar(select(PayrollOrder))
        claim.percent = 7
        self.db.get(Order, 40).total = 200
        self.db.commit()
        item = self.client.get(f'/api/reports/payrolls/{first}').json()['item']['orders'][0]
        self.assertEqual(float(item['percent']), 7)
        self.assertEqual(float(item['salary']), 14)
        self.db.get(Bill, 30).paid = False
        self.db.commit()
        self.assertEqual(self.client.get(f'/api/reports/payrolls/{first}').json()['item']['orders'], [])
        self.db.get(Bill, 30).paid = True
        self.db.commit()
        second = self.create(2)
        self.assertEqual(len(self.client.get(f'/api/reports/payrolls/{second}').json()['item']['orders']), 1)

    def test_historical_duplicate_audit_and_draft_refusal_preserve_paid_snapshot(self):
        first = self.create()
        paid = Payroll(user_id=self.target.id, period=date(2025, 12, 1), status='paid', salary=99)
        self.db.add(paid); self.db.flush()
        self.db.add(PayrollOrder(payroll_id=paid.id, order_id=40, title='Paid snapshot', total=55, salary=4))
        self.db.commit()
        before = self.snapshot()
        audit = duplicate_claims(self.db)
        self.assertEqual(audit[0]['order_id'], 40)
        self.assertEqual(len(audit[0]['assignments']), 2)
        for method, path, payload in [
            ('GET', f'/api/reports/payrolls/{first}', None),
            ('GET', f'/reports/payrolls/{first}/export', None),
            ('PATCH', f'/api/reports/payrolls/{first}', {'status': 'paid'}),
        ]:
            self.assertEqual(self.client.request(method, path, headers=self.headers, json=payload).status_code, 409)
            self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.client.get(f'/reports/payrolls/{paid.id}/export').status_code, 200)
        self.assertEqual(self.snapshot(), before)
        self.create(2)
        self.assertEqual(len(duplicate_claims(self.db)[0]['assignments']), 2)

    def test_concurrent_creates_claim_once_and_reuse_same_period(self):
        manager_id = self.target.id
        self.db.rollback()
        with TemporaryDirectory(prefix='typography-f09-test-') as temporary:
            engine = self.engine if self.mysql else create_engine(
                'sqlite:///' + (Path(temporary) / 'claims-test.db').as_posix(),
                connect_args={'check_same_thread': False})
            if not self.mysql:
                Base.metadata.create_all(engine)
                with engine.begin() as connection:
                    for table in Base.metadata.sorted_tables:
                        rows = [dict(row) for row in self.db.execute(select(table)).mappings()]
                        if rows:
                            connection.execute(table.insert(), rows)
            previous = app.dependency_overrides[get_db]
            def database():
                with Session(engine) as db:
                    yield db
            app.dependency_overrides[get_db] = database
            try:
                for months in ((1, 2), (3, 3)):
                    barrier = Barrier(2)
                    cookies = dict(self.client.cookies)
                    def request(month):
                        client = TestClient(app, follow_redirects=False)
                        try:
                            client.cookies.update(cookies)
                            barrier.wait(timeout=10)
                            response = client.post('/api/reports/payrolls', headers=self.headers,
                                json={'manager_id': manager_id, 'year': 2026, 'month': month})
                            return response.status_code, response.json()
                        finally:
                            client.close()
                    with ThreadPoolExecutor(max_workers=2) as pool:
                        results = list(pool.map(request, months))
                    self.assertEqual([code for code, _ in results], [200, 200], results)
                    if months[0] == months[1]:
                        self.assertEqual(results[0][1]['id'], results[1][1]['id'])
                    with Session(engine) as db:
                        self.assertEqual(len(db.scalars(select(PayrollOrder)).all()), 1)
                        self.assertEqual(duplicate_claims(db), [])
                # Two pre-existing empty drafts can also race via detail/export refresh.
                with Session(engine) as db:
                    db.query(PayrollOrder).delete()
                    drafts = db.scalars(select(Payroll).order_by(Payroll.id).limit(2)).all()
                    identities = [row.id for row in drafts]
                    db.commit()
                barrier = Barrier(2)
                def refresh(index):
                    client = TestClient(app, follow_redirects=False)
                    try:
                        client.cookies.update(cookies)
                        barrier.wait(timeout=10)
                        path = (f'/api/reports/payrolls/{identities[index]}' if index == 0
                                else f'/reports/payrolls/{identities[index]}/export')
                        return client.get(path).status_code
                    finally:
                        client.close()
                with ThreadPoolExecutor(max_workers=2) as pool:
                    self.assertEqual(list(pool.map(refresh, (0, 1))), [200, 200])
                with Session(engine) as db:
                    self.assertEqual(len(db.scalars(select(PayrollOrder)).all()), 1)
                    self.assertEqual(duplicate_claims(db), [])
            finally:
                app.dependency_overrides[get_db] = previous
                if not self.mysql:
                    engine.dispose()
