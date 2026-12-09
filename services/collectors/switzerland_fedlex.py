"""
LEXORYS — Collecteur Suisse (Fedlex SPARQL)
Aucun secret requis.
"""

from typing import Dict, Any, Optional
from .base import BaseLegalCollector


class SwitzerlandFedlexCollector(BaseLegalCollector):
    jurisdiction_code = "CH"
    source_name = "Fedlex"

    ENDPOINT = "https://fedlex.data.admin.ch/sparqlendpoint"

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

    def search_by_title(self, term: str, lang: str = "FRA") -> str:
        return f"""
PREFIX jolux: <http://data.legilux.public.lu/resource/ontology/jolux#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
SELECT DISTINCT ?consolidation ?title ?sr WHERE {{
  ?consolidation a jolux:Consolidation ;
                 jolux:isRealizedBy ?expr .
  ?expr jolux:language <http://publications.europa.eu/resource/authority/language/{lang}> ;
        jolux:title ?title .
  OPTIONAL {{ ?consolidation jolux:classifiedByTaxonomyEntry ?sr }}
  FILTER(CONTAINS(LCASE(STR(?title)), LCASE("{term}")))
}}
LIMIT 20
""".strip()

    def in_force_consolidations(self, limit: int = 15) -> str:
        return f"""
PREFIX jolux: <http://data.legilux.public.lu/resource/ontology/jolux#>
SELECT ?title ?dateApplicability WHERE {{
  ?consolidation a jolux:Consolidation ;
                 jolux:dateApplicability ?dateApplicability ;
                 jolux:isRealizedBy ?expr .
  ?expr jolux:title ?title .
  FILTER(xsd:date(?dateApplicability) <= xsd:date(now()))
}}
ORDER BY DESC(?dateApplicability)
LIMIT {limit}
""".strip()
