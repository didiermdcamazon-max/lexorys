"""
LEXORYS — Gestion des erreurs de collecte
"""

class CollectionError(Exception):
    def __init__(self, message: str, code: str = "COLLECTION_ERROR", jurisdiction: str = None):
        self.message = message
        self.code = code
        self.jurisdiction = jurisdiction
        super().__init__(message)

    def to_dict(self) -> dict:
        return {
            "error": self.message,
            "status": "error",
            "code": self.code,
            "jurisdiction": self.jurisdiction
        }


ERROR_CODES = {
    "EMPTY_QUERY": "La requête de recherche est vide",
    "UNSUPPORTED_JURISDICTION": "Juridiction non supportée",
    "COLLECTOR_EXCEPTION": "Erreur interne du collecteur",
    "JURISPRUDENCE_ERROR": "Erreur lors de la collecte jurisprudence",
    "AUTH_FAILED": "Échec d'authentification (secrets manquants ou invalides)",
    "RATE_LIMIT": "Quota dépassé",
    "NETWORK_ERROR": "Erreur réseau ou timeout",
    "PARSE_ERROR": "Réponse invalide de la source"
}
