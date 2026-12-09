# LEXORYS — Scopes OAuth

## Google

| Scope | Usage |
|-------|-------|
| `openid` | Identification OpenID Connect |
| `email` | Adresse email |
| `profile` | Nom et photo |

**Scope complet** : `openid email profile`

## GitHub

| Scope | Usage |
|-------|-------|
| `read:user` | Lecture du profil |
| `user:email` | Accès aux emails |

**Scope complet** : `read:user user:email`

## Principe

- Minimum nécessaire uniquement
- Pas de scopes d’écriture
- Pas d’accès aux dépôts
