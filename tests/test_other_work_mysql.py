"""Opt-in F08 acceptance on guarded, owned Docker MySQL schemas."""
import os
import unittest

from tests.test_other_work import OtherWorkTests
from tests.test_review_s03_mysql import MySQLFixture


@unittest.skipUnless(os.getenv('F08_MYSQL_ENABLED') == '1', 'Requires isolated F08 MySQL')
class MySQLOtherWorkTests(MySQLFixture, OtherWorkTests):
    def test_denied_cross_parent_and_transaction_failure(self):
        if os.getenv('S03_MYSQL_ENGINE') == 'MyISAM':
            self.skipTest('MyISAM rollback is unavailable; tracked under F21')
        super().test_denied_cross_parent_and_transaction_failure()