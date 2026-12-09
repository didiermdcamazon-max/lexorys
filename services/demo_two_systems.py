"""
LEXORYS — Démo opérationnelle des 2 systèmes
1. Collecte jurisprudence multi-pays
2. Alertes → Notifications
"""

from services.collectors.router import SecureLegalRouter
from services.alerts.jurisprudence_alerts import JurisprudenceAlertConfig
from services.alerts.alert_notifier import AlertNotifier


def demo():
    router = SecureLegalRouter()
    alerts = JurisprudenceAlertConfig()
    notifier = AlertNotifier(alerts)

    alert = alerts.create_alert("demo-user", "RGPD", ["FR", "LU"], "daily")
    print(f"Alerte créée : {alert['id']}")

    result = router.collect_jurisprudence("FR", "portabilité des données")
    print(f"Collecte FR : {result['source_name']}")

    notifs = notifier.process_new_decision(
        "FR",
        "Arrêt sur la portabilité des données (RGPD)",
        "La Cour précise les conditions du droit à la portabilité.",
        "/jurisprudence/demo"
    )
    print(f"Notifications générées : {len(notifs)}")
    if notifs:
        print(f"  → {notifs[0]['title']}")

    all_results = router.collect_all_jurisprudence("protection des données")
    print(f"Pays couverts : {list(all_results['results'].keys())}")

    print("\nLes 2 systèmes sont opérationnels.")


if __name__ == "__main__":
    demo()
