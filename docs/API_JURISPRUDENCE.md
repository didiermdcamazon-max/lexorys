# LEXORYS — Intégration API Jurisprudence

## Sources disponibles

| Source | Type | Accès | Couverture |
|--------|------|-------|------------|
| **Légifrance (PISTE)** | REST | OAuth2 | Jurisprudence administrative et judiciaire |
| **Judilibre** (Cour de cassation) | REST / Open data | Ouvert ou clé | Arrêts de la Cour de cassation |
| **Conseil d'État** | Open data | Ouvert | Décisions administratives |
| **CJUE** | EUR-Lex / LexAPI | Clé ou ouvert | Jurisprudence européenne |

## Collecteur proposé

```python
# services/collectors/jurisprudence.py
class JurisprudenceCollector:
    def search_cassation(self, query: str):
        # Appel Judilibre ou Légifrance /search fond=JURI
        pass

    def search_cjue(self, query: str):
        # EUR-Lex ou LexAPI
        pass
```

## Prochaine étape
Brancher le collecteur France (`FranceLegifranceCollector`) avec `fond="JURI"` pour la jurisprudence.
