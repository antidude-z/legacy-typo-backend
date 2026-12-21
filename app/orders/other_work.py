"""Order-owned bespoke work, with copy-on-write for shared historical rows."""
from datetime import date
from decimal import Decimal, InvalidOperation

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.infrastructure.models import OtherWork, OrderOtherWork, Price
from app.orders.orders import _decimal


def serialize_other_work(db: Session, item: OrderOtherWork) -> dict:
    work = db.get(OtherWork, item.other_work_id)
    price = db.get(Price, item.price_id) if item.price_id else None
    return {'title': work.title if work else None, 'amount': str(price.amount) if price else None,
            'currency': price.currency if price else None, 'price_id': item.price_id,
            'missing_work': work is None, 'missing_price': price is None}


def save_other_work(db: Session, order_id: int, payload: dict, item=None):
    """Validate everything before writes; caller owns commit/rollback."""
    existing = serialize_other_work(db, item) if item else {}
    bespoke = any(key in payload for key in ('title', 'amount', 'currency'))
    if bespoke and any(key in payload for key in ('other_work_id', 'price_id')):
        raise ValueError('ambiguous_other_work')
    try:
        quantity = Decimal(str(payload.get('quantity', item.quantity if item else 1)))
        if not quantity.is_finite() or quantity < 0 or quantity > 2147483647 or quantity != quantity.to_integral_value():
            raise ValueError('invalid_quantity')
    except (InvalidOperation, TypeError):
        raise ValueError('invalid_quantity') from None
    if bespoke:
        title = payload.get('title', existing.get('title'))
        if not isinstance(title, str) or not title.strip() or len(title.strip()) > 50:
            raise ValueError('invalid_title')
        raw_amount = payload.get('amount', existing.get('amount'))
        if raw_amount is None or (isinstance(raw_amount, str) and not raw_amount.strip()):
            raise ValueError('invalid_amount')
        amount = _decimal(raw_amount)
        if not amount.is_finite() or amount < 0 or amount >= 100000000 or amount != amount.quantize(Decimal('0.01')):
            raise ValueError('invalid_amount')
        currency = payload.get('currency', existing.get('currency'))
        if currency not in ('RUB', 'USD', 'EUR'):
            raise ValueError('invalid_currency')
        work = db.get(OtherWork, item.other_work_id) if item else None
        price = db.get(Price, item.price_id) if item and item.price_id else None
        shared = item is not None and db.scalar(select(OrderOtherWork.id).where(
            OrderOtherWork.id != item.id,
            ((OrderOtherWork.other_work_id == item.other_work_id) |
             (OrderOtherWork.price_id == item.price_id))).limit(1)) is not None
        owned_price = price is not None and price.priceable_id == item.other_work_id and price.priceable_type in ('OtherWork', 'App\\OtherWork')
        # A historical assignment can point at a removed price row. Treat it
        # like any other detached/shared record instead of dereferencing None
        # and turning an otherwise valid edit into a 500 response.
        if work is None or price is None or shared or not owned_price or work.deleted_at is not None or price.deleted_at is not None:
            work = OtherWork(title=title.strip())
            db.add(work); db.flush()
            price = Price(priceable_type='App\\OtherWork', priceable_id=work.id,
                          actual_since=date(1970, 1, 1), actual_from=0)
            db.add(price)
        work.title, price.amount, price.currency = title.strip(), amount, currency
        db.flush()
        if item is None:
            item = OrderOtherWork(order_id=order_id)
            db.add(item)
        item.other_work_id, item.price_id = work.id, price.id
    else:
        # Compatibility for existing API callers; never create an unpriced assignment.
        work_id = payload.get('other_work_id', item.other_work_id if item else None)
        price_id = payload.get('price_id', item.price_id if item else None)
        if item is None or work_id != item.other_work_id or price_id != item.price_id:
            try:
                work, price = db.get(OtherWork, int(work_id)), db.get(Price, int(price_id))
            except (TypeError, ValueError):
                raise ValueError('invalid_other_work_price') from None
            if work is None or work.deleted_at is not None or price is None or price.deleted_at is not None or price.priceable_id != work.id or price.priceable_type not in ('OtherWork', 'App\\OtherWork'):
                raise ValueError('invalid_other_work_price')
            if item is None:
                item = OrderOtherWork(order_id=order_id)
                db.add(item)
            item.other_work_id, item.price_id = work.id, price.id
    item.quantity = int(quantity)
    return item
