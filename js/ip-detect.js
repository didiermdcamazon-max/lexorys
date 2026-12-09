// LEXORYS — Détection du pays par IP

async function detectCountryByIP() {
  try {
    const res = await fetch("https://ipapi.co/json/");
    if (!res.ok) throw new Error("IP lookup failed");
    const data = await res.json();
    const code = (data.country_code || "").toUpperCase();
    if (code) {
      localStorage.setItem("lexorys-country-detected", code);
      if (typeof setCountry === "function") {
        setCountry(code);
      }
      return code;
    }
  } catch (e) {
    console.warn("Détection IP indisponible", e);
  }
  return null;
}

function initIPDetection() {
  const saved = localStorage.getItem("lexorys-country");
  if (!saved) {
    detectCountryByIP();
  }
}

document.addEventListener("DOMContentLoaded", initIPDetection);
