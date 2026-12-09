# LEXORYS — Politique de cookies

## Cookies utilisés

| Nom | Finalité | Durée | Type |
|-----|----------|-------|------|
| `lexorys_session` | Authentification | Session | Strictement nécessaire |
| `lexorys_lang` | Langue préférée (FR/EN) | 1 an | Préférence |
| `lexorys_edition` | Édition (MG/FR/MC/International) | 1 an | Préférence |
| `lexorys_consent_*` | Mémorisation des consentements | 1 an | Préférence |
| Analytics (si activé) | Mesure d’audience anonymisée | 13 mois | Statistique (consentement) |

## Consentement
- Les cookies strictement nécessaires sont déposés sans consentement préalable.
- Les cookies de préférence et statistiques nécessitent un consentement explicite.
- Un bandeau ou panneau de gestion des cookies est affiché à la première visite.

## Gestion
L’utilisateur peut modifier ses choix à tout moment via le lien « Gérer les cookies » en pied de page.

## Exemple de code (front)

```javascript
function acceptCookies(categories) {
  categories.forEach(cat => {
    localStorage.setItem(`lexorys_consent_${cat}`, '1');
  });
  localStorage.setItem('lexorys_consent_date', new Date().toISOString());
  hideCookieBanner();
}

function rejectNonEssential() {
  localStorage.setItem('lexorys_consent_analytics', '0');
  localStorage.setItem('lexorys_consent_date', new Date().toISOString());
  hideCookieBanner();
}
```

## Mise à jour
Cette politique est mise à jour en cas de modification des cookies utilisés. Date de dernière mise à jour : 9 décembre 2026.
