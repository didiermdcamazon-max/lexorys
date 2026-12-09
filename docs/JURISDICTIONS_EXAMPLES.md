# LEXORYS — Exemples d'utilisation des juridictions

## Python

```python
from neighboring_rights_collector import NeighboringRightsCollector

collector = NeighboringRightsCollector()

metadata = {
    "territory": "MG",
    "publication_year": 1995,
    "title": "Loi n° 94-036"
}

result = collector.assess_by_jurisdiction(metadata)
print(result)
# {'jurisdiction_code': 'MG', 'jurisdiction_name': 'Madagascar', ...}
```

## SQL

```sql
SELECT name, neighboring_rights_term_years, press_right_applicable
FROM jurisdictions
WHERE active = TRUE
ORDER BY code;
```

## JavaScript

```javascript
const j = getJurisdiction("FR");
console.log(j.name, j.term); // France 70
```
