# LEXORYS — Gestion du cache navigateur

## Stratégie

| Type | Cache |
|------|-------|
| Pages HTML | Cache-first + mise à jour en arrière-plan |
| JS / CSS | Cache-first |
| Images | Cache-first |
| API / données dynamiques | Network-first |

## Service Worker

- Fichier : `sw.js`
- Cache : `lexorys-v1`
- Nettoyage des anciennes versions à l’activation

## Mise à jour

Incrémenter `CACHE_NAME` (ex. `lexorys-v2`) pour forcer le rafraîchissement.
