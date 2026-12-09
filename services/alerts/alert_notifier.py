"""
LEXORYS — Déclenchement des alertes → notifications
"""

from typing import Dict, List
from .jurisprudence_alerts import JurisprudenceAlertConfig


class AlertNotifier:
    def __init__(self, alert_config: JurisprudenceAlertConfig):
        self.alert_config = alert_config
        self.notifications: List[Dict] = []

    def process_new_decision(self, country: str, title: str, text: str, link: str = None) -> List[Dict]:
        matches = self.alert_config.match(country, f"{title} {text}")
        created = []
        for alert in matches:
            notif = {
                "type": "decision",
                "title": f"Alerte jurisprudence : {alert['query']}",
                "body": title,
                "jurisdiction": country,
                "link": link,
                "alert_id": alert["id"],
                "user_id": alert["user_id"]
            }
            self.notifications.append(notif)
            created.append(notif)
            alert["last_triggered"] = __import__("datetime").datetime.utcnow().isoformat()
        return created

    def get_user_notifications(self, user_id: str) -> List[Dict]:
        return [n for n in self.notifications if n["user_id"] == user_id]
