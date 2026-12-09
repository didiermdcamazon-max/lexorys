-- LEXORYS — Table des juridictions locales

CREATE TABLE IF NOT EXISTS jurisdictions (
  code CHAR(2) PRIMARY KEY,
  name TEXT NOT NULL,
  official_source_url TEXT,
  neighboring_rights_term_years INTEGER DEFAULT 50,
  press_right_applicable BOOLEAN DEFAULT FALSE,
  notes TEXT,
  active BOOLEAN DEFAULT TRUE
);

INSERT INTO jurisdictions (code, name, official_source_url, neighboring_rights_term_years, press_right_applicable) VALUES
('MG', 'Madagascar', 'https://www.cnlegis.mg', 50, FALSE),
('FR', 'France', 'https://www.legifrance.gouv.fr', 70, TRUE),
('MC', 'Monaco', 'https://journaldemonaco.gouv.mc', 70, TRUE),
('MA', 'Maroc', 'https://www.sgg.gov.ma', 70, FALSE),
('CH', 'Suisse', 'https://www.fedlex.admin.ch', 70, FALSE),
('LU', 'Luxembourg', 'https://legilux.public.lu', 70, TRUE)
ON CONFLICT (code) DO UPDATE SET
  name = EXCLUDED.name,
  official_source_url = EXCLUDED.official_source_url,
  neighboring_rights_term_years = EXCLUDED.neighboring_rights_term_years,
  press_right_applicable = EXCLUDED.press_right_applicable;
