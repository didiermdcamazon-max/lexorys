"""
LEXORYS — Collecteur Luxembourg (Legilux SPARQL)
Aucun secret requis.
"""

from typing import Dict, Any, Optional
from .base import BaseLegalCollector


class LuxembourgLegiluxCollector(BaseLegalCollector):
    jurisdiction_code = "LU"
    source_name = "Legilux"

    ENDPOINT = "https://data.legilux.public.lu/sparql"

    def collect(self, query: str, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        payload = self._base_payload(query)
        payload.update({
            "method": "sparql",
            "endpoint": self.ENDPOINT,
            "sparql_query": self.search_by_title(query),
            "auth_required": False,
            "status": "ready"
        })
        return payload

    def search_by_title(self, term: str) -> str:
        return f"""
PREFIX eli: <http://data.europa.eu/eli/ontology#>
PREFIX jolux: <http://data.legilux.public.lu/resource/ontology/jolux#>
SELECT DISTINCT ?act ?title ?date WHERE {{
  ?act eli:title ?title .
  OPTIONAL {{ ?act eli:date_document ?date }}
  FILTER(CONTAINS(LCASE(STR(?title)), LCASE("{term}")))
}}
LIMIT 20
""".strip()

    def search_by_type(self, doc_type: str = "loi") -> str:
        return f"""
PREFIX jolux: <http://data.legilux.public.lu/resource/ontology/jolux#>
SELECT ?act ?title WHERE {{
  ?act a jolux:Act ;
       jolux:title ?title .
  FILTER(CONTAINS(LCASE(STR(?title)), "{doc_type.lower()}"))
}}
LIMIT 15
""".strip()

    def recent_acts(self, limit: int = 10) -> str:
        return f"""
PREFIX eli: <http://data.europa.eu/eli/ontology#>
SELECT ?act ?title ?date WHERE {{
  ?act eli:title ?title ;
       eli:date_document ?date .
}}
ORDER BY DESC(?date)
LIMIT {limit}
""".strip()
