import os
import unittest
from tests.test_snapshot_acceptance import SnapshotAcceptanceTests
from tests.test_review_s03_mysql import MySQLFixture


@unittest.skipUnless(os.getenv('F11_MYSQL_ENABLED') == '1', 'Requires isolated F11 MySQL')
class MySQLSnapshotTests(MySQLFixture, SnapshotAcceptanceTests):
    pass