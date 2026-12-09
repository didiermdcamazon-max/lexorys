"""
LEXORYS — Configuration des alertes de jurisprudence
Multi-pays : FR, LU, CH, MG, MC, MA
"""

from typing import Dict, List, Optional
from datetime import datetime


class JurisprudenceAlertConfig:
    def __init__(self):
        self.alerts: List[Dict] = []

    def create_alert(
        self,
        user_id: str,
        query: str,
        countries: Optional[List[str]] = None,
        frequency: str = "daily"
    ) -> Dict:
        if countries is None:
            countries = ["FR", "LU", "CH", "MG", "MC", "MA"]

        alert = {
            "id": f"alert-{len(self.alerts)+1}",
            "user_id": user_id,
            "query": query,
            "countries": countries,
            "frequency": frequency,
            "active": True,
            "created_at": datetime.utcnow().isoformat(),
            "last_triggered": None
        }
        self.alerts.append(alert)
        return alert

    def list_alerts(self, user_id: str) -> List[Dict]:
        return [a for a in self.alerts if a["user_id"] == user_id and a["active"]]

    def deactivate(self, alert_id: str) -> bool:
        for a in self.alerts:
            if a["id"] == alert_id:
                a["active"] = False
                return True
        return False

    def match(self, country: str, text: str) -> List[Dict]:
        matches = []
        for alert in self.alerts:
            if not alert["active"]:
                continue
            if country not in alert["countries"]:
                continue
            if alert["query"].lower() in text.lower():
                matches.append(alert)
        return matches
