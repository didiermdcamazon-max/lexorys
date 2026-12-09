# LEXORYS — API REST

## Endpoints

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/health` | Statut |
| GET | `/api/search?q=&country=` | Recherche par pays |
| GET | `/api/jurisprudence?q=&country=` | Jurisprudence |
| GET | `/api/eu?q=` | Droit de l’UE |
| GET/POST | `/api/alerts` | Alertes |
| GET | `/api/countries` | Pays UE |

## Lancement

```bash
pip install flask requests
python api/app.py
```
