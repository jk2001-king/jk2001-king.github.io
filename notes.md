---
layout: page
title: Notes
eyebrow: Writing
description: Technical notes, paper reviews, experiments, and implementation records.
permalink: /notes/
---

<div class="filters" aria-label="Note categories">
  <button class="filter active" data-filter="all">All</button>
  <button class="filter" data-filter="robotics">Robotics</button>
  <button class="filter" data-filter="navigation">Navigation</button>
  <button class="filter" data-filter="ai">AI</button>
  <button class="filter" data-filter="paper-review">Paper Review</button>
</div>

<div class="note-list" id="note-list">
{% for post in site.posts %}
  <a class="note-list-item" data-category="{{ post.category | slugify }}" href="{{ post.url | relative_url }}">
    <div>
      <span class="note-meta">{{ post.date | date: "%Y.%m.%d" }} · {{ post.category }}</span>
      <h2>{{ post.title }}</h2>
      <p>{{ post.description }}</p>
    </div>
    <span class="arrow">↗</span>
  </a>
{% endfor %}
</div>
