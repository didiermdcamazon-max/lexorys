"""
LEXORYS — Collecteur Jurisprudence multi-pays
MG, FR, MC, MA, CH, LU
"""

from typing import Dict, Any, Optional
from .base import BaseLegalCollector


class MultiCountryJurisprudenceCollector(BaseLegalCollector):
    jurisdiction_code = "MULTI"
    source_name = "Jurisprudence multi-pays"

    SOURCES = {
        "FR": {"name": "Judilibre / Légifrance JURI", "endpoint": "https://api.piste.gouv.fr/cassation/judilibre/v1.0", "auth": True},
        "LU": {"name": "Legilux (jurisprudence)", "endpoint": "https://data.legilux.public.lu/sparql", "auth": False},
        "CH": {"name": "Fedlex / jurisprudence", "endpoint": "https://fedlex.data.admin.ch/sparqlendpoint", "auth": False},
        "MG": {"name": "CNLEGIS / cours malgaches", "endpoint": "https://www.cnlegis.mg", "auth": False},
        "MC": {"name": "Journal de Monaco / tribunaux", "endpoint": "https://www.gouv.mc", "auth": False},
        "MA": {"name": "SGG / jurisprudence marocaine", "endpoint": "https://www.sgg.gov.ma", "auth": False}
    }

    def collect(self, query: str, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        country = (metadata or {}).get("country", "FR").upper()[:2]
        source = self.SOURCES.get(country, self.SOURCES["FR"])
        payload = self._base_payload(query)
        payload.update({
            "jurisdiction": country,
            "source_name": source["name"],
            "endpoint": source["endpoint"],
            "auth_required": source["auth"],
            "method": "multi_jurisprudence",
            "status": "ready",
            "notes": f"Collecte jurisprudence pour {country}"
        })
        return payload

    def list_countries(self):
        return list(self.SOURCES.keys())
