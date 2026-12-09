# LEXORYS — Exemples de code sécurité & RGPD

## 1. Enregistrement d’audit (Python)

```python
import hashlib
from datetime import datetime

def record_audit(action: str, actor: str, resource_id: str) -> dict:
    payload = f"{action}:{resource_id}:{actor}"
    return {
        "action": action,
        "actor": actor,
        "resource_id": resource_id,
        "timestamp": datetime.utcnow().isoformat(),
        "sha256": hashlib.sha256(payload.encode()).hexdigest()
    }
```

## 2. Suppression de compte RGPD (SQL)

```sql
-- Anonymisation + journalisation
UPDATE users
SET email = NULL,
    name = 'anonymized',
    deleted_at = NOW()
WHERE id = $1;

INSERT INTO audit_logs (action, actor, resource_id, created_at, sha256)
VALUES (
  'account_erasure',
  'system',
  $1,
  NOW(),
  encode(sha256(($1::text || 'account_erasure')::bytea), 'hex')
);
```

## 3. Consentement côté client (JavaScript)

```javascript
function setConsent(type, granted) {
  localStorage.setItem(`lexorys_consent_${type}`, granted ? '1' : '0');
  document.dispatchEvent(new CustomEvent('consent-updated', { detail: { type, granted } }));
}

function hasConsent(type) {
  return localStorage.getItem(`lexorys_consent_${type}`) === '1';
}
```

## 4. Vérification de moindre privilège (pseudo)

```python
def can_publish(user_role: str, document_status: str) -> bool:
    allowed = {
        "redacteur": ["draft", "translation_pending"],
        "juriste": ["rights_pending", "verified"],
        "directeur": ["editorial_review", "approved"]
    }
    return document_status in allowed.get(user_role, [])
```
