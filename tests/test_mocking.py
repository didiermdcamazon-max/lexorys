"""
LEXORYS — Tests avec mocking avancé
"""

import unittest
from unittest.mock import patch, MagicMock
import os
from services.collectors.france_legifrance import FranceLegifranceCollector
from services.collectors.router import SecureLegalRouter


class TestAdvancedMocking(unittest.TestCase):
    def setUp(self):
        self.collector = FranceLegifranceCollector()

    @patch.dict(os.environ, {"PISTE_CLIENT_ID": "test_id", "PISTE_CLIENT_SECRET": "test_secret"})
    def test_oauth_uses_env_vars(self):
        req = self.collector.get_oauth_token_request(sandbox=True)
        self.assertEqual(req["data"]["client_id"], "test_id")
        self.assertEqual(req["data"]["client_secret"], "test_secret")

    @patch("services.collectors.france_legifrance.os.environ.get")
    def test_oauth_missing_secrets(self, mock_get):
        mock_get.return_value = ""
        req = self.collector.get_oauth_token_request()
        self.assertEqual(req["data"]["client_id"], "")
        self.assertEqual(req["data"]["client_secret"], "")

    def test_router_quarantine_overrides(self):
        router = SecureLegalRouter()
        with patch.object(router, "collect", return_value={"jurisdiction": "FR", "status": "ready"}):
            result = router.quarantine_payload("FR", "test")
            self.assertTrue(result["quarantine"])
            self.assertTrue(result["requires_human_review"])
            self.assertFalse(result["redistribution_allowed"])

    def test_sha256_is_deterministic(self):
        r1 = self.collector.collect("same query")
        r2 = self.collector.collect("same query")
        self.assertEqual(r1["sha256"], r2["sha256"])


class TestCollectorIsolation(unittest.TestCase):
    def test_france_does_not_leak_secrets_in_payload(self):
        collector = FranceLegifranceCollector()
        result = collector.collect("secret test")
        self.assertNotIn("PISTE_CLIENT_SECRET", str(result))
        self.assertNotIn("client_secret", str(result))


if __name__ == "__main__":
    unittest.main(verbosity=2)
