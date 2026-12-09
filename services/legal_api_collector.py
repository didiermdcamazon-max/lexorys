"""
LEXORYS — Collecteur API juridiques unifié
Route vers les sources officielles selon la juridiction.
"""

from typing import Dict, Any, Optional, List
import hashlib


class LegalAPICollector:
    """
    Point d'entrée unique pour la collecte juridique multi-juridictions.
    """

    SOURCES = {
        "FR": {
            "name": "Légifrance",
            "type": "rest",
            "base_url": "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app",
            "auth": "oauth2",
            "notes": "Inscription PISTE requise"
        },
        "LU": {
            "name": "Legilux",
            "type": "sparql",
            "base_url": "https://data.legilux.public.lu/sparql",
            "auth": None,
            "notes": "Endpoint SPARQL ouvert"
        },
        "CH": {
            "name": "Fedlex",
            "type": "sparql",
            "base_url": "https://fedlex.data.admin.ch/sparql",
            "auth": None,
            "notes": "SPARQL + filestore"
        },
        "MG": {
            "name": "CNLEGIS",
            "type": "html",
            "base_url": "https://www.cnlegis.mg",
            "auth": None,
            "notes": "Collecte HTML/PDF + Wayback"
        },
        "MC": {
            "name": "Journal de Monaco",
            "type": "html",
            "base_url": "https://www.gouv.mc",
            "auth": None,
            "notes": "Collecte HTML/PDF"
        },
        "MA": {
            "name": "SGG Maroc",
            "type": "pdf",
            "base_url": "https://www.sgg.gov.ma",
            "auth": None,
            "notes": "Collecte PDF Bulletin officiel"
        }
    }

    def __init__(self):
        self.session_cache = {}

    def get_source(self, jurisdiction_code: str) -> Dict[str, Any]:
        code = jurisdiction_code.upper()[:2]
        return self.SOURCES.get(code, {
            "name": "Unknown",
            "type": "html",
            "base_url": None,
            "auth": None,
            "notes": "Collecte générique"
        })

    def collect(self, jurisdiction_code: str, query: str, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        source = self.get_source(jurisdiction_code)
        payload = {
            "jurisdiction": jurisdiction_code.upper()[:2],
            "source_name": source["name"],
            "source_type": source["type"],
            "query": query,
            "base_url": source["base_url"],
            "status": "pending",
            "notes": source["notes"],
            "sha256": hashlib.sha256(f"{jurisdiction_code}:{query}".encode()).hexdigest()
        }

        if source["type"] == "rest" and jurisdiction_code.upper() == "FR":
            payload["method"] = "piste_oauth"
            payload["status"] = "ready_for_auth"
        elif source["type"] == "sparql":
            payload["method"] = "sparql_query"
            payload["status"] = "ready"
        else:
            payload["method"] = "web_scrape_or_pdf"
            payload["status"] = "manual_or_wayback"

        return payload

    def list_supported(self) -> List[Dict[str, Any]]:
        return [
            {"code": k, **v} for k, v in self.SOURCES.items()
        ]
