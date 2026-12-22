const root = document.documentElement;
const themeToggle = document.getElementById('theme-toggle');
const languageToggle = document.getElementById('language-toggle');
const indexToggle = document.getElementById('index-toggle');
const siteIndex = document.getElementById('site-index');

function syncAnchor(lang) {
  const id = decodeURIComponent(location.hash.slice(1));
  if (!id) return;
  const base = id.replace(/-ko$/, '');
  const candidate = lang === 'ko' ? base + '-ko' : base;
  if (id !== candidate && document.getElementById(candidate)) {
    history.replaceState(null, '', '#' + candidate);
    requestAnimationFrame(() => document.getElementById(candidate)?.scrollIntoView());
  }
}

function applyLanguage(lang) {
  const next = lang === 'ko' ? 'ko' : 'en';
  root.dataset.lang = next;
  root.lang = next;
  localStorage.setItem('language', next);
  if (document.body) {
    const pageTitle = next === 'ko' ? document.body.dataset.titleKo : document.body.dataset.titleEn;
    if (pageTitle) document.title = `${pageTitle} · Junggeun Park`;
  }
  if (languageToggle) {
    languageToggle.setAttribute('aria-label', next === 'en' ? '한국어로 전환' : 'Switch to English');
  }
  syncAnchor(next);
}

function closeIndex() {
  if (!siteIndex || !indexToggle) return;
  siteIndex.classList.remove('open');
  siteIndex.setAttribute('aria-hidden', 'true');
  indexToggle.setAttribute('aria-expanded', 'false');
  indexToggle.querySelector('b').textContent = '+';
  document.body.classList.remove('index-open');
}

applyLanguage(root.dataset.lang || 'en');

if (languageToggle) {
  languageToggle.addEventListener('click', () => {
    applyLanguage(root.dataset.lang === 'ko' ? 'en' : 'ko');
  });
}

if (themeToggle) {
  themeToggle.setAttribute('aria-pressed', String(root.dataset.theme === 'dark'));
  themeToggle.addEventListener('click', () => {
    const dark = root.dataset.theme === 'dark';
    if (dark) {
      delete root.dataset.theme;
      localStorage.setItem('theme', 'light');
    } else {
      root.dataset.theme = 'dark';
      localStorage.setItem('theme', 'dark');
    }
    themeToggle.setAttribute('aria-pressed', String(root.dataset.theme === 'dark'));
  });
}

if (indexToggle && siteIndex) {
  indexToggle.addEventListener('click', () => {
    const open = !siteIndex.classList.contains('open');
    if (open) {
      siteIndex.classList.add('open');
      siteIndex.setAttribute('aria-hidden', 'false');
      indexToggle.setAttribute('aria-expanded', 'true');
      indexToggle.querySelector('b').textContent = '×';
      document.body.classList.add('index-open');
    } else {
      closeIndex();
    }
  });

  siteIndex.querySelectorAll('a').forEach((link) => link.addEventListener('click', closeIndex));
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') closeIndex();
  });
}

document.querySelectorAll('.filter').forEach((button) => {
  button.setAttribute('aria-pressed', String(button.classList.contains('active')));
  button.addEventListener('click', () => {
    const filter = button.dataset.filter;
    document.querySelectorAll('.filter').forEach((item) => {
      const active = item.dataset.filter === filter;
      item.classList.toggle('active', active);
      item.setAttribute('aria-pressed', String(active));
    });
    document.querySelectorAll('.note-list-item').forEach((item) => {
      item.hidden = filter !== 'all' && item.dataset.category !== filter;
    });
  });
});

