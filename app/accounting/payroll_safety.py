"""Serialize cooperating payroll claim writers, including legacy MyISAM."""
from functools import wraps
import inspect

from sqlalchemy import func, select

from app.administration.admin_safety import security_lock
from app.infrastructure.models import PayrollOrder


def duplicate_claims(db):
    ids = select(PayrollOrder.order_id).group_by(PayrollOrder.order_id).having(func.count() > 1)
    groups = {}
    for row in db.scalars(select(PayrollOrder).where(PayrollOrder.order_id.in_(ids)).order_by(
            PayrollOrder.order_id, PayrollOrder.id)):
        groups.setdefault(row.order_id, []).append({'id': row.id, 'payroll_id': row.payroll_id})
    return [{'order_id': identity, 'assignments': rows} for identity, rows in groups.items()]


def payroll_writer(function):
    signature = inspect.signature(function)

    @wraps(function)
    def guarded(*args, **kwargs):
        db = signature.bind(*args, **kwargs).arguments['db']
        if db.new or db.dirty or db.deleted:
            raise RuntimeError('Payroll writer requires a clean session')
        db.rollback()  # Discard pre-lock authentication/authorization read snapshots.
        with security_lock(db, namespace='payroll'):
            db.expire_all()
            try:
                return function(*args, **kwargs)
            except BaseException:
                db.rollback()
                raise
    return guarded
