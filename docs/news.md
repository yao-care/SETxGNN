---
layout: default
title: Hälsonyheter
nav_order: 30
permalink: /news/
has_children: true
description: "Automatiskt insamlade hälsonyheter om läkemedlen och de förutsagda indikationerna på SETxGNN"
---

# Hälsonyheter

<div class="key-takeaway">
Automatiskt insamlade hälsonyheter om läkemedlen och de förutsagda indikationerna på SETxGNN. Varje sida länkar till läkemedelsrapporten och visar varför nyheten kopplades.
</div>

---

## Alla nyheter

{% assign items = site.news | where_exp: "n", "n.layout != 'id_redirect'" | sort: 'title' %}
{% if items.size == 0 %}
Inga relaterade nyheter ännu.
{% else %}
{% for item in items %}- [{{ item.title }}]({{ item.url | relative_url }})
{% endfor %}
{% endif %}

---

<div class="disclaimer">
<strong>Ansvarsfriskrivning</strong><br>
Nyheterna på den här sidan samlas in automatiskt och är endast avsedda som forskningsreferens; de utgör inte medicinsk rådgivning.
</div>
