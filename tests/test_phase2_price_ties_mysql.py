import os
import unittest

from tests.test_phase2_price_ties import PriceTieTests
from tests.test_review_s03_mysql import MySQLFixture


@unittest.skipUnless(os.getenv('P2T_MYSQL_ENABLED') == '1', 'Requires owned price tie MySQL')
class MySQLPriceTieTests(MySQLFixture, PriceTieTests):
    pass