# LEXORYS — Statut des API par pays

## Intégration actuelle

| Pays | Code | Collecteur | Type | Statut |
|------|------|------------|------|--------|
| France | FR | `france_legifrance.py` | REST OAuth2 (PISTE) | Intégré |
| Luxembourg | LU | `luxembourg_legilux.py` | SPARQL (Legilux) | Intégré + méthodes avancées |
| Suisse | CH | `switzerland_fedlex.py` | SPARQL (Fedlex) | Intégré + méthodes avancées |
| Madagascar | MG | `html_pdf_collectors.py` | HTML/PDF + Wayback | Intégré (pas d’API REST publique) |
| Monaco | MC | `html_pdf_collectors.py` | HTML/PDF | Intégré (pas d’API REST publique) |
| Maroc | MA | `html_pdf_collectors.py` | PDF | Intégré (pas d’API REST publique) |

## Routeur
`SecureLegalRouter` route automatiquement vers le bon collecteur selon le code pays.

## Jurisprudence multi-pays
`jurisprudence_multi.py` couvre les 6 pays.
