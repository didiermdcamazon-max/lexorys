# LEXORYS — Intégration continue

## GitHub Actions

Le workflow `.github/workflows/ci.yml` s’exécute automatiquement :

- à chaque push sur `main`
- à chaque pull request vers `main`

### Étapes
1. Checkout du code
2. Installation de Python 3.11
3. Exécution des tests unitaires (`tests/test_collectors.py`)
4. Vérification de la syntaxe des collecteurs

### Badge (à ajouter dans le README)

```markdown
![CI](https://github.com/didiermdcamazon-max/lexorys/actions/workflows/ci.yml/badge.svg)
```
