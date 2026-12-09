# LEXORYS — Détection du pays par IP

## Fonctionnement

1. Au premier chargement (si aucun pays n’est déjà choisi)
2. Appel à `https://ipapi.co/json/`
3. Récupération du `country_code`
4. Application automatique de la langue via `setCountry()`
5. Sauvegarde dans `localStorage`

## Comportement

| Cas | Action |
|-----|--------|
| Premier visite | Détection IP → langue du pays |
| Pays déjà choisi | Pas de détection |
| Échec réseau | Langue par défaut (FR) |
