# LEXORYS — Exploration des API juridiques belges

## Sources officielles

| Source | Type | Accès | Contenu |
|--------|------|-------|---------|
| **Moniteur belge** | Web + PDF | Consultation | Textes depuis 1997 (PDF), ELI |
| **Justel** | Base consolidée | Interface web | Législation consolidée depuis 1994 |
| **ejustice.just.fgov.be** | Portail | Web | Accès unifié Moniteur + Justel |
| **ELI belge** | URI | Ouvert | `https://www.ejustice.just.fgov.be/eli/{type}/{yyyy}/{mm}/{dd}/{numac}/justel` |

## Points importants

- **Pas d’API REST officielle publique** identifiée pour le Moniteur belge ou Justel.
- Les textes sont accessibles via **ELI** et pages web / PDF.
- Langues : français, néerlandais, allemand.

## Projets communautaires

| Projet | Description |
|--------|-------------|
| **OpenJustice.be** | Accès ouvert à la jurisprudence belge |
| **be-eli-mcp** | Serveur MCP pour récupérer métadonnées et texte via ELI |

## Recommandation pour LEXORYS

1. Collecteur HTML/PDF sur ejustice.just.fgov.be
2. Exploitation des URI ELI
3. Archivage Wayback en complément

Belgique **non encore intégrée** dans LEXORYS.
