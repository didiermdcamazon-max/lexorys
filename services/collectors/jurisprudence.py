"""
LEXORYS — Collecteur Jurisprudence (Judilibre / Légifrance JURI)
"""

from typing import Dict, Any, Optional
from .base import BaseLegalCollector


class JurisprudenceCollector(BaseLegalCollector):
    jurisdiction_code = "FR"
    source_name = "Judilibre / Légifrance JURI"

    def collect(self, query: str, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        payload = self._base_payload(query)
        payload.update({
            "method": "piste_judilibre",
            "endpoint": "https://api.piste.gouv.fr/cassation/judilibre/v1.0",
            "auth_required": True,
            "status": "ready_for_oauth",
            "notes": "API Judilibre via PISTE. Décisions Cour de cassation et cours d'appel.",
            "search_params": {"query": query, "page_size": 10}
        })
        return payload

    def search_legifrance_juri(self, query: str) -> Dict[str, Any]:
        return {
            "fond": "JURI",
            "recherche": {
                "champs": [{"typeChamp": "ALL", "criteres": [{"valeur": query}]}],
                "pageNumber": 1,
                "pageSize": 10
            }
        }
