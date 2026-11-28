import os
import unittest

from tests.test_calculation_atomicity import CalculationAtomicityTests
from tests.test_review_s03_mysql import MySQLFixture


@unittest.skipUnless(os.getenv('F21_MYSQL_ENABLED') == '1', 'Requires isolated F21 MySQL')
class MySQLCalculationAtomicityTests(MySQLFixture, CalculationAtomicityTests):
    pass
