# LEXORYS — Analyse des certificats TLS

## Vérifications à effectuer

| Contrôle | Commande / Outil | Attendu |
|----------|------------------|---------|
| Chaîne de certificats | `openssl s_client -connect domaine:443` | Chaîne complète |
| Date d’expiration | `openssl x509 -noout -dates` | > 30 jours |
| Algorithme | `openssl x509 -noout -text` | RSA 2048+ ou ECDSA |
| Protocoles | SSL Labs / nmap | TLS 1.2 / 1.3 uniquement |
| HSTS | En-tête réponse | Présent |

## Outils en ligne

| Outil | URL |
|-------|-----|
| SSL Labs | https://www.ssllabs.com/ssltest/ |
| Mozilla Observatory | https://observatory.mozilla.org/ |
| Security Headers | https://securityheaders.com/ |

## Recommandations pour LEXORYS

1. Certificat Let’s Encrypt (renouvellement auto)
2. TLS 1.2 et 1.3 uniquement
3. HSTS : `max-age=63072000; includeSubDomains; preload`
4. Note SSL Labs ≥ A

## Statut
À exécuter sur le domaine de production une fois déployé.
