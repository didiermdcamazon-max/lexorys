// LEXORYS — Sélecteur de pays + langue

function renderCountrySelector(containerId) {
  const el = document.getElementById(containerId);
  if (!el) return;

  const countries = [
    { code: "FR", name: "France" },
    { code: "DE", name: "Allemagne" },
    { code: "IT", name: "Italie" },
    { code: "ES", name: "Espagne" },
    { code: "LU", name: "Luxembourg" },
    { code: "BE", name: "Belgique" },
    { code: "CH", name: "Suisse" },
    { code: "MG", name: "Madagascar" },
    { code: "MC", name: "Monaco" },
    { code: "MA", name: "Maroc" },
    { code: "EU", name: "Union européenne" }
  ];

  const current = localStorage.getItem("lexorys-country") || "FR";

  el.innerHTML = `
    <select id="country-select" style="padding:8px 12px;border-radius:6px;border:1px solid #ddd;">
      ${countries.map(c => `<option value="${c.code}" ${c.code === current ? "selected" : ""}>${c.name}</option>`).join("")}
    </select>
  `;

  document.getElementById("country-select").onchange = (e) => {
    const code = e.target.value;
    if (typeof setCountry === "function") setCountry(code);
    else localStorage.setItem("lexorys-country", code);
    location.reload();
  };
}

document.addEventListener("DOMContentLoaded", () => renderCountrySelector("country-selector"));
