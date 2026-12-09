// LEXORYS — Gestion des juridictions locales (frontend)

const JURISDICTIONS = {
  MG: { name: "Madagascar", term: 50, press: false, source: "CNLEGIS" },
  FR: { name: "France", term: 70, press: true, source: "Légifrance" },
  MC: { name: "Monaco", term: 70, press: true, source: "Journal de Monaco" },
  MA: { name: "Maroc", term: 70, press: false, source: "SGG" },
  CH: { name: "Suisse", term: 70, press: false, source: "Fedlex" },
  LU: { name: "Luxembourg", term: 70, press: true, source: "Legilux" }
};

function getJurisdiction(code) {
  return JURISDICTIONS[code] || { name: "International", term: 50, press: false, source: "Multiple" };
}

function displayJurisdictionBadge(code) {
  const j = getJurisdiction(code);
  return `<span class="jurisdiction-badge" data-code="${code}">${j.name}</span>`;
}
