# LEXORYS — Gestion des secrets (Vault)

## Objectif
Aucun secret (clés API, mots de passe, jetons) ne doit apparaître dans le code ou les dépôts.

## Architecture cible
- HashiCorp Vault (ou équivalent cloud : AWS Secrets Manager, GCP Secret Manager)
- Injection au runtime via variables d’environnement
- Rotation automatique des secrets critiques

## Secrets à protéger

| Secret | Usage | Rotation |
|--------|-------|----------|
| `DATABASE_URL` | Connexion PostgreSQL | 90 jours |
| `WAYBACK_API_KEY` | Internet Archive SPN2 | 180 jours |
| `SMTP_PASSWORD` | Envoi newsletters | 90 jours |
| `JWT_SECRET` | Signatures de session | 30 jours |
| `ENCRYPTION_KEY` | Chiffrement champs sensibles | Manuel / incident |

## Exemple d’accès (pseudo)

```python
import os

def get_secret(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(f"Secret manquant : {name}")
    return value

db_url = get_secret("DATABASE_URL")
```

## Checklist
- [ ] Vault déployé et authentifié (AppRole ou Kubernetes)
- [ ] Secrets injectés au démarrage des services
- [ ] Aucun secret dans les fichiers de configuration versionnés
- [ ] Politique de rotation documentée
- [ ] Journal d’accès aux secrets activé
