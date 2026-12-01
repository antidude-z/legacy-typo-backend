"""Keep the C4 layout and its operator entrypoints discoverable."""
import importlib.util
from pathlib import Path
import unittest


class ProjectStructureTests(unittest.TestCase):
    def test_business_packages_and_stable_entrypoint_exist(self):
        for module in ('app.main', 'app.administration.reference_users',
                       'app.orders.orders', 'app.production.reference_printers',
                       'app.accounting.payroll', 'app.shared.reports',
                       'app.infrastructure.models', 'scripts.qa.phase2_qa',
                       'scripts.qa.browser_fixture', 'scripts.qa.mysql_local_fullclone_qa'):
            with self.subTest(module=module):
                self.assertIsNotNone(importlib.util.find_spec(module))

    def test_qa_root_paths_and_reporting_assets_follow_relocation(self):
        from scripts.qa.phase2_qa import BACKEND
        self.assertEqual(BACKEND, Path(__file__).resolve().parents[1])
        from app.shared import reports
        assets = Path(reports.__file__).parent / 'assets'
        self.assertTrue((assets / 'DejaVuSans.ttf').is_file())
        self.assertTrue((assets / 'DejaVuSans-Bold.ttf').is_file())