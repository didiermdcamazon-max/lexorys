# LEXORYS — Optimisations de déploiement

## Cache

| Ressource | Cache-Control | Durée |
|-----------|---------------|-------|
| HTML | max-age=0, must-revalidate | Toujours frais |
| JS / CSS | max-age=31536000, immutable | 1 an |
| Images | max-age=31536000, immutable | 1 an |
| Service Worker | max-age=0, must-revalidate | Toujours frais |

## Autres

- Compression automatique (Brotli/Gzip)
- CDN Edge Vercel
- HTTPS forcé
- Service Worker (cache offline)
