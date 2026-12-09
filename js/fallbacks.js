// LEXORYS — Fallbacks (langue, pays, cache, réseau)

const FALLBACKS = {
  language: "fr",
  country: "FR",
  offlinePage: "/offline.html"
};

function applyLanguageWithFallback(lang) {
  const available = ["fr", "de", "it", "es", "en"];
  const safeLang = available.includes(lang) ? lang : FALLBACKS.language;
  if (typeof applyLanguage === "function") applyLanguage(safeLang);
  return safeLang;
}

function setCountryWithFallback(code) {
  const known = ["FR", "DE", "IT", "ES", "LU", "BE", "AT", "PT", "NL", "PL", "MG", "MC", "MA", "CH"];
  const safeCode = known.includes(code) ? code : FALLBACKS.country;
  if (typeof setCountry === "function") setCountry(safeCode);
  return safeCode;
}

async function detectCountryWithFallback() {
  try {
    const res = await fetch("https://ipapi.co/json/", { signal: AbortSignal.timeout(4000) });
    if (!res.ok) throw new Error("HTTP error");
    const data = await res.json();
    const code = (data.country_code || "").toUpperCase();
    return setCountryWithFallback(code);
  } catch (e) {
    console.warn("IP detection failed, using fallback", e);
    return setCountryWithFallback(FALLBACKS.country);
  }
}

function showOfflineFallback() {
  if (!navigator.onLine) {
    document.body.innerHTML = `<div style="padding:40px;text-align:center;"><h1>Hors ligne</h1><p>Version en cache.</p><a href="/index.html">Accueil</a></div>`;
  }
}

window.addEventListener("offline", showOfflineFallback);

window.LEXORYS_FALLBACKS = { applyLanguageWithFallback, setCountryWithFallback, detectCountryWithFallback };
