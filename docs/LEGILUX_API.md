# LEXORYS — Intégration API Legilux

## Endpoint
`https://data.legilux.public.lu/sparql`

## Collecteur
`services/collectors/luxembourg_legilux.py`

### Méthodes
- `search_by_title(term)`
- `search_by_type(doc_type)`
- `recent_acts(limit)`
- `search_by_date_range(start, end)`
- `get_by_uri(uri)`

## Usage via le routeur

```python
from services.collectors.router import SecureLegalRouter

router = SecureLegalRouter()
result = router.collect("LU", "protection des données")
print(result["sparql_query"])
```

## Modèles
- JOLux
- ELI
