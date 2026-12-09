"""
LEXORYS — Tests unitaires optimisés des collecteurs juridiques
"""

import unittest
from services.collectors.france_legifrance import FranceLegifranceCollector
from services.collectors.luxembourg_legilux import LuxembourgLegiluxCollector
from services.collectors.switzerland_fedlex import SwitzerlandFedlexCollector
from services.collectors.html_pdf_collectors import (
    MadagascarCNLEGISCollector,
    MonacoJournalCollector,
    MoroccoSGGCollector
)
from services.collectors.router import SecureLegalRouter


class TestFranceCollector(unittest.TestCase):
    def setUp(self):
        self.collector = FranceLegifranceCollector()

    def test_collect_structure(self):
        result = self.collector.collect("code de commerce")
        self.assertEqual(result["jurisdiction"], "FR")
        self.assertEqual(result["method"], "piste_oauth2")
        self.assertTrue(result["auth_required"])
        self.assertIn("search_payload", result)
        self.assertIn("sha256", result)

    def test_oauth_sandbox_vs_prod(self):
        sandbox = self.collector.get_oauth_token_request(sandbox=True)
        prod = self.collector.get_oauth_token_request(sandbox=False)
        self.assertIn("sandbox-oauth", sandbox["url"])
        self.assertIn("oauth.piste.gouv.fr", prod["url"])
        self.assertEqual(sandbox["data"]["grant_type"], "client_credentials")

    def test_search_payload_content(self):
        payload = self.collector.build_search_payload("RGPD", fond="LEGI")
        self.assertEqual(payload["fond"], "LEGI")
        self.assertEqual(payload["recherche"]["pageSize"], 10)
        self.assertIn("RGPD", str(payload))

    def test_article_payload(self):
        payload = self.collector.get_article_payload("LEGIARTI000006900000")
        self.assertIn("getArticle", payload["endpoint"])
        self.assertEqual(payload["body"]["id"], "LEGIARTI000006900000")


class TestLuxembourgCollector(unittest.TestCase):
    def setUp(self):
        self.collector = LuxembourgLegiluxCollector()

    def test_search_by_title_contains_term(self):
        query = self.collector.search_by_title("données personnelles")
        self.assertIn("données personnelles", query)
        self.assertIn("LIMIT 20", query)
        self.assertIn("PREFIX eli:", query)

    def test_search_by_type(self):
        query = self.collector.search_by_type("règlement")
        self.assertIn("règlement", query.lower())

    def test_recent_acts_limit(self):
        query = self.collector.recent_acts(3)
        self.assertIn("LIMIT 3", query)
        self.assertIn("ORDER BY DESC(?date)", query)


class TestSwitzerlandCollector(unittest.TestCase):
    def setUp(self):
        self.collector = SwitzerlandFedlexCollector()

    def test_search_by_title_language(self):
        query = self.collector.search_by_title("protection", lang="FRA")
        self.assertIn("FRA", query)
        self.assertIn("jolux:Consolidation", query)

    def test_in_force(self):
        query = self.collector.in_force_consolidations(5)
        self.assertIn("dateApplicability", query)
        self.assertIn("LIMIT 5", query)


class TestHTMLPDFCollectors(unittest.TestCase):
    def test_madagascar(self):
        c = MadagascarCNLEGISCollector()
        r = c.collect("loi")
        self.assertEqual(r["jurisdiction"], "MG")
        self.assertIn("wayback", r["method"])

    def test_monaco(self):
        c = MonacoJournalCollector()
        r = c.collect("loi")
        self.assertEqual(r["jurisdiction"], "MC")

    def test_morocco(self):
        c = MoroccoSGGCollector()
        r = c.collect("dahir")
        self.assertEqual(r["jurisdiction"], "MA")
        self.assertEqual(r["method"], "pdf")


class TestRouter(unittest.TestCase):
    def setUp(self):
        self.router = SecureLegalRouter()

    def test_route_all_supported(self):
        for code in ["FR", "LU", "CH", "MG", "MC", "MA"]:
            with self.subTest(code=code):
                result = self.router.collect(code, "test")
                self.assertEqual(result["jurisdiction"], code)
                self.assertNotIn("error", result)

    def test_route_unknown_case_insensitive(self):
        result = self.router.collect("xx", "test")
        self.assertIn("error", result)

    def test_quarantine_flags(self):
        result = self.router.quarantine_payload("FR", "test")
        self.assertTrue(result.get("quarantine"))
        self.assertTrue(result.get("requires_human_review"))
        self.assertFalse(result.get("redistribution_allowed"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
