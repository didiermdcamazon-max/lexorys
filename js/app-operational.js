// LEXORYS — Application principale (site opérationnel)

const JURISDICTIONS = {
  FR: "France", LU: "Luxembourg", CH: "Suisse",
  MG: "Madagascar", MC: "Monaco", MA: "Maroc"
};

function initApp() {
  const search = document.getElementById("global-search");
  if (search) {
    search.addEventListener("input", (e) => {
      const q = e.target.value.toLowerCase();
      document.querySelectorAll("[data-searchable]").forEach(el => {
        el.style.display = !q || el.textContent.toLowerCase().includes(q) ? "" : "none";
      });
    });
  }

  const countryFilter = document.getElementById("country-filter");
  if (countryFilter) {
    countryFilter.addEventListener("change", (e) => {
      const code = e.target.value;
      document.querySelectorAll("[data-jurisdiction]").forEach(el => {
        el.style.display = !code || el.dataset.jurisdiction === code ? "" : "none";
      });
    });
  }

  updateNotificationBadge();
}

function updateNotificationBadge() {
  const badge = document.getElementById("notif-badge");
  if (badge) badge.textContent = "3";
}

document.addEventListener("DOMContentLoaded", initApp);
