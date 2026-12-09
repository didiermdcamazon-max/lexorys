# LEXORYS — Cache offline implémenté

## Stratégie

**Network-first** avec fallback cache :

1. Tentative réseau
2. Si succès → mise en cache + réponse
3. Si échec → réponse depuis le cache
4. Si rien en cache → `offline.html`

## Pré-cache

Pages principales + scripts critiques.

## Fichier
`sw.js` (version `lexorys-offline-v1`)
