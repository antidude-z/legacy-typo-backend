import unittest
from pathlib import Path

from app.infrastructure.deployment import validate_compose, validate_mysql_url, validate_nginx_proxy


ROOT = Path(__file__).resolve().parents[2]
BACKEND = Path(__file__).resolve().parents[1]
FRONTEND = ROOT / ('frontend' if (ROOT / 'frontend').is_dir() else 'legacy-typo-frontend')


class DeploymentTests(unittest.TestCase):
    def test_mysql_url_is_parsed_without_connecting(self):
        result = validate_mysql_url("mysql+pymysql://typography:secret@mysql:3306/typography")
        self.assertEqual(result["host"], "mysql")
        self.assertEqual(result["database"], "typography")
        self.assertTrue(result["has_password"])

    def test_mysql_url_rejects_non_mysql(self):
        with self.assertRaises(ValueError):
            validate_mysql_url("sqlite:///./data/typography.db")

    def test_compose_and_nginx_contracts(self):
        compose = validate_compose(ROOT / "docker-compose.yaml")
        self.assertTrue(compose["valid"])
        self.assertEqual(compose["mysql_profile"], "mysql")
        proxy = validate_nginx_proxy(FRONTEND / "nginx.conf")
        self.assertEqual(proxy["target"], "backend:8000")

    def test_tracked_compose_matches_workspace_and_has_no_database_port(self):
        tracked = BACKEND / 'deploy' / 'compose.yaml'
        self.assertEqual(tracked.read_text(), (ROOT / 'docker-compose.yaml').read_text())
        content = tracked.read_text()
        self.assertNotIn('3306:3306', content)
        self.assertNotIn('8000:8000', content)
        self.assertIn('SESSION_SECRET: ${SESSION_SECRET:?', content)
        self.assertIn('condition: service_healthy', content)
        self.assertIn('--protocol=TCP', content)
        self.assertIn('SELECT 1', content)

    def test_production_overlay_forces_security_and_replaces_public_ports(self):
        content = (BACKEND / 'deploy' / 'compose.production.yaml').read_text()
        self.assertIn('APP_ENV: production', content)
        self.assertIn('SESSION_SECURE: "true"', content)
        self.assertIn('APP_URL: ${APP_URL:?', content)
        self.assertIn('--no-proxy-headers', content)
        self.assertIn('ports: !override', content)
        self.assertIn('127.0.0.1:${FRONTEND_PORT:-8080}:80', content)
        self.assertNotIn('FRONTEND_BIND', content)


if __name__ == "__main__":
    unittest.main()