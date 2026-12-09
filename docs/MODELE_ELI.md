# LEXORYS — Découverte du modèle ELI

## Qu’est-ce que ELI ?

**European Legislation Identifier** — standard européen pour identifier et décrire la législation de manière unique.

Ontologie : `http://data.europa.eu/eli/ontology#`
Basé sur **FRBR / FRBRoo**.

## Les 4 piliers

| Pilier | Description |
|--------|-------------|
| **1. Identification** | URI uniques |
| **2. Description** | Métadonnées via l’ontologie ELI |
| **3. Publication** | RDFa ou JSON-LD |
| **4. Synchronisation** | Protocoles de mise à jour |

## Classes principales

| Classe | Niveau FRBR | Description |
|--------|-------------|-------------|
| `eli:LegalResource` | Work | Œuvre juridique |
| `eli:LegalExpression` | Expression | Réalisation linguistique |
| `eli:Format` | Manifestation | Fichier concret |

## Propriétés clés

- `eli:title`
- `eli:date_document`
- `eli:type_document`
- `eli:jurisdiction`
- `eli:id_local`
- `eli:is_realized_by`

## Intérêt pour LEXORYS

Interopérabilité entre FR, LU, CH et sources UE. Compatible avec JOLux.
