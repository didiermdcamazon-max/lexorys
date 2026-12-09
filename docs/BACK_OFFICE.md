# LEXORYS — Accès Back Office

## Objectif
Interface d’administration pour gérer le site, les contenus, les utilisateurs et les paramètres.

## Modules prévus

| Module | Fonctions |
|--------|-----------|
| **Dashboard** | Statistiques, alertes, activité récente |
| **Contenus** | Actualités, analyses, dossiers, jurisprudence |
| **Juridictions** | Activation/désactivation des pays, sources |
| **Alertes** | Gestion des alertes jurisprudence |
| **Utilisateurs** | Rôles, permissions, invitations |
| **Notifications** | Historique, templates |
| **Paramètres** | Langues, cache, sécurité |
| **Logs** | Activité, erreurs, collectes |

## Rôles

| Rôle | Droits |
|------|--------|
| Super Admin | Tout |
| Éditeur | Contenus + alertes |
| Analyste | Lecture + exports |
| Support | Utilisateurs (lecture) |

## Structure

```
/admin
  /dashboard
  /contents
  /jurisdictions
  /alerts
  /users
  /settings
  /logs
```
