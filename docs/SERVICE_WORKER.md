# LEXORYS — Configuration du Service Worker

## Fichier actif
`sw.js` (Workbox)

## Stratégies

| Ressource | Stratégie | Cache | Expiration |
|-----------|-----------|-------|------------|
| Pages HTML | NetworkFirst | lexorys-pages | 40 / 7 jours |
| Scripts & CSS | StaleWhileRevalidate | lexorys-assets | — |
| Images | CacheFirst | lexorys-images | 80 / 30 jours |
| Hors ligne | Catch handler | offline.html | — |

## Enregistrement
`js/sw-register.js` → `/sw.js`
