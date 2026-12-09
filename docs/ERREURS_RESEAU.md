# LEXORYS — Gestion des erreurs réseau

## Cas gérés

| Erreur | Comportement |
|--------|--------------|
| Hors ligne | Message + fallback cache |
| Timeout (> 8 s) | Retry automatique (2 fois) |
| Erreur serveur | Message utilisateur |
| Échec après retries | Message + fallback |

## Fonctions

- `fetchWithRetry(url, options, retries)`
- `showNetworkError(message)`
- Événements `online` / `offline`
