# LEXORYS — Analyse des performances

## Taille des ressources

| Type | Taille | Observation |
|------|--------|-------------|
| Pages HTML | ~100 Ko total | Léger (index.html = 13 Ko) |
| Scripts JS | ~26 Ko total | Acceptable |
| Images WebP | 64–209 Ko | Optimisées |
| Images JPG/PNG | 143–582 Ko | Certaines encore lourdes |
| **Total projet** | **548 Ko** | Très raisonnable |

## Points forts

- Pages HTML légères
- WebP déjà en place pour les images de refonte
- Service Worker + Workbox
- Lazy loading prévu
- Fallbacks et gestion d’erreurs réseau

## Points d’amélioration

| Priorité | Élément | Recommandation |
|----------|---------|----------------|
| Haute | Images JPG restantes | Convertir en WebP |
| Moyenne | Scripts multiples | Combiner les JS critiques |
| Moyenne | Fonts Google | Self-host ou font-display: swap |

## Recommandations immédiates

1. Convertir les JPG restants en WebP
2. Ajouter loading="lazy" sur toutes les images
3. Précharger les polices critiques
