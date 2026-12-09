// LEXORYS — Langues par pays

const COUNTRY_LANGUAGES = {
  FR: "fr", LU: "fr", BE: "fr", MC: "fr", MG: "fr", MA: "fr",
  DE: "de", AT: "de",
  IT: "it",
  ES: "es",
  PT: "pt",
  NL: "nl",
  PL: "pl",
  default: "en"
};

const TRANSLATIONS = {
  fr: { home: "Accueil", news: "Actualités", analyses: "Analyses", jurisprudence: "Jurisprudence", legislation: "Législation", resources: "Ressources", search: "Rechercher…", featured: "À la une" },
  de: { home: "Startseite", news: "Aktuelles", analyses: "Analysen", jurisprudence: "Rechtsprechung", legislation: "Gesetzgebung", resources: "Ressourcen", search: "Suchen…", featured: "Im Fokus" },
  it: { home: "Home", news: "Attualità", analyses: "Analisi", jurisprudence: "Giurisprudenza", legislation: "Legislazione", resources: "Risorse", search: "Cerca…", featured: "In evidenza" },
  es: { home: "Inicio", news: "Actualidad", analyses: "Análisis", jurisprudence: "Jurisprudencia", legislation: "Legislación", resources: "Recursos", search: "Buscar…", featured: "Destacado" },
  en: { home: "Home", news: "News", analyses: "Analyses", jurisprudence: "Case law", legislation: "Legislation", resources: "Resources", search: "Search…", featured: "Featured" }
};

function getLanguageForCountry(code) {
  return COUNTRY_LANGUAGES[code] || COUNTRY_LANGUAGES.default;
}

function applyLanguage(lang) {
  const t = TRANSLATIONS[lang] || TRANSLATIONS.en;
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const key = el.dataset.i18n;
    if (t[key]) el.textContent = t[key];
  });
  document.documentElement.lang = lang;
  localStorage.setItem("lexorys-lang", lang);
}

function setCountry(code) {
  const lang = getLanguageForCountry(code);
  applyLanguage(lang);
  localStorage.setItem("lexorys-country", code);
}

document.addEventListener("DOMContentLoaded", () => {
  const saved = localStorage.getItem("lexorys-lang") || "fr";
  applyLanguage(saved);
});
