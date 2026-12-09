# LEXORYS — API juridiques (6 juridictions)

## Vue d'ensemble

| Code | Juridiction | Source | Type | Auth |
|------|-------------|--------|------|------|
| FR | France | Légifrance (PISTE) | REST | OAuth2 |
| LU | Luxembourg | Legilux | SPARQL | Aucune |
| CH | Suisse | Fedlex | SPARQL | Aucune |
| MG | Madagascar | CNLEGIS | HTML/PDF | Aucune |
| MC | Monaco | Journal de Monaco | HTML/PDF | Aucune |
| MA | Maroc | SGG | PDF | Aucune |

## Utilisation

```python
from legal_api_collector import LegalAPICollector

collector = LegalAPICollector()

# France
result = collector.collect("FR", "code de commerce")
print(result)

# Luxembourg
result = collector.collect("LU", "loi protection données")

# Liste
print(collector.list_supported())
```

## Prochaines étapes
1. Implémenter le flux OAuth2 PISTE pour la France
2. Ajouter des requêtes SPARQL types pour LU et CH
3. Brancher la collecte HTML/PDF + Wayback pour MG, MC, MA
4. Intégrer au pipeline de quarantaine
