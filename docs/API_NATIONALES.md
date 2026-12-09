# LEXORYS — Exploration des API nationales

## Déjà intégrées dans LEXORYS

| Pays | API / Source | Type | Statut |
|------|--------------|------|--------|
| **France** | Légifrance (PISTE) + Judilibre | REST OAuth2 | Intégré |
| **Luxembourg** | Legilux | SPARQL | Intégré |
| **Suisse** | Fedlex | SPARQL | Intégré |
| **Madagascar** | CNLEGIS | HTML/PDF | Intégré |
| **Monaco** | Journal de Monaco | HTML/PDF | Intégré |
| **Maroc** | SGG | PDF | Intégré |

## Autres API nationales explorées

### Allemagne
- **Rechtsinformationen Bund**
- Base URL : `https://testphase.rechtsinformationen.bund.de`
- Type : REST JSON (phase de test)
- Contenu : législation fédérale + jurisprudence
- Standards : ELI, ECLI, LegalDocML

### Belgique
- Moniteur belge + Justel
- Pas d’API REST officielle publique
- Accès via ELI + web/PDF

## Recommandation
Prioriser les sources ELI-compatibles et garder HTML/PDF + Wayback pour les pays sans API.
