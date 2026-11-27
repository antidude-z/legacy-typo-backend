"""F10 on disposable historical-compatible InnoDB/MyISAM schemas."""
import os
import unittest

from tests.test_payroll_deductions import PayrollDeductionTests
from tests.test_review_s03_mysql import MySQLFixture


@unittest.skipUnless(os.getenv('F10_MYSQL_ENABLED') == '1', 'Requires isolated F10 MySQL')
class MySQLPayrollDeductionTests(MySQLFixture, PayrollDeductionTests):
    pass