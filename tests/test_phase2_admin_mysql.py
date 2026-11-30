"""Phase2 fresh least-admin concurrency checks on owned engine fixtures."""
import os
import unittest

from tests.test_admin_concurrency import MySQLAdminConcurrencyTests
from tests.test_review_s03_mysql import MySQLFixture


@unittest.skipUnless(os.getenv('P2A_MYSQL_ENABLED') == '1', 'Requires owned Phase2 admin MySQL')
class Phase2AdminConcurrencyTests(MySQLFixture, MySQLAdminConcurrencyTests):
    pass