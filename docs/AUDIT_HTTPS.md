# LEXORYS — Audit sécurité HTTPS

## État actuel

| Contrôle | Statut | Observation |
|----------|--------|-------------|
| Liens HTTP non sécurisés | OK | Aucun `http://` détecté |
| Scripts externes | OK | Workbox via HTTPS |
| En-têtes de sécurité | À configurer | Absents pour l’instant |
| Mixed content | OK | Aucun contenu mixte |

## En-têtes recommandés

```
Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: geolocation=(), camera=(), microphone=()
Content-Security-Policy: default-src 'self'; script-src 'self' https://storage.googleapis.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https:; connect-src 'self' https://ipapi.co https://publications.europa.eu;
```

## Recommandations

1. Forcer HTTPS
2. Ajouter les en-têtes de sécurité
3. Activer HSTS après validation
4. CSP en mode report-only d’abord
