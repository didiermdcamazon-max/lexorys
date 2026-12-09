# LEXORYS — Gestion des erreurs OAuth

## Erreurs gérées

| Code | Message | Cause |
|------|---------|-------|
| `access_denied` | Accès refusé | Utilisateur a annulé |
| `invalid_state` | État de sécurité invalide | CSRF ou session expirée |
| `missing_code` | Code manquant | Callback incomplet |
| `server_error` | Erreur fournisseur | Problème côté Google/GitHub |

## Comportement

1. Détection de l’erreur dans le callback
2. Affichage d’un message clair
3. Journalisation console
4. Pas de redirection en cas d’erreur
