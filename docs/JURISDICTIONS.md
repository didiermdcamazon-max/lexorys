# LEXORYS — Gestion des juridictions locales

## Juridictions supportées

| Code | Pays | Autorité principale | Source prioritaire | Règles spécifiques |
|------|------|---------------------|--------------------|--------------------|
| MG | Madagascar | CNLEGIS / OMDA | cnlegis.mg | Durée droits voisins 50 ans (Loi 94-036) |
| FR | France | Légifrance / CNC | legifrance.gouv.fr | Droits voisins 70 ans + art. 15 DSM |
| MC | Monaco | Journal de Monaco | journaldemonaco.gouv.mc | Alignement progressif UE |
| MA | Maroc | Secrétariat Général du Gouvernement | sgg.gov.ma | Droit d’auteur loi 2-00 |
| CH | Suisse | Fedlex / IPI | fedlex.admin.ch | LDA suisse |
| LU | Luxembourg | Legilux | legilux.public.lu | Directive DSM applicable |

## Structure de données

```sql
CREATE TABLE IF NOT EXISTS jurisdictions (
  code CHAR(2) PRIMARY KEY,
  name TEXT NOT NULL,
  official_source_url TEXT,
  neighboring_rights_term_years INTEGER,
  press_right_years INTEGER DEFAULT 2,
  notes TEXT
);

INSERT INTO jurisdictions (code, name, official_source_url, neighboring_rights_term_years) VALUES
('MG', 'Madagascar', 'https://www.cnlegis.mg', 50),
('FR', 'France', 'https://www.legifrance.gouv.fr', 70),
('MC', 'Monaco', 'https://journaldemonaco.gouv.mc', 70),
('MA', 'Maroc', 'https://www.sgg.gov.ma', 70),
('CH', 'Suisse', 'https://www.fedlex.admin.ch', 70),
('LU', 'Luxembourg', 'https://legilux.public.lu', 70)
ON CONFLICT (code) DO NOTHING;
```

## Filtrage côté application

```javascript
const JURISDICTIONS = {
  MG: { name: 'Madagascar', term: 50, press: false },
  FR: { name: 'France', term: 70, press: true },
  MC: { name: 'Monaco', term: 70, press: true },
  MA: { name: 'Maroc', term: 70, press: false },
  CH: { name: 'Suisse', term: 70, press: false },
  LU: { name: 'Luxembourg', term: 70, press: true }
};

function getJurisdictionRules(code) {
  return JURISDICTIONS[code] || { name: 'International', term: 50, press: false };
}
```

## Priorités de collecte
1. Madagascar (CNLEGIS)
2. France (Légifrance)
3. Monaco
4. Maroc / Suisse / Luxembourg
5. International
