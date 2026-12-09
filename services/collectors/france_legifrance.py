"""
LEXORYS — Collecteur France (Légifrance / PISTE)
Secrets isolés : PISTE_CLIENT_ID, PISTE_CLIENT_SECRET
"""

from typing import Dict, Any, Optional
from .base import BaseLegalCollector


class FranceLegifranceCollector(BaseLegalCollector):
    jurisdiction_code = "FR"
    source_name = "Légifrance (PISTE)"

    def collect(self, query: str, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        payload = self._base_payload(query)
        payload.update({
            "method": "piste_oauth2",
            "endpoint": "https://api.piste.gouv.fr/dila/legifrance/lf-engine-app",
            "auth_required": True,
            "status": "ready_for_oauth",
            "notes": "Utiliser client_credentials. Secrets uniquement via Vault / env."
        })
        return payload

    def get_oauth_token_request(self) -> Dict[str, str]:
        return {
            "url": "https://oauth.piste.gouv.fr/api/oauth/token",
            "grant_type": "client_credentials",
            "scope": "openid"
        }
