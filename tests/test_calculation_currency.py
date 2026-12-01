"""F20: pure price helpers may convert; persisted calculations remain RUB."""
from datetime import date
from decimal import Decimal
import unittest

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.infrastructure.db import Base
from app.infrastructure.models import Blank, Material, Order, OrderMarkup, Price, Printer, PrinterProcess, PrinterProcessStage, Rate
from app.orders.orders import calculate_blank, calculate_order, calculate_wide_printer
from app.shared.php_serialization import loads


class CalculationCurrencyTests(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine('sqlite:///:memory:')
        Base.metadata.create_all(self.engine)
        self.db = Session(self.engine)
        self.order = Order(id=1, title='Currency fixture', order_type='wide', status_id=1,
                           printing=2, total=1000, order_date=date(2024, 1, 1), calc_details='old snapshot')
        self.blank = Blank(id=1, order_id=1, title='Vinyl blank', printer_id=1, printer_process_id=1,
                           material_id=1, width=2, height=Decimal('1.5'), paper_price=4, cost=17)
        self.db.add_all([
            self.order, self.blank, Material(id=1, title='Vinyl'), Printer(id=1, title='Wide'),
            PrinterProcess(id=1, printer_id=1, title='720dpi'),
            PrinterProcessStage(id=1, printer_process_id=1, title='Print', together=1, waste=1),
            Rate(usd=100, eur=125, actual_since=date(2000, 1, 1)),
            Price(priceable_type='App\\PrinterProcessStage', priceable_id=1,
                  amount=2, currency='USD', actual_since=date(2000, 1, 1)),
        ])
        self.db.commit()

    def tearDown(self):
        self.db.close()
        self.engine.dispose()

    def test_wide_helper_propagates_target_currency_without_persisting(self):
        # (2 copies + 1 waste) * 2 * 1.5 = 9 payment units.
        for currency, unit, total in [('RUB', '200', '1800'), ('USD', '2', '18'), ('EUR', '1.6', '14.4')]:
            with self.subTest(currency=currency):
                result = calculate_wide_printer(self.db, self.blank, 2, self.order.order_date, currency)
                self.assertEqual(result['result'], Decimal(total))
                self.assertEqual(result['details']['stages'][0]['price'], Decimal(unit))
                self.assertEqual(result['pl_count'], 3)
                self.assertEqual(result['status'], 'calculated')
        self.db.refresh(self.blank)
        self.assertEqual(self.blank.cost, 17)
        self.assertEqual(self.blank.paper_price, 4)

    def test_persisted_calculations_reject_alternate_units_before_writes(self):
        for kind in ('wide', 'poly', 'book', 'souvenir'):
            self.order.order_type = kind
            self.db.commit()
            for currency in ('USD', 'EUR', 'GBP', '', None):
                for calculate, args in ((calculate_blank, (self.blank, self.order)), (calculate_order, (self.order,))):
                    with self.subTest(kind=kind, currency=currency, helper=calculate.__name__):
                        with self.assertRaisesRegex(ValueError, 'unsupported_calculation_currency'):
                            calculate(self.db, *args, currency=currency)
                        self.db.refresh(self.blank)
                        self.db.refresh(self.order)
                        self.assertEqual(self.blank.cost, 17)
                        self.assertEqual(self.blank.paper_price, 4)
                        self.assertEqual(self.order.calc_details, 'old snapshot')
                        self.assertEqual(self.order.total, 1000)

    def test_empty_order_rejects_alternate_currency(self):
        empty = Order(id=2, title='Empty', order_type='wide', status_id=1, printing=1)
        self.db.add(empty)
        self.db.commit()
        with self.assertRaisesRegex(ValueError, 'unsupported_calculation_currency'):
            calculate_order(self.db, empty, 'USD')
        self.db.refresh(empty)
        self.assertIsNone(empty.calc_details)

    def test_rub_aggregate_combines_converted_print_and_stored_material_price(self):
        result = calculate_blank(self.db, self.blank, self.order)
        self.assertEqual(result['print'], 1800)
        self.assertEqual(result['paper'], 36)
        self.assertEqual(result['result'], 1836)
        self.db.refresh(self.blank)
        self.assertEqual(self.blank.cost, 1836)
        self.assertEqual(self.blank.paper_price, 4)
        self.assertEqual(self.order.total, 1000)

    def test_rub_order_snapshot_and_repeated_calculation_preserve_units(self):
        self.db.add_all([
            OrderMarkup(order_id=1, markup_type='paper', active=True, value=0),
            OrderMarkup(order_id=1, markup_type='print', active=True, value=0),
        ])
        self.db.commit()
        for _ in range(2):
            result = calculate_order(self.db, self.order)
            self.assertEqual(Decimal(result['components']['print']), 1800)
            self.assertEqual(Decimal(result['components']['paper']), 36)
            self.assertEqual(Decimal(result['result']), 1836)
            self.assertEqual(Decimal(result['stored_total']), 1000)
            snapshot = loads(self.order.calc_details)
            self.assertEqual(Decimal(snapshot['blanks'][1]['cost']), 1836)
            self.assertEqual(Decimal(snapshot['components']['print']), 1800)
            self.assertEqual(self.blank.paper_price, 4)