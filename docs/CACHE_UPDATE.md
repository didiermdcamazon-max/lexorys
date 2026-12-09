# LEXORYS — Gestion des mises à jour du cache

## Mécanisme

1. Vérification via `registration.update()`
2. Détection d’un nouveau Service Worker
3. Banniere « Une mise à jour est disponible »
4. Bouton « Actualiser » → `skipWaiting()` + rechargement
5. Ancien cache nettoyé à l’activation

## Fichiers

- `js/cache-update.js`
- `sw-workbox.js`
