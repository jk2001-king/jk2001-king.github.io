---
layout: page
title: Notebook
title_ko: 연구 노트
code: "04"
eyebrow: FIELD NOTES / IMPLEMENTATION / READING
eyebrow_ko: FIELD NOTES / 구현 / 논문 읽기
description: Short records from research and robot building — useful enough to keep, unfinished enough to stay honest.
description_ko: 연구와 로봇 개발 과정에서 남기는 짧은 기록입니다. 다시 볼 만큼 유용하지만 아직 완성된 결론은 아닌 것들을 모읍니다.
permalink: /notes/
---

<div class="notebook-controls lang-en" aria-label="Notebook filters">
  <button class="filter active" data-filter="all">ALL</button>
  <button class="filter" data-filter="robotics">ROBOTICS</button>
  <button class="filter" data-filter="navigation">NAVIGATION</button>
  <button class="filter" data-filter="ai">AI</button>
  <button class="filter" data-filter="paper-review">PAPER</button>
</div>
<div class="notebook-controls lang-ko" aria-label="연구 노트 필터">
  <button class="filter active" data-filter="all">전체</button>
  <button class="filter" data-filter="robotics">로보틱스</button>
  <button class="filter" data-filter="navigation">내비게이션</button>
  <button class="filter" data-filter="ai">AI</button>
  <button class="filter" data-filter="paper-review">논문</button>
</div>

<div class="notebook-ledger" id="note-list">
{% for post in site.posts %}
  <a class="note-list-item" data-category="{{ post.category | slugify }}" href="{{ post.url | relative_url }}">
    <time>{{ post.date | date: "%Y.%m.%d" }}</time>
    <span class="lang-en">{{ post.category | default: 'Note' }}</span>
    <span class="lang-ko">{{ post.category_ko | default: post.category | default: '노트' }}</span>
    <div>
      <h2 class="lang-en">{{ post.title }}</h2><h2 class="lang-ko">{{ post.title_ko | default: post.title }}</h2>
      <p class="lang-en">{{ post.description }}</p><p class="lang-ko">{{ post.description_ko | default: post.description }}</p>
    </div>
    <b>↗</b>
  </a>
{% endfor %}
</div>
