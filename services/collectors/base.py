"""
LEXORYS — Interface commune des collecteurs juridiques
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import hashlib
from datetime import datetime


class BaseLegalCollector(ABC):
    jurisdiction_code: str = ""
    source_name: str = ""

    def __init__(self):
        self.collected_at = None

    @abstractmethod
    def collect(self, query: str, metadata: Optional[Dict] = None) -> Dict[str, Any]:
        pass

    def _base_payload(self, query: str) -> Dict[str, Any]:
        return {
            "jurisdiction": self.jurisdiction_code,
            "source_name": self.source_name,
            "query": query,
            "collected_at": datetime.utcnow().isoformat(),
            "sha256": hashlib.sha256(f"{self.jurisdiction_code}:{query}".encode()).hexdigest(),
            "status": "pending"
        }
