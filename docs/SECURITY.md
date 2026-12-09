# LEXORYS — Sécurité des données

## Principes
- Chiffrement au repos (AES-256) et en transit (TLS 1.3)
- Moindre privilège
- Journalisation immuable
- Séparation des secrets

## Mesures techniques

| Domaine | Implémentation |
|---------|----------------|
| Base de données | PostgreSQL avec chiffrement disque + SSL obligatoire |
| Stockage objets | Chiffrement serveur (SSE) |
| Secrets | Variables d’environnement / Vault — jamais en code |
| Authentification | MFA obligatoire pour les administrateurs |
| Sessions | Jetons courts, révocables, HttpOnly + Secure |
| Audit | Table `audit_logs` (action, acteur, ressource, horodatage, empreinte) |
| Anonymisation | Décisions de justice avant toute indexation publique |

## Checklist production
- [ ] TLS 1.3 forcé
- [ ] Chiffrement volume PostgreSQL activé
- [ ] Vault ou équivalent pour les secrets
- [ ] MFA admin activée
- [ ] Politique de rétention des logs définie
- [ ] Tests d’intrusion planifiés
