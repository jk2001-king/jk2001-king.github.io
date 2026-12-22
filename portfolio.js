(function () {
  'use strict';
  const root = document.documentElement;
  const profile = document.querySelector('[data-portfolio-version]');
  if (!profile) return;
  root.dataset.portfolioVersion = profile.dataset.portfolioVersion;
  const header = document.querySelector('.site-head');
  const actions = header?.querySelector('.head-actions');
  if (header && actions) {
    const nav = document.createElement('nav');
    nav.className = 'pf-direct-nav';
    nav.setAttribute('aria-label', 'Site navigation');
    const entries = [['/','Home','홈'],['/research/','Research','연구'],['/projects/','Projects','프로젝트'],['/publications/','Papers','논문'],['/notes/','Notes','연구 노트'],['/updates/','Updates','소식']];
    for (const [href,en,ko] of entries) {
      const link = document.createElement('a');
      link.href = href;
      const path = location.pathname;
      if (href === '/' ? path === '/' : path.startsWith(href)) link.setAttribute('aria-current','page');
      for (const [lng,label] of [['en',en],['ko',ko]]) {
        const sp = document.createElement('span'); sp.className='lang-'+lng; sp.textContent=label; link.append(sp);
      }
      nav.append(link);
    }
    header.insertBefore(nav,actions);
  }
  const workFilters = [...document.querySelectorAll('[data-work-filter]')];
  const workCards = [...document.querySelectorAll('#project-list [data-work-card]')];
  workFilters.forEach(button=>button.addEventListener('click',()=>{
    const filter = button.dataset.workFilter;
    workFilters.forEach(x=>x.setAttribute('aria-pressed',String(x===button)));
    workCards.forEach(x=>x.hidden = filter !== 'all' && x.dataset.workCard !== filter);
  }));
  const input = document.getElementById('notebook-search');
  const noteFilters = [...document.querySelectorAll('.notebook-controls .filter')];
  const notes = [...document.querySelectorAll('#note-list .note-list-item')];
  const empty = document.getElementById('note-empty');
  function applyNoteFilter() {
    if (!input) return;
    const terms = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    const cat = noteFilters.find(x=>x.classList.contains('active'))?.dataset.filter || 'all';
    let count = 0;
    for (const note of notes) {
      const hay = ((note.dataset.search || '')+' '+note.textContent).toLowerCase();
      const match = (cat==='all'||cat===note.dataset.category)&&terms.every(term=>hay.includes(term));
      note.hidden=!match; if(match) count++;
    }
    if(empty) empty.hidden=count!==0;
  }
  if (input) {
    input.addEventListener('input',applyNoteFilter);
    noteFilters.forEach(b=>b.addEventListener('click',applyNoteFilter));
    const updateLanguage = () => { input.placeholder = root.dataset.lang==='ko'?'제목, 주제, 키워드 검색':'Search titles, topics, keywords'; };
    new MutationObserver(updateLanguage).observe(root,{attributes:true,attributeFilter:['data-lang']});
    updateLanguage(); applyNoteFilter();
  }
})();
