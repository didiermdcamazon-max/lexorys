# LEXORYS — Alertes de jurisprudence

## Configuration

| Paramètre | Valeurs |
|-----------|---------|
| Pays | FR, LU, CH, MG, MC, MA (tous par défaut) |
| Fréquence | `realtime`, `daily`, `weekly` |
| Requête | Mots-clés (ex. "RGPD", "propriété littéraire") |

## Usage

```python
from services.alerts.jurisprudence_alerts import JurisprudenceAlertConfig

cfg = JurisprudenceAlertConfig()
alert = cfg.create_alert(
    user_id="user-123",
    query="portabilité des données",
    countries=["FR", "LU"],
    frequency="daily"
)

matches = cfg.match("FR", "Arrêt sur la portabilité des données personnelles")
```
