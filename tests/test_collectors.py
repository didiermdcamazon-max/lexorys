"""
LEXORYS — Tests unitaires des collecteurs juridiques
"""

import unittest
from services.collectors.france_legifrance import FranceLegifranceCollector
from services.collectors.luxembourg_legilux import LuxembourgLegiluxCollector
from services.collectors.switzerland_fedlex import SwitzerlandFedlexCollector
from services.collectors.html_pdf_collectors import MadagascarCNLEGISCollector
from services.collectors.router import SecureLegalRouter


class TestFranceCollector(unittest.TestCase):
    def setUp(self):
        self.collector = FranceLegifranceCollector()

    def test_collect_returns_payload(self):
        result = self.collector.collect("code de commerce")
        self.assertEqual(result["jurisdiction"], "FR")
        self.assertEqual(result["method"], "piste_oauth2")
        self.assertIn("search_payload", result)
        self.assertTrue(result["auth_required"])

    def test_oauth_request_structure(self):
        req = self.collector.get_oauth_token_request(sandbox=True)
        self.assertIn("sandbox-oauth", req["url"])
        self.assertEqual(req["data"]["grant_type"], "client_credentials")

    def test_search_payload(self):
        payload = self.collector.build_search_payload("RGPD")
        self.assertEqual(payload["fond"], "LEGI")
        self.assertIn("recherche", payload)


class TestLuxembourgCollector(unittest.TestCase):
    def setUp(self):
        self.collector = LuxembourgLegiluxCollector()

    def test_search_by_title(self):
        query = self.collector.search_by_title("données")
        self.assertIn("PREFIX eli:", query)
        self.assertIn("données", query)
        self.assertIn("LIMIT 20", query)

    def test_recent_acts(self):
        query = self.collector.recent_acts(5)
        self.assertIn("ORDER BY DESC(?date)", query)
        self.assertIn("LIMIT 5", query)


class TestSwitzerlandCollector(unittest.TestCase):
    def setUp(self):
        self.collector = SwitzerlandFedlexCollector()

    def test_search_by_title_lang(self):
        query = self.collector.search_by_title("protection", lang="FRA")
        self.assertIn("FRA", query)
        self.assertIn("jolux:Consolidation", query)


class TestMadagascarCollector(unittest.TestCase):
    def test_collect(self):
        collector = MadagascarCNLEGISCollector()
        result = collector.collect("loi 94-036")
        self.assertEqual(result["jurisdiction"], "MG")
        self.assertIn("wayback", result["method"])


class TestRouter(unittest.TestCase):
    def setUp(self):
        self.router = SecureLegalRouter()

    def test_route_france(self):
        result = self.router.collect("FR", "test")
        self.assertEqual(result["jurisdiction"], "FR")

    def test_route_unknown(self):
        result = self.router.collect("XX", "test")
        self.assertIn("error", result)

    def test_quarantine(self):
        result = self.router.quarantine_payload("MG", "test")
        self.assertTrue(result["quarantine"])
        self.assertTrue(result["requires_human_review"])
        self.assertFalse(result["redistribution_allowed"])


if __name__ == "__main__":
    unittest.main()
