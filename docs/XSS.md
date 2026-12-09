# LEXORYS — Protection XSS

## Mesures

| Mesure | Description |
|--------|-------------|
| **Échappement HTML** | `escapeHTML()` encode les caractères spéciaux |
| **Sanitisation** | `sanitizeInput()` retire scripts et handlers |
| **textContent** | `safeSetText()` évite l’interprétation HTML |
| **CSP** | Content-Security-Policy |

## Fonctions

- `escapeHTML(str)`
- `sanitizeInput(input)`
- `safeSetText(el, text)`
- `safeSetHTML(el, html)`
- `createSafeElement(tag, text, attrs)`

## Bonnes pratiques

1. Utiliser `textContent` plutôt que `innerHTML` pour du texte utilisateur
2. Échapper les données avant affichage
3. Valider côté serveur également
