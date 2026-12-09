-- LEXORYS — Notifications multi-pays

ALTER TABLE notifications ADD COLUMN IF NOT EXISTS jurisdiction_code CHAR(2);

CREATE INDEX IF NOT EXISTS idx_notifications_jurisdiction ON notifications(jurisdiction_code, read);
