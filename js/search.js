// LEXORYS — Moteur de recherche simple (client-side)
function initSearch() {
  const input = document.querySelector('#global-search, input[type="search"]');
  if (!input) return;

  input.addEventListener('input', () => {
    const q = input.value.toLowerCase().trim();
    document.querySelectorAll('[data-searchable]').forEach(el => {
      const text = el.textContent.toLowerCase();
      el.style.display = !q || text.includes(q) ? '' : 'none';
    });
  });
}

document.addEventListener('DOMContentLoaded', initSearch);
