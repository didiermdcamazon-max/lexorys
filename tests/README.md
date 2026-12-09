# LEXORYS — Tests

## Lancer les tests

```bash
cd /workspace/artifacts/lexorys
python -m unittest tests/test_collectors.py -v
```

## Couverture
- FranceLegifranceCollector (OAuth, search payload)
- LuxembourgLegiluxCollector (SPARQL)
- SwitzerlandFedlexCollector (SPARQL)
- MadagascarCNLEGISCollector
- SecureLegalRouter (routage + quarantaine)
