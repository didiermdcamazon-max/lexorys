-- LEXORYS — Alertes de jurisprudence

CREATE TABLE IF NOT EXISTS jurisprudence_alerts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL,
  query TEXT NOT NULL,
  countries TEXT[] DEFAULT ARRAY['FR','LU','CH','MG','MC','MA'],
  frequency TEXT DEFAULT 'daily',
  active BOOLEAN DEFAULT TRUE,
  last_triggered TIMESTAMPTZ,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_alerts_user_active ON jurisprudence_alerts(user_id, active);
CREATE INDEX IF NOT EXISTS idx_alerts_query ON jurisprudence_alerts USING gin(to_tsvector('french', query));
