---
layout: page
title: Notebook
code: "04"
eyebrow: FIELD NOTES / IMPLEMENTATION / READING
description: Short records from research and robot building — useful enough to keep, unfinished enough to stay honest.
permalink: /notes/
---

<div class="notebook-controls" aria-label="Notebook filters">
  <button class="filter active" data-filter="all">ALL</button>
  <button class="filter" data-filter="robotics">ROBOTICS</button>
  <button class="filter" data-filter="navigation">NAVIGATION</button>
  <button class="filter" data-filter="ai">AI</button>
  <button class="filter" data-filter="paper-review">PAPER</button>
</div>

<div class="notebook-ledger" id="note-list">
{% for post in site.posts %}
  <a class="note-list-item" data-category="{{ post.category | slugify }}" href="{{ post.url | relative_url }}">
    <time>{{ post.date | date: "%Y.%m.%d" }}</time>
    <span>{{ post.category | default: 'Note' }}</span>
    <div><h2>{{ post.title }}</h2><p>{{ post.description }}</p></div>
    <b>↗</b>
  </a>
{% endfor %}
</div>
