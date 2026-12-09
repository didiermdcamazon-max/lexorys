# LEXORYS — Protection CSRF

## Mécanismes

| Mécanisme | Usage |
|-----------|-------|
| Token CSRF | Formulaires et requêtes POST |
| Header `X-CSRF-Token` | Appels API |
| State OAuth | Flux OAuth (déjà en place) |

## Fonctions

- `generateCSRFToken()`
- `getCSRFToken()`
- `validateCSRFToken(token)`
- `addCSRFToForm(form)`
- `addCSRFHeader(headers)`

## Côté serveur
Vérifier le token reçu contre celui stocké en session.
