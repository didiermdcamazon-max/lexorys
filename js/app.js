// Simple language toggle (placeholder for full FR/EN)
document.querySelectorAll('.lang').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.lang').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
  });
});

// Pause alerts on hover
const alertsScroll = document.querySelector('.alerts-scroll');
if (alertsScroll) {
  alertsScroll.addEventListener('mouseenter', () => alertsScroll.style.animationPlayState = 'paused');
  alertsScroll.addEventListener('mouseleave', () => alertsScroll.style.animationPlayState = 'running');
}

// Country filter configuration
const COUNTRIES = ['Madagascar', 'France', 'Monaco', 'Maroc', 'Suisse', 'Luxembourg'];

function initCountryFilters() {
  const editionSelect = document.querySelector('.edition-select');
  if (editionSelect) {
    editionSelect.addEventListener('change', (e) => {
      const selected = e.target.value;
      localStorage.setItem('lexorys_edition', selected);
      applyCountryFilter(selected);
    });

    // Restore saved edition
    const saved = localStorage.getItem('lexorys_edition');
    if (saved && [...editionSelect.options].some(o => o.value === saved || o.text === saved)) {
      editionSelect.value = saved;
      applyCountryFilter(saved);
    }
  }

  // Library / list page filters
  document.querySelectorAll('.search-bar select').forEach(sel => {
    if (sel.innerHTML.includes('Madagascar') || sel.innerHTML.includes('Tous les pays')) {
      sel.addEventListener('change', () => filterDocuments());
    }
  });
}

function applyCountryFilter(country) {
  if (country === 'Global Edition' || !country) {
    document.querySelectorAll('[data-country]').forEach(el => el.style.display = '');
    return;
  }
  document.querySelectorAll('[data-country]').forEach(el => {
    el.style.display = el.dataset.country === country ? '' : 'none';
  });
}

function filterDocuments() {
  const selects = document.querySelectorAll('.search-bar select');
  let country = 'Tous les pays';
  selects.forEach(s => {
    if (s.options[0] && (s.options[0].text.includes('pays') || s.options[0].text.includes('Tous'))) {
      country = s.value;
    }
  });

  document.querySelectorAll('.doc-item').forEach(item => {
    const text = item.textContent.toLowerCase();
    const match = country === 'Tous les pays' || text.includes(country.toLowerCase());
    item.style.display = match ? '' : 'none';
  });
}

document.addEventListener('DOMContentLoaded', () => {
  initCountryFilters();
});
