"""Guarded disposable MySQL F09 claim concurrency acceptance."""
import os
import unittest

from tests.test_payroll_claims import PayrollClaimTests
from tests.test_review_s03_mysql import MySQLFixture


@unittest.skipUnless(os.getenv('F09_MYSQL_ENABLED') == '1', 'Requires isolated F09 MySQL')
class MySQLPayrollClaimTests(MySQLFixture, PayrollClaimTests):
    pass
