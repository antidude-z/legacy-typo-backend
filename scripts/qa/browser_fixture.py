"""Create a fresh browser-only SQLite fixture; never uses the configured DB."""
from pathlib import Path
import os
import argparse
import bcrypt
from sqlalchemy import create_engine, select
from app.infrastructure.bootstrap import initialize_database
from app.infrastructure.models import User, Role, Permission, Prepress, Bill, Customer, Payroll
from sqlalchemy.orm import Session
from app.infrastructure.mysql_test_guard import verify_test_database


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mysql-clone', action='store_true')
    args = parser.parse_args()
    if args.mysql_clone:
        url = os.environ['MYSQL_TEST_URL']
        verify_test_database(url)
        engine = create_engine(url)
    else:
        target = Path('data/browser-e2e.db').resolve()
        target.parent.mkdir(exist_ok=True)
        if target.exists():
            target.unlink()
        engine = create_engine('sqlite:///' + target.as_posix())
    initialize_database(engine)
    with Session(engine) as db:
        role = Role(title='Browser QA', permissions=db.scalars(select(Permission)).all())
        reader = Role(title='Browser Orders reader', permissions=[db.get(Permission, 'view_menu_orders')])
        catalog_reader = Role(title='Browser work catalog reader', permissions=[
            db.get(Permission, f'view_menu_references_{kind}') for kind in ('prepresses', 'redactions')])
        profile_editor = Role(title='Browser profile editor', permissions=[
            db.get(Permission, name) for name in ('view_menu_orders', 'view_menu_references_users', 'user_edit')])
        bill_editor = Role(title='Browser bill editor without delete', permissions=[
            db.get(Permission, name) for name in ('view_menu_orders', 'view_accounting_bills', 'edit_accounting_bills', 'view_trashed', 'restore_trashed', 'delete_trashed')])
        payroll_reader = Role(title='Browser payroll reader', permissions=[
            db.get(Permission, name) for name in ('view_menu_orders', 'view_menu_reports_payrolls')])
        payroll_user = User(email='payroll-reader@example.test', name='Payroll reader', surname='QA', role=payroll_reader,
                            password=bcrypt.hashpw(b'Browser-test-123', bcrypt.gensalt()).decode())
        db.add(payroll_user)
        db.flush()
        from datetime import date
        db.add(Payroll(id=88001, user_id=payroll_user.id, salary=123, period=date(2026, 1, 1), status='calc'))
        for email, name, assigned_role in [('profile-editor@example.test', 'Profile editor', profile_editor), ('browser@example.test', 'Browser', role), ('limited@example.test', 'Pending', None), ('reader@example.test', 'Reader', reader), ('catalog-reader@example.test', 'Catalog reader', catalog_reader)]:
            user = db.scalar(select(User).where(User.email == email))
            if user is None:
                user = User(email=email)
                db.add(user)
            user.name = name; user.surname = 'QA'; user.role = assigned_role
            user.fired = 0; user.deleted_at = None
            user.password = bcrypt.hashpw(b'Browser-test-123', bcrypt.gensalt()).decode()
        db.add(User(email='bill-editor@example.test', name='Bill editor', surname='QA', role=bill_editor,
                    password=bcrypt.hashpw(b'Browser-test-123', bcrypt.gensalt()).decode()))
        if db.scalar(select(Prepress).where(Prepress.title == 'Browser prepress')) is None:
            db.add(Prepress(title='Browser prepress'))
        if not args.mysql_clone:
            from tests.phase2_production_fixture import seed_production_references
            seed_production_references(db)
            from tests.test_snapshot_acceptance import seed_snapshot_order
            seed_snapshot_order(db)
            from datetime import date
            from app.infrastructure.models import Order
            manager = db.scalar(select(User).where(User.email == 'browser@example.test'))
            db.add(Bill(id=89301, number='F09 backlog', amount=100, paid=True, closed=True, filed=True))
            db.add(Order(id=89301, title='F09 unpaid commission backlog', order_type='poly', status_id=1,
                         printing=10, total=100, user_id=manager.id, bill_id=89301,
                         order_date=date(2020, 1, 1)))
            from app.shared.php_serialization import dumps
            deduction_manager = User(email='f10-manager@example.test', name='Deductions', surname='F10', password='unused')
            db.add(deduction_manager)
            db.flush()
            db.add(Bill(id=89401, number='F10 deductions', amount=200, paid=True, closed=True, filed=True))
            db.add(Order(id=89401, title='F10 commission cost fixture', order_type='poly', status_id=1,
                printing=10, total=200, user_id=deduction_manager.id, bill_id=89401,
                calc_details=dumps({'design': [{'cost': 5}],
                    'compile': {1: {'stages': {1: {'materials': {1: {'cost': 5}}}}}},
                    'blanks': {1: {'details': {'paper': {'cost': 10}, 'imagesetter': {'cost': 4},
                        'afterprint': {1: {0: {'stages': {1: {'materials': {1: {'cost': 7}}}}}}}}},
                               2: {'details': {'paper': {'cost': 20}, 'imagesetter': {'cost': 6}}}}})))
            from app.infrastructure.models import Paper, Price
            db.add(Prepress(id=89201, title='F07 priced prepress'))
            db.add(Price(priceable_type='App\\Prepress', priceable_id=89201, amount=4,
                         currency='RUB', actual_since=date(2020, 1, 1), actual_from=0))
            from app.infrastructure.models import Afterprint, AfterprintParameter, AfterprintParameterValue
            db.add(Afterprint(id=89101, title='F05 finishing', production_poly=True))
            db.add_all([
                AfterprintParameter(id=89102, afterprint_id=89101, title='F05 count', value='2', parameter_type='text'),
                AfterprintParameter(id=89103, afterprint_id=89101, title='F05 choice', value='89104', parameter_type='select'),
                AfterprintParameterValue(id=89104, afterprint_parameter_id=89103, value='F05 default', weight=1),
                AfterprintParameterValue(id=89105, afterprint_parameter_id=89103, value='F05 alternative', weight=2),
            ])
            for identity, title, amount in ((89001, 'F04 paper seven', 7), (89002, 'F04 paper nine', 9),
                                             (89003, 'F04 missing price', None), (89004, 'F04 free paper', 0)):
                db.add(Paper(id=identity, title=title, weight=identity))
                if amount is not None:
                    db.add(Price(priceable_type='App\\Paper', priceable_id=identity, amount=amount,
                                 currency='RUB', actual_since=date(2020, 1, 1), actual_from=0))
            db.add(Bill(id=88001, number='Orphan browser', bill_date=date(2024, 1, 1),
                        amount=10, currency='RUB', payer_id=88002, user_id=88003))
            db.add(Customer(id=88001, title='Orphan browser', customer_group_id=88002))
        db.commit()
    engine.dispose()


if __name__ == '__main__':
    main()