# LEXORYS — Multilinguisme par pays

## Langues supportées

| Code | Langue | Pays principaux |
|------|--------|-----------------|
| `fr` | Français | FR, LU, BE, MC, MG, MA |
| `de` | Allemand | DE, AT |
| `it` | Italien | IT |
| `es` | Espagnol | ES |
| `en` | Anglais | Autres pays UE (défaut) |

## Fonctionnement

1. Sélection d’un pays → langue associée
2. Traduction des éléments `[data-i18n]`
3. Sauvegarde dans `localStorage`

## Usage

```javascript
setCountry("DE"); // → allemand
setCountry("IT"); // → italien
setCountry("ES"); // → espagnol
```
