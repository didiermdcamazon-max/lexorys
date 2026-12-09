# LEXORYS — Fallbacks

## Cas gérés

| Situation | Fallback |
|-----------|----------|
| Langue inconnue | Français (`fr`) |
| Pays non supporté | France (`FR`) |
| Détection IP échouée | France + français |
| Timeout réseau (> 4 s) | France + français |
| Hors ligne | Page `offline.html` + cache |
| Service Worker non supporté | Fonctionnement normal |
