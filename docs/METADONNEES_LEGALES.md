# LEXORYS — Analyse des métadonnées légales

## Standards principaux

### 1. ELI (European Legislation Identifier)
- **Ontologie** : `http://data.europa.eu/eli/ontology#`
- **Basé sur** : FRBR / FRBRoo
- **Piliers** : Identification, Description, Publication, Synchronisation

#### Propriétés clés ELI
| Propriété | Description |
|-----------|-------------|
| `eli:title` | Titre |
| `eli:date_document` | Date du document |
| `eli:type_document` | Type (loi, règlement…) |
| `eli:jurisdiction` | Juridiction |
| `eli:id_local` | Identifiant local (NOR, etc.) |

### 2. JOLux
- Utilisé par Legilux (LU) et Fedlex (CH)
- Basé sur FRBR

## Métadonnées par juridiction LEXORYS

| Pays | Standard | Identifiants typiques |
|------|----------|-----------------------|
| FR | ELI + Légifrance | NOR, LEGIARTI, CID |
| LU | JOLux + ELI | URI Legilux |
| CH | JOLux | RS |
| MG | Local / PDF | Numéro de loi |
| MC | Local | Journal de Monaco |
| MA | Local | Dahir, décret |

## Recommandation
Normaliser vers un modèle interne basé sur ELI/FRBR tout en conservant les identifiants sources.
