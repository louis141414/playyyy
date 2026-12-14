function getStatcounterTagValue(value, fallback = '') {
  const normalized = typeof value === 'string' ? value.trim() : String(value ?? '').trim();
  return normalized ? normalized.slice(0, 30) : fallback;
}

function getStatcounterTags() {
  const isLanderPage = window.location.pathname.includes('/lander/');
  const isNotFoundPage = Boolean(document.body && document.body.classList.contains('not-found-page'));
  const page = isNotFoundPage ? '404' : isLanderPage ? 'lander' : 'home';
  const theme = document.documentElement.dataset.theme || 'system';
  const tags = {
    page: page,
    theme: getStatcounterTagValue(theme, 'system'),
  };

  const utmSource = new URLSearchParams(window.location.search).get('utm_source');
  if (utmSource) {
    tags.source = getStatcounterTagValue(utmSource);
  }

  return tags;
}

function loadStatcounter() {
  if (window.sc_project) return;

  window.sc_project = 13299407;
  window.sc_invisible = 1;
  window.sc_security = 'd0abe929';

  window._statcounter = window._statcounter || [];
  if (!window.__playyyy_statcounter_tags_added) {
    window._statcounter.push({ tags: getStatcounterTags() });
    window.__playyyy_statcounter_tags_added = true;
  }

  const script = document.createElement('script');
  script.src = 'https://www.statcounter.com/counter/counter.js';
  script.async = true;
  script.onerror = () => console.error('Could not load StatCounter tracking script.');
  document.head.appendChild(script);
}

loadStatcounter();
