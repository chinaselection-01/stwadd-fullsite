# -*- coding: utf-8 -*-
"""Register the 5 new P0/P1 articles in sitemap, guides hub, llms.txt, indexnow, keywords csv."""
import json, os

ARTS = [
 ('a-how-much-does-it-cost-to-make-custom-water-bottles.html',
  'How Much Does It Cost to Make Custom Water Bottles? 2026 Cost Breakdown',
  'A line-by-line cost breakdown for custom water bottles: bare-unit FOB price, decoration, tooling, sampling, compliance testing and freight, with worked examples.'),
 ('a-us-tariffs-importing-stainless-steel-drinkware.html',
  'US Tariffs on Stainless Steel Drinkware: HS Codes, Duty Stack and Legal Cost Levers',
  'How US duties stack on Chinese stainless steel drinkware: which HS code your tumbler lands under (9617 vs 7323 vs 3924), how the duty stack builds, and the levers that legally lower landed cost.'),
 ('a-nda-custom-drinkware-design.html',
  'NDA for Custom Drinkware Design: 5 Clauses to Fix Before You Share Drawings',
  'What an NDA should actually cover before you send drinkware designs to a Chinese factory: drawing and IP ownership, mould ownership, exclusivity, penalties and acceptance.'),
 ('a-how-many-ounces-does-a-tumbler-hold.html',
  'How Many Ounces Does a Tumbler Hold? oz to ml Conversion and Real Usable Fill',
  'Tumbler sizes explained: 8 to 40 oz converted to millilitres, how nominal capacity differs from real usable fill, and how to spec sizes for a retail line.'),
 ('a-how-to-test-stainless-steel-grade-304.html',
  'How to Test Stainless Steel Grade 304: Buyer Verification Methods That Work',
  'Practical ways to verify 304 stainless steel in drinkware: magnet limits, chemical spot tests, XRF spectrometry, mill test certificates and third-party lab options.'),
]
TODAY = '2027-01-02'
BASE = 'https://www.stwadd.com/'

# ---- 1. sitemap.xml ----
s = open('sitemap.xml', encoding='utf-8').read()
add = ''.join(f'  <url>\n    <loc>{BASE}{sl}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n' for sl, _, _ in ARTS)
assert '</urlset>' in s
s = s.replace('</urlset>', add + '</urlset>')
open('sitemap.xml', 'w', encoding='utf-8').write(s)
print('sitemap: +5')

# ---- 2. guides/index.html ----
g = open('guides/index.html', encoding='utf-8').read()
pos = 32
li = ''.join(',\n    {"@type":"ListItem","position":%d,"name":"%s","url":"https://stwadd.com/%s"}' % (pos + i + 1, t.replace('"', '\\"'), sl) for i, (sl, t, _) in enumerate(ARTS))
anchor = '{"@type":"ListItem","position":32,"name":"REACH Compliance for Stainless Steel Bottles: Coatings, Inks and the SVHC Question","url":"https://www.stwadd.com/a-reach-compliant-stainless-steel-bottle.html"}'
assert anchor in g, 'guides listitem anchor missing'
g = g.replace(anchor, anchor + li)
cards = ''.join(f'''      <a class="guide-card" href="../{sl}">
        <div class="num">BUYER GUIDE · SOURCING</div>
        <h3>{t}</h3>
        <p>{d[:160]}</p>
        <span class="read">Read guide →</span>
      </a>\n''' for sl, t, d in ARTS)
ganchor = '<div class="guide-grid">\n'
assert ganchor in g, 'guide-grid anchor missing'
g = g.replace(ganchor, ganchor + cards)
open('guides/index.html', 'w', encoding='utf-8').write(g)
print('guides: +5 listitems, +5 cards')

# ---- 3. llms.txt ----
l = open('llms.txt', encoding='utf-8').read()
reach_line = '- [REACH Compliance for Stainless Steel Bottles: Coatings, Inks and the SVHC Question](https://www.stwadd.com/a-reach-compliant-stainless-steel-bottle.html): A buyer guide to REACH for stainless steel water bottles: how the SVHC Candidate List, Article 33 and SCIP duties work, where restricted substances sit in coatings and inks, and why REACH is not food-contact approval. Factory-backed supply company in Yongkang, est. 2017.'
add1 = ''.join(f'- [{t}]({BASE}{sl}): {d} Factory-backed supply company in Yongkang, est. 2017.\n' for sl, t, d in ARTS)
assert reach_line in l, 'llms featured anchor missing'
l = l.replace(reach_line, reach_line + '\n' + add1.rstrip('\n'))
reach_line2 = '- [REACH Compliance for Stainless Steel Bottles: Coatings, Inks and the SVHC Question | STWADD](https://www.stwadd.com/a-reach-compliant-stainless-steel-bottle.html): Buyer guide from the STWADD sourcing desk.'
add2 = ''.join(f'- [{t} | STWADD]({BASE}{sl}): Buyer guide from the STWADD sourcing desk.\n' for sl, t, _ in ARTS)
assert reach_line2 in l, 'llms list anchor missing'
l = l.replace(reach_line2, reach_line2 + add2.rstrip('\n'))
open('llms.txt', 'w', encoding='utf-8').write(l)
print('llms: +5 +5')

# ---- 4. indexnow_urllist.json ----
iv = open('indexnow_urllist.json', encoding='utf-8').read()
assert iv.rstrip().endswith(']')
iv = iv.rstrip()[:-1].rstrip().rstrip(',')
iv += '\n' + ',\n'.join(f'  "{BASE}{sl}"' for sl, _, _ in ARTS) + '\n]'
open('indexnow_urllist.json', 'w', encoding='utf-8').write(iv)
json.load(open('indexnow_urllist.json'))
print('indexnow: valid json, +5')

# ---- 5. drinkware-keywords.csv ----
KW = [
 ('KW-061', 'custom water bottle cost', 'Cost & Process', 'commercial-investigation', 'brand owner / importer', 'P0', 'medium'),
 ('KW-062', 'stainless steel drinkware tariff US', 'Logistics & Compliance', 'commercial-investigation', 'US importer', 'P0', 'medium'),
 ('KW-063', 'nda custom drinkware design', 'Cost & Process', 'commercial-investigation', 'brand owner', 'P1', 'low'),
 ('KW-064', 'how many ounces does a tumbler hold', 'Spec & Troubleshooting', 'informational', 'retail shopper / buyer', 'P1', 'low'),
 ('KW-065', 'how to test stainless steel 304', 'Spec & Troubleshooting', 'commercial-investigation', 'quality buyer', 'P1', 'medium'),
]
c = open('seo-keywords/drinkware-keywords.csv', encoding='utf-8').read()
rows = []
for (slug, title, _), (kid, kw_, intent, buyer, pri, comp) in zip(ARTS, KW):
    rows.append(f'{kid},{kw_},{intent},{buyer},{pri},{comp},"{title}",{slug},published,{TODAY},everich gap analysis P0/P1 competitor landing pages')
c = c.rstrip('\n') + '\n' + '\n'.join(rows) + '\n'
open('seo-keywords/drinkware-keywords.csv', 'w', encoding='utf-8').write(c)
print('csv: +5')
print('ALL REGISTRATIONS DONE')
