# LEXORYS — Déploiement continu

## Options de déploiement

### 1. GitHub Pages (activé par défaut)
- Branche : `gh-pages`
- Workflow : `.github/workflows/cd.yml`
- URL typique : `https://didiermdcamazon-max.github.io/lexorys/`

### 2. Vercel (recommandé pour LEXORYS)
1. Connecter le dépôt sur [vercel.com](https://vercel.com)
2. Ajouter les secrets dans GitHub :
   - `VERCEL_TOKEN`
   - `VERCEL_ORG_ID`
   - `VERCEL_PROJECT_ID`
3. Décommenter la section Vercel dans `cd.yml`

### 3. Autre hébergeur
Adapter le workflow selon la cible (Netlify, Cloudflare Pages, etc.).

## Déclenchement
- Automatique à chaque push sur `main`
- Manuel via `workflow_dispatch`
