# LEXORYS — Analyse des données JOLux

## Qu’est-ce que JOLux ?

JOLux est une ontologie RDF pour décrire les **ressources législatives** et leurs relations.
Elle adapte le modèle **FRBR** au domaine juridique.

Utilisée par :
- **Legilux** (Luxembourg)
- **Fedlex** (Suisse)

## Niveaux d’abstraction (FRBR)

| Niveau | Classe JOLux | Description |
|--------|--------------|-------------|
| Œuvre abstraite | `ComplexWork` | Ressource législative abstraite |
| Œuvre | `Work` / `Act` | Acte législatif |
| Expression | `Expression` | Réalisation linguistique |
| Manifestation | `Manifestation` | Format concret (PDF, HTML…) |

## Propriétés principales

| Propriété | Rôle |
|-----------|------|
| `jolux:isRealizedBy` | Lie un Act à son Expression |
| `jolux:title` | Titre |
| `jolux:dateApplicability` | Date d’entrée en vigueur |
| `jolux:language` | Langue |

## Intérêt pour LEXORYS

1. Interrogeable via SPARQL (Legilux + Fedlex)
2. Normalisation possible vers le modèle interne ELI/FRBR
3. Multi-langues
4. Historique des consolidations
