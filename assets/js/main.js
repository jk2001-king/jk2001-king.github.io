const root = document.documentElement;
const themeToggle = document.getElementById('theme-toggle');
const languageToggle = document.getElementById('language-toggle');
const indexToggle = document.getElementById('index-toggle');
const siteIndex = document.getElementById('site-index');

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
  themeToggle.addEventListener('click', () => {
    const dark = root.dataset.theme === 'dark';
    if (dark) {
      delete root.dataset.theme;
      localStorage.setItem('theme', 'light');
    } else {
      root.dataset.theme = 'dark';
      localStorage.setItem('theme', 'dark');
    }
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
  button.addEventListener('click', () => {
    document.querySelectorAll('.filter').forEach((item) => item.classList.remove('active'));
    button.classList.add('active');
    const filter = button.dataset.filter;
    document.querySelectorAll('.note-list-item').forEach((item) => {
      item.hidden = filter !== 'all' && item.dataset.category !== filter;
    });
  });
});
