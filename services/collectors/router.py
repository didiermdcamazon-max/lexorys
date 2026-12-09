"""
LEXORYS — Routeur sécurisé vers les collecteurs par juridiction
Les secrets restent isolés dans chaque collecteur.
"""

from typing import Dict, Any, Optional
from .france_legifrance import FranceLegifranceCollector
from .luxembourg_legilux import LuxembourgLegiluxCollector
from .switzerland_fedlex import SwitzerlandFedlexCollector
from .html_pdf_collectors import (
    MadagascarCNLEGISCollector,
    MonacoJournalCollector,
    MoroccoSGGCollector
)
from .jurisprudence_multi import MultiCountryJurisprudenceCollector


class SecureLegalRouter:
    def __init__(self):
        self.collectors = {
            "FR": FranceLegifranceCollector(),
            "LU": LuxembourgLegiluxCollector(),
            "CH": SwitzerlandFedlexCollector(),
            "MG": MadagascarCNLEGISCollector(),
            "MC": MonacoJournalCollector(),
            "MA": MoroccoSGGCollector()
        }
        self.jurisprudence = MultiCountryJurisprudenceCollector()

    def collect(self, jurisdiction: str, query: str, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        code = jurisdiction.upper()[:2]
        collector = self.collectors.get(code)
        if not collector:
            return {"error": f"Juridiction non supportée : {code}", "status": "rejected"}
        return collector.collect(query, metadata)

    def collect_jurisprudence(self, country: str, query: str) -> Dict[str, Any]:
        """Routage automatique vers la source jurisprudence du pays."""
        return self.jurisprudence.search_by_country(country, query)

    def collect_all_jurisprudence(self, query: str) -> Dict[str, Any]:
        """Collecte jurisprudence sur les 6 pays."""
        return self.jurisprudence.search_all(query)

    def quarantine_payload(self, jurisdiction: str, query: str) -> Dict[str, Any]:
        result = self.collect(jurisdiction, query)
        result["quarantine"] = True
        result["redistribution_allowed"] = False
        result["requires_human_review"] = True
        return result
