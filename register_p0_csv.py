# -*- coding: utf-8 -*-
"""Register the 5 new articles in drinkware-keywords.csv (KW-061..065)."""
KW = [
 ('KW-061', 'custom water bottle cost', 'Cost & Process', 'commercial-investigation', 'brand owner / importer', 'P0', 'medium'),
 ('KW-062', 'stainless steel drinkware tariff US', 'Logistics & Compliance', 'commercial-investigation', 'US importer', 'P0', 'medium'),
 ('KW-063', 'nda custom drinkware design', 'Cost & Process', 'commercial-investigation', 'brand owner', 'P1', 'low'),
 ('KW-064', 'how many ounces does a tumbler hold', 'Spec & Troubleshooting', 'informational', 'retail shopper / buyer', 'P1', 'low'),
 ('KW-065', 'how to test stainless steel 304', 'Spec & Troubleshooting', 'commercial-investigation', 'quality buyer', 'P1', 'medium'),
]
ARTS = [
 ('a-how-much-does-it-cost-to-make-custom-water-bottles.html', 'How Much Does It Cost to Make Custom Water Bottles? 2026 Cost Breakdown'),
 ('a-us-tariffs-importing-stainless-steel-drinkware.html', 'US Tariffs on Stainless Steel Drinkware: HS Codes, Duty Stack and Legal Cost Levers'),
 ('a-nda-custom-drinkware-design.html', 'NDA for Custom Drinkware Design: 5 Clauses to Fix Before You Share Drawings'),
 ('a-how-many-ounces-does-a-tumbler-hold.html', 'How Many Ounces Does a Tumbler Hold? oz to ml Conversion and Real Usable Fill'),
 ('a-how-to-test-stainless-steel-grade-304.html', 'How to Test Stainless Steel Grade 304: Buyer Verification Methods That Work'),
]
c = open('seo-keywords/drinkware-keywords.csv', encoding='utf-8').read()
rows = []
for (slug, title), (kid, kw_, cluster, intent, buyer, pri, comp) in zip(ARTS, KW):
    rows.append(f'{kid},{kw_},{cluster},{intent},{buyer},{pri},{comp},"{title}",{slug},published,2027-01-02,everich gap analysis P0/P1 competitor landing pages')
c = c.rstrip('\n') + '\n' + '\n'.join(rows) + '\n'
open('seo-keywords/drinkware-keywords.csv', 'w', encoding='utf-8').write(c)
print('csv done, rows appended:', len(rows))
