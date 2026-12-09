# LEXORYS — Exploration des API européennes

## Source principale : CELLAR / EUR-Lex

| Élément | Détail |
|---------|--------|
| **Endpoint SPARQL** | `https://publications.europa.eu/webapi/rdf/sparql` |
| **Modèle** | Common Data Model (CDM) — basé sur FRBR |
| **Contenu** | Traités, règlements, directives, décisions, jurisprudence CJUE |
| **Volume** | > 2,7 millions de documents |
| **Authentification** | Aucune (public) |

## Identifiants clés

| Identifiant | Exemple |
|-------------|---------|
| **CELEX** | `32016R0679` (RGPD) |
| **ELI** | `http://data.europa.eu/eli/reg/2016/679/oj` |
| **ECLI** | `ECLI:EU:C:2018:353` |

## Intérêt pour LEXORYS

1. Couverture complète du droit de l’UE
2. Compatible avec le modèle ELI/FRBR
3. Pas de clé API requise pour SPARQL
4. Jurisprudence CJUE incluse

## Recommandation

Créer un collecteur `eu_cellar.py` sur le modèle Legilux/Fedlex.

## Statut
Non encore intégré dans LEXORYS.
