import os
import unittest

from tests.test_phase2_accounting import Phase2AccountingTests
from tests.test_review_s03_mysql import MySQLFixture
from tests.test_phase2_completion import HistoricalLimitsTests, LegacyPayrollRulesTests


@unittest.skipUnless(os.getenv('P2_MYSQL_ENABLED') == '1', 'Requires owned Phase2 MySQL')
class MySQLPhase2AccountingTests(MySQLFixture, Phase2AccountingTests):
    pass


@unittest.skipUnless(os.getenv('P2_MYSQL_ENABLED') == '1', 'Requires owned Phase2 MySQL')
class MySQLHistoricalLimitsTests(MySQLFixture, HistoricalLimitsTests):
    pass


@unittest.skipUnless(os.getenv('P2_MYSQL_ENABLED') == '1', 'Requires owned Phase2 MySQL')
class MySQLLegacyPayrollRulesTests(MySQLFixture, LegacyPayrollRulesTests):
    pass
