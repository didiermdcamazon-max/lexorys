// LEXORYS — Filtres avancés

function initAdvancedFilters() {
  const form = document.getElementById("advanced-filters");
  if (!form) return;

  form.addEventListener("change", applyFilters);
  form.addEventListener("input", applyFilters);
}

function applyFilters() {
  const country = document.getElementById("filter-country")?.value || "";
  const type = document.getElementById("filter-type")?.value || "";
  const keyword = (document.getElementById("filter-keyword")?.value || "").toLowerCase();
  const dateFrom = document.getElementById("filter-date-from")?.value || "";
  const dateTo = document.getElementById("filter-date-to")?.value || "";

  document.querySelectorAll("[data-filterable]").forEach(el => {
    const elCountry = el.dataset.jurisdiction || "";
    const elType = el.dataset.type || "";
    const elText = el.textContent.toLowerCase();
    const elDate = el.dataset.date || "";

    const matchCountry = !country || elCountry === country;
    const matchType = !type || elType === type;
    const matchKeyword = !keyword || elText.includes(keyword);
    const matchDateFrom = !dateFrom || elDate >= dateFrom;
    const matchDateTo = !dateTo || elDate <= dateTo;

    el.style.display = (matchCountry && matchType && matchKeyword && matchDateFrom && matchDateTo) ? "" : "none";
  });
}

function resetFilters() {
  document.querySelectorAll("#advanced-filters input, #advanced-filters select").forEach(el => {
    if (el.type === "text" || el.type === "date" || el.type === "search") el.value = "";
    else if (el.tagName === "SELECT") el.selectedIndex = 0;
  });
  applyFilters();
}

document.addEventListener("DOMContentLoaded", initAdvancedFilters);
