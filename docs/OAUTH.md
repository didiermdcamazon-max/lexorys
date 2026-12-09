# LEXORYS — Authentification OAuth

## Fournisseurs

| Fournisseur | Usage |
|-------------|-------|
| Google | Connexion admin |
| GitHub | Connexion admin |

## Flux

1. Clic sur « Continuer avec… »
2. Redirection vers le fournisseur
3. Callback avec `code` + `state`
4. Échange du code contre un token (côté backend)
5. Session créée

## Sécurité

- Vérification du `state` (CSRF)
- Échange du code uniquement côté serveur
- Tokens en HTTP-only cookies
- HTTPS obligatoire
