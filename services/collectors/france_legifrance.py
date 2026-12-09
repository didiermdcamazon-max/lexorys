"""
LEXORYS — Collecteur France (Légifrance / PISTE)
Secrets isolés : PISTE_CLIENT_ID, PISTE_CLIENT_SECRET
"""

from typing import Dict, Any, Optional
import os
from .base import BaseLegalCollector


class FranceLegifranceCollector(BaseLegalCollector):
    jurisdiction_code = "FR"
    source_name = "Légifrance (PISTE)"

    TOKEN_URL = "https://oauth.piste.gouv.fr/api/oauth/token"
    API_BASE = "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app"
    SANDBOX_TOKEN = "https://sandbox-oauth.piste.gouv.fr/api/oauth/token"
    SANDBOX_API = "https://sandbox-api.piste.gouv.fr/dila/legifrance/lf-engine-app"

    def collect(self, query: str, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        payload = self._base_payload(query)
        payload.update({
            "method": "piste_oauth2",
            "endpoint": self.API_BASE,
            "auth_required": True,
            "status": "ready_for_oauth",
            "search_payload": self.build_search_payload(query),
            "notes": "Secrets uniquement via Vault / env."
        })
        return payload

    def get_oauth_token_request(self, sandbox: bool = True) -> Dict[str, Any]:
        return {
            "url": self.SANDBOX_TOKEN if sandbox else self.TOKEN_URL,
            "method": "POST",
            "headers": {"Content-Type": "application/x-www-form-urlencoded"},
            "data": {
                "grant_type": "client_credentials",
                "client_id": os.environ.get("PISTE_CLIENT_ID", ""),
                "client_secret": os.environ.get("PISTE_CLIENT_SECRET", ""),
                "scope": "openid"
            }
        }

    def build_search_payload(self, query: str, fond: str = "LEGI") -> Dict[str, Any]:
        return {
            "fond": fond,
            "recherche": {
                "champs": [
                    {
                        "typeChamp": "ALL",
                        "criteres": [{"typeRecherche": "EXACTE", "valeur": query, "operateur": "ET"}]
                    }
                ],
                "pageNumber": 1,
                "pageSize": 10
            }
        }

    def get_article_payload(self, article_id: str) -> Dict[str, Any]:
        return {
            "endpoint": f"{self.API_BASE}/consult/getArticle",
            "method": "POST",
            "body": {"id": article_id}
        }
