# LEXORYS — Gestion des notifications

## Types de notifications

| Type | Déclencheur | Canal |
|------|-------------|-------|
| Nouvelle décision | Collecte jurisprudence | Email / in-app |
| Alerte réglementaire | Veille par juridiction | Email |
| Capture Wayback | Archivage réussi | In-app |
| Revue quarantaine | Document en attente | In-app |

## Structure

```sql
CREATE TABLE IF NOT EXISTS notifications (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID,
  type TEXT NOT NULL,
  title TEXT,
  body TEXT,
  link TEXT,
  read BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMPTZ DEFAULT NOW()
);
```

## Frontend (exemple)

```javascript
function showNotification(title, body) {
  if (Notification.permission === "granted") {
    new Notification(title, { body });
  }
}
```
