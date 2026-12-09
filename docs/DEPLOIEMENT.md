# LEXORYS — Déploiement sur lexorys.com

## Étapes

### 1. Vercel

1. Aller sur vercel.com
2. Importer le repo `didiermdcamazon-max/lexorys`
3. Framework : Other
4. Deploy

### 2. Domaine

1. Vercel → Settings → Domains
2. Ajouter `lexorys.com`
3. DNS :

```
A       @       76.76.21.21
CNAME   www     cname.vercel-dns.com
```

### 3. HTTPS

Automatique (Let's Encrypt).

### 4. Vérification

- https://lexorys.com
- https://lexorys.com/admin
- https://lexorys.com/api/health
