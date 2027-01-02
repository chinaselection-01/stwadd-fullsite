# -*- coding: utf-8 -*-
"""Generate 5 buyer-decision articles (competitor gap P0/P1) by cloning the
validated KW-025 REACH template. EN only, same registration slots as KW-025.
Dry-run by default: prints what would be written. --apply writes files.
"""
import re, os, sys, argparse, html

BASE = 'a-reach-compliant-stainless-steel-bottle.html'
TODAY = '2027-01-02'

ARTICLES = [
{
 'slug': 'a-how-much-does-it-cost-to-make-custom-water-bottles',
 'title': 'How Much Does It Cost to Make Custom Water Bottles? 2026 Cost Breakdown',
 'desc': 'A line-by-line cost breakdown for custom water bottles: bare-unit FOB price, decoration, tooling, sampling, compliance testing and freight, with worked examples. Factory-backed supplier in Yongkang, est. 2017.',
 'keywords': 'custom water bottle cost, how much does a custom water bottle cost, water bottle cost breakdown, custom tumbler price china, oem water bottle pricing, tooling cost water bottle, FOB price drinkware, MOQ 500 water bottle, Yongkang drinkware sourcing',
 'quick': ('The landed cost of a custom bottle is five stacked lines, not one number: bare-unit FOB price, decoration, tooling amortisation, sampling and compliance, then freight and QC. A 20 oz 304 double-wall tumbler typically quotes around USD 2.50–3.50 FOB Ningbo at 10,000–20,000 pcs; a printed logo adds roughly USD 0.08–0.15, a spray or powder coat USD 0.20–0.40, a new outer-shell mould is a one-time USD 1,000–2,000 at STWADD (market 2–4×), and pre-shipment AQL 2.5 inspection plus sea freight land the rest. STWADD is a <strong>factory-backed supply company, not a reseller</strong>, in Yongkang, China (est. 2017); MOQ starts at 500 pcs and we quote every line separately so you can compare suppliers on the same shape.'),
 'wa_msg': "Hi STWADD, I'm costing a custom water bottle / tumbler project. Please send an itemised FOB quote: bare unit, decoration per method, tooling, sampling, testing scope, MOQ 500 pcs options.",
 'mailto_subj': 'Custom water bottle cost inquiry',
 'mailto_body': 'Hi STWADD, please quote itemised: model/size ___, quantity ___ pcs, decoration (___), tooling needs, sample plan, testing scope, FOB Ningbo unit price and MOQ options.',
 'body': '''<div class="lp-quick"><strong>Quick answer:</strong> {quick}</div>

      <div class="lp-cta">
        <a class="lp-btn-main" href="https://wa.me/8615088228843?text={wa}" target="_blank" rel="noopener">WhatsApp our sourcing desk</a>
        <a class="lp-btn-mail" href="mailto:bob@stwadd.com?subject={subj}&body={body}">Email bob@stwadd.com</a>
        <a class="lp-btn-ghost" href="/catalog-download.html">Download 2027 catalogue</a>
      </div>

      <h2>The five cost layers of a custom bottle</h2>
      <p>Buyers who compare one all-in number across suppliers almost always pick the wrong factory. Cost arrives in five layers, and suppliers hide margin in different layers:</p>
      <ol>
        <li><strong>Bare-unit FOB price</strong> — the steel or plastic body with a standard lid, packed in a polybag, at the port (usually Ningbo or Shanghai).</li>
        <li><strong>Decoration</strong> — logo and colourway: silk screen, spray or powder coat, laser engraving, water transfer, electroplating, decal.</li>
        <li><strong>Tooling</strong> — one-time moulds if the shape is new; zero if you decorate an existing shell.</li>
        <li><strong>Sampling and compliance</strong> — pre-production samples and market-specific testing (FDA, LFGB, Prop 65, REACH, PFAS).</li>
        <li><strong>Freight and QC</strong> — ocean freight, duties, and a pre-shipment AQL 2.5 inspection.</li>
      </ol>
      <p class="lp-note">Ask every supplier to quote these five lines separately. A "cheap" all-in quote usually has the tooling or testing hidden inside a higher unit price — or worse, skipped entirely.</p>

      <h2>What the bare unit actually quotes at</h2>
      <table>
        <thead><tr><th style="width:34%">Model (304 / food-contact)</th><th style="width:22%">Typical FOB Ningbo</th><th style="width:44%">Basis</th></tr></thead>
        <tbody>
          <tr><td>20 oz double-wall vacuum tumbler</td><td>USD 2.50–3.50</td><td>10,000–20,000 pcs, standard lid, polybag</td></tr>
          <tr><td>16–20 oz vacuum water bottle</td><td>USD 2.80–4.20</td><td>Capacity, lid type and finish drive the band</td></tr>
          <tr><td>Single-wall sports bottle (500–750 ml)</td><td>USD 1.20–2.20</td><td>No vacuum layer; plastic or steel</td></tr>
          <tr><td>Tritan / plastic bottle with straw</td><td>USD 0.80–1.80</td><td>Resin grade (Tritan vs commodity PP) is the spread</td></tr>
          <tr><td>Glass or wine tumbler lines</td><td>quote per model</td><td>Ask for the size/finish matrix</td></tr>
        </tbody>
      </table>
      <p>Our <a href="/a-incoterms-fob-exw-ddp-explained-for-importers.html">Incoterms guide</a> works a real example: 20,000 × 20 oz tumblers at USD 3.10 FOB Ningbo, and what each trade term adds on top. Those bands are indicative for 2026 and move with nickel prices and freight — treat any fixed number older than a quarter as stale.</p>

      <h2>Decoration: the line with the widest spread</h2>
      <table>
        <thead><tr><th style="width:34%">Method</th><th style="width:26%">Added unit cost</th><th style="width:40%">Notes</th></tr></thead>
        <tbody>
          <tr><td>Silk screen (1–2 colours)</td><td>USD 0.08–0.15</td><td>Cheapest; per-colour screen setup fee applies</td></tr>
          <tr><td>Laser engraving</td><td>USD 0.15–0.30</td><td>Permanent; best for premium and drink-contact-safe branding</td></tr>
          <tr><td>Spray / powder coat</td><td>USD 0.20–0.40</td><td>Colour-match Pantone; adds a coating compliance file (see <a href="/a-reach-compliant-stainless-steel-bottle.html">REACH guide</a>)</td></tr>
          <tr><td>Water transfer / decal</td><td>USD 0.25–0.50</td><td>Full-wrap patterns; add a top-coat wear test</td></tr>
          <tr><td>Electroplating / PVD</td><td>USD 0.40–0.80</td><td>Gold/chrome looks; confirm plating declaration</td></tr>
        </tbody>
      </table>

      <h2>Tooling: when you pay it and when it pays back</h2>
      <p>If you decorate an existing shell, tooling is zero. If the shape is new, the moulds are a one-time cost. STWADD's 2026 schedule: <strong>outer-shell mould USD 1,000</strong> (covers the outside shape of one model) and <strong>complete stainless steel tooling USD 2,000</strong> (shell plus full inner assembly); comparable full-service factories commonly quote 2–4× that range. Lead time runs from drawing to first production sample in roughly 25–35 days. At a USD 2,000 tooling set, a 20,000-pc order carries only USD 0.10 per unit of amortisation — which is why we publish the full math in our <a href="/a-custom-stainless-steel-bottle-mould-cost-guide.html">mould cost guide</a>, including the mould-ownership clause to put in your PO.</p>

      <h2>Sampling, testing and the documents behind a real quote</h2>
      <p>Prototype samples are produced on our own laser sampling machine and are free; pre-production samples from the production tooling are the ones that matter and are charged against the order. Compliance testing is quoted per model and market: one model, same resin, three colourways is one material family; change the lid resin or add a coating and the scope grows. Ranges and a scope table are in our <a href="/a-drinkware-compliance-testing-cost-2026.html">2026 compliance testing cost guide</a>; certificates we arrange are listed on our <a href="/certifications.html">certifications page</a>.</p>

      <h2>Worked example: 20,000 custom 20 oz tumblers</h2>
      <table>
        <thead><tr><th style="width:44%">Cost line</th><th style="width:28%">Amount</th><th style="width:28%">Per unit</th></tr></thead>
        <tbody>
          <tr><td>Bare unit, 20 oz 304 vacuum tumbler, FOB Ningbo</td><td>USD 62,000</td><td>USD 3.10</td></tr>
          <tr><td>Spray coat + 1-colour screen logo</td><td>USD 9,000</td><td>USD 0.45</td></tr>
          <tr><td>Outer-shell mould (new shape, one-time)</td><td>USD 1,000</td><td>USD 0.05</td></tr>
          <tr><td>Pre-production samples + FDA/LFGB testing</td><td>USD 1,500–3,000</td><td>USD 0.08–0.15</td></tr>
          <tr><td>AQL 2.5 pre-shipment inspection</td><td>USD 300–450</td><td>USD 0.02</td></tr>
          <tr><td>Ocean freight + duties (destination-dependent)</td><td>quote per lane</td><td>—</td></tr>
        </tbody>
      </table>
      <p>Ex-factory subtotal lands near <strong>USD 3.70–3.77 per unit</strong> before freight and duty — the two lines buyers most often forget to compare. Freight is a lane question (see our <a href="/a-container-consolidation-multi-supplier-shipping.html">container consolidation guide</a> if you mix categories), and duty is a classification question (see the tariff guide below).</p>

      <h2>MOQ: what 500 pcs buys you and what it doesn't</h2>
      <p>Our MOQ starts at 500 pcs per model, negotiable by finish and lid type. At 500–1,000 pcs you can decorate an existing shell and hold unit economics; a brand-new mould only amortises sensibly from a few thousand units. If you are testing a market, customise decoration, colourway and packaging first, and move to full custom tooling once the reorder pattern is proven — the staged path is laid out in our <a href="/a-first-time-import-order-timeline.html">first import order timeline</a>.</p>

      <div class="lp-callout"><strong>Where STWADD fits:</strong> we are a <strong>factory-backed supply company, not a reseller</strong>, established in 2017 in Yongkang, China — the drinkware capital of Zhejiang. Production runs to our specification through audited partner factories; we control spec, coatings, decoration and packaging, station QC on the line and inspect to AQL 2.5. Every quote we issue is itemised across the five cost layers above, so you can benchmark us line by line. For mixed-category orders we also act as your China buying office on a transparent 3–5% commission.</div>

      <h2>FAQ: custom water bottle costs</h2>
      <h3>How much does a custom water bottle cost per unit?</h3><p>A 20 oz 304 double-wall vacuum tumbler typically quotes USD 2.50–3.50 FOB Ningbo at 10,000–20,000 pcs, before decoration. Add USD 0.08–0.15 for a screen-printed logo or USD 0.20–0.40 for a spray coat. The honest answer is per-model: send the size, finish and quantity and get the five cost layers itemised.</p>
      <h3>Why is one factory's all-in quote 30% cheaper than another's?</h3><p>Usually one of three things is hidden: thinner steel or a lighter vacuum, skipped compliance testing, or tooling amortised invisibly at a higher unit price. Itemised quotes expose all three; our guide on <a href="/how-to-compare-china-drinkware-supplier-quotes.html">comparing supplier quotes</a> gives you the checklist.</p>
      <h3>Do I pay tooling if I only change the logo?</h3><p>No. Decoration on an existing shell needs no new moulds — only per-colour screen setup or engraving file prep. Tooling applies when the physical shape is new; at STWADD an outer-shell mould is USD 1,000 and complete stainless tooling USD 2,000 (2026 schedule).</p>
      <h3>What MOQ should I start with?</h3><p>500 pcs is a realistic floor for a decorated existing model. Below that, unit prices rise sharply because setup costs spread over fewer units. Validate the market with decoration-level customisation before commissioning tooling.</p>

      <h2>Next step: get an itemised quote</h2>
      <p>Send your model (or reference catalogue numbers), quantity, decoration method, colourways and destination market. You get back the five-line breakdown, MOQ options at 500/1,000/5,000/20,000 pcs, FOB and DDP pricing, and the testing scope per market. Email <a href="mailto:bob@stwadd.com">bob@stwadd.com</a> or WhatsApp <a href="https://wa.me/8615088228843">+86 150 8822 8843</a>.</p>

      <div class="lp-cta">
        <a class="lp-btn-main" href="https://wa.me/8615088228843?text={wa}" target="_blank" rel="noopener">Get itemised pricing on WhatsApp</a>
        <a class="lp-btn-mail" href="mailto:bob@stwadd.com?subject={subj}&body={body}">Send an RFQ by email</a>
        <a class="lp-btn-ghost" href="/catalog-download.html">Download 2027 catalogue</a>
      </div>''',
 'faqs': [
  ("How much does a custom water bottle cost per unit?",
   "A 20 oz 304 double-wall vacuum tumbler typically quotes USD 2.50-3.50 FOB Ningbo at 10,000-20,000 pcs, before decoration. Add USD 0.08-0.15 for a screen-printed logo or USD 0.20-0.40 for a spray coat. The honest answer is per-model: send the size, finish and quantity and get the five cost layers itemised."),
  ("Why is one factory's all-in quote 30% cheaper than another's?",
   "Usually one of three things is hidden: thinner steel or a lighter vacuum, skipped compliance testing, or tooling amortised invisibly at a higher unit price. Itemised quotes expose all three."),
  ("Do I pay tooling if I only change the logo?",
   "No. Decoration on an existing shell needs no new moulds. Tooling applies when the physical shape is new; at STWADD an outer-shell mould is USD 1,000 and complete stainless tooling USD 2,000 (2026 schedule)."),
  ("What MOQ should I start with?",
   "500 pcs is a realistic floor for a decorated existing model. Below that, unit prices rise sharply. Validate the market with decoration-level customisation before commissioning tooling."),
 ],
},
{
 'slug': 'a-us-tariffs-importing-stainless-steel-drinkware',
 'title': 'US Tariffs on Stainless Steel Drinkware: HS Codes, Duty Stack and Legal Cost Levers',
 'desc': 'How US duties stack on Chinese stainless steel drinkware: which HS code your tumbler lands under (9617 vs 7323 vs 3924), how the duty stack builds, and the levers that legally lower landed cost. Yongkang supplier, est. 2017.',
 'keywords': 'stainless steel drinkware tariff, water bottle HS code tariff, 9617 duty rate, section 301 drinkware, importing tumblers from china duty, customs classification tumbler, landed cost drinkware US, Yongkang drinkware sourcing',
 'quick': ('Duty on drinkware is decided by classification, not by negotiation. A vacuum-insulated steel bottle lands under HS 9617.00, a plain stainless tumbler under 7323.93, a plastic bottle under 3924.10 — and each carries a different MFN base rate, then Section 301 and other ad valorem additions stack on the Chinese customs value. The legal levers are classification accuracy, correct valuation, origin documentation, and consolidation or batching — never mis-declaration. Rates change often; verify the current HTS line before you price. STWADD is a <strong>factory-backed supply company, not a reseller</strong>, in Yongkang, China (est. 2017); every quote ships with the HS line, origin and declaration clause your broker needs.'),
 'wa_msg': "Hi STWADD, I'm planning US imports of stainless steel drinkware. Please advise the HS line for my models, the invoice declaration format, and FOB/DDP options with current tariff planning.",
 'mailto_subj': 'US tariff planning for drinkware import',
 'mailto_body': 'Hi STWADD, model/size ___, quantity ___ pcs, destination port ___. Please advise the HS classification, invoice declaration clause, FOB and DDP options for US import.',
 'body': '''<div class="lp-quick"><strong>Quick answer:</strong> {quick}</div>

      <div class="lp-cta">
        <a class="lp-btn-main" href="https://wa.me/8615088228843?text={wa}" target="_blank" rel="noopener">WhatsApp our sourcing desk</a>
        <a class="lp-btn-mail" href="mailto:bob@stwadd.com?subject={subj}&body={body}">Email bob@stwadd.com</a>
        <a class="lp-btn-ghost" href="/catalog-download.html">Download 2027 catalogue</a>
      </div>

      <h2>Step one: which HS code does your drinkware actually land under?</h2>
      <p>Classification is the whole game. The three codes buyers most often get wrong:</p>
      <table>
        <thead><tr><th style="width:30%">Product</th><th style="width:26%">HS line</th><th style="width:44%">Why it matters</th></tr></thead>
        <tbody>
          <tr><td><strong>Vacuum flask / insulated bottle</strong></td><td>9617.00</td><td>Covers vacuum vessels with integrated containers; different duty treatment than plain tableware. Our <a href="/a-hs-code-for-stainless-steel-water-bottles-importers-guide.html">HS code guide</a> explains why a vacuum bottle goes here, not to tableware.</td></tr>
          <tr><td><strong>Stainless tumbler / cup (non-vacuum)</strong></td><td>7323.93</td><td>Stainless table/kitchenware. Mis-declaring a vacuum bottle here (or the reverse) is one of the most common audit findings.</td></tr>
          <tr><td><strong>Plastic bottle / tumbler</strong></td><td>3924.10</td><td>Plastic tableware and kitchenware; Tritan and PP land here.</td></tr>
          <tr><td>Aluminium sports bottle</td><td>7615.19</td><td>Aluminium houseware.</td></tr>
          <tr><td>Glass inner shipped as a separate piece</td><td>7020</td><td>Glass articles; a set with a glass liner can split lines.</td></tr>
        </tbody>
      </table>
      <p>Duty rates and Chapter 99 additions change frequently. Do not build a 2027 business case on a rate you read last year — verify the live line on the US HTS (hts.usitc.gov) and with your customs broker before quoting retail.</p>

      <h2>How the duty stack builds on a Chinese shipment</h2>
      <p>For drinkware of Chinese origin, the landed duty is layered:</p>
      <ol>
        <li><strong>MFN base rate</strong> — the Chapter 84–96 line rate that applies to all origins.</li>
        <li><strong>Section 301 additions</strong> — ad valorem additions on defined Chinese lines; the list assignments and rates have changed several times, so match your exact 10-digit line and effective date.</li>
        <li><strong>Other ad valorem measures</strong> — trade-remedy or policy additions can apply in specific periods; the same verification rule holds.</li>
      </ol>
      <p>All layers compute on the <strong>customs value</strong> — normally the transaction (FOB) value declared with the entry. A lower-looking FOB price with a duty line ignored is not a cheaper quote; our <a href="/a-incoterms-fob-exw-ddp-explained-for-importers.html">Incoterms guide</a> shows the full landed-cost math including the export VAT rebate that keeps factory pricing honest.</p>

      <h2>Six levers that legally lower landed cost</h2>
      <ol>
        <li><strong>Classify correctly, once, with evidence.</strong> A binding ruling or a broker opinion letter costs little compared to a reclassification penalty. Vacuum vs tableware is a facts question: does the vessel insulate by vacuum?</li>
        <li><strong>Declare the right value.</strong> Transaction value is the actual price paid or payable. "Invoice smoothing" in either direction is fraud, not planning.</li>
        <li><strong>Document origin properly.</strong> Country of origin is where the article is manufactured — China for our drinkware — and transshipment does not change it. Keep mill and production records consistent with the claim.</li>
        <li><strong>Consolidate instead of multiplying entries.</strong> Mixing drinkware with other houseware in one container through our <a href="/sourcing-agent.html">buying office</a> cuts per-SKU freight and broker overhead; the mechanics are in our <a href="/a-container-consolidation-multi-supplier-shipping.html">consolidation guide</a>.</li>
        <li><strong>Batch and time shipments deliberately.</strong> Entry-level minimums (MPF/HMF), warehouse timing and quarterly volumes all move the per-unit duty overhead — a planning question, not a classification one.</li>
        <li><strong>Use DDP deliberately, not defensively.</strong> Under DDP we can quote duty-inclusive pricing when you want a fixed landed cost; see the FBA-prep specifics in <a href="/a-ddp-fba-prep-drinkware.html">DDP for FBA drinkware</a>.</li>
      </ol>
      <p>What is never a lever: understating value, mis-stating origin, or "splitting" an insulated bottle into a low-duty line it does not belong to. Those are penalty and forfeiture risks that dwarf the duty saved.</p>

      <h2>The invoice clause your broker will ask for</h2>
      <p>Every commercial invoice we issue carries the declaration block:</p>
      <p style="background:#f2f4f7;padding:12px 16px;font-family:monospace;font-size:13px">HS code: [9617.00 / 7323.93 / 3924.10 / 7615.19]. Country of origin: China. Declared value basis: FOB [port]. Material composition: [304 stainless steel body, PP lid / etc.]. Intended use: [reusable drinkware].</p>
      <p>Matching the declaration to the physical goods is what survives a CBP exam. The full field-by-field version is in our <a href="/a-hs-code-for-stainless-steel-water-bottles-importers-guide.html">importer's HS guide</a>.</p>

      <div class="lp-callout"><strong>Where STWADD fits:</strong> we are a <strong>factory-backed supply company, not a reseller</strong>, established in 2017 in Yongkang, China. Production runs to our specification through audited partner factories; we control spec, coatings, decoration and packaging, station QC on the line and inspect to AQL 2.5. We do not give customs legal advice — your broker files the entry — but we do give every quote the correct HS candidate line, origin statement and declaration clause, and we plan consolidation and batching with you before the deposit.</div>

      <h2>FAQ: US tariffs on drinkware</h2>
      <h3>Is there duty on stainless steel tumblers from China?</h3><p>Yes — an MFN base rate applies by HS line, and Section 301 additions have applied to defined Chinese drinkware lines in recent years. Both the base rate and the additions change; verify your exact 10-digit line and effective date on the US HTS before pricing.</p>
      <h3>Do vacuum bottles and plain tumblers have the same HS code?</h3><p>No. Vacuum-insulated vessels fall under 9617.00, while plain stainless cups and tumblers fall under 7323.93 as tableware. The difference is the vacuum insulation itself; classification follows the physical facts of your model.</p>
      <h3>Can I lower duty by shipping through another country?</h3><p>No. Country of origin is where the goods are manufactured. Transshipment without substantial transformation is origin fraud, and CBP traces it through mill records and production evidence. Legal cost levers are classification accuracy, valuation, consolidation and batching.</p>
      <h3>Should I buy FOB or DDP when tariffs are volatile?</h3><p>FOB keeps you in control of the entry and the broker relationship; DDP fixes your landed cost and shifts filing to us. Both are workable — the decision framework is in our <a href="/a-incoterms-fob-exw-ddp-explained-for-importers.html">Incoterms guide</a> and the FBA-specific variant in <a href="/a-ddp-fba-prep-drinkware.html">DDP for FBA</a>.</p>

      <h2>Next step: plan your landed cost before you order</h2>
      <p>Send your model list, quantities, destination port and preferred term (FOB or DDP). We return the HS candidate line per model, the invoice declaration block, and an itemised FOB/DDP quote so your broker can verify the duty stack on real numbers. Email <a href="mailto:bob@stwadd.com">bob@stwadd.com</a> or WhatsApp <a href="https://wa.me/8615088228843">+86 150 8822 8843</a>.</p>

      <div class="lp-cta">
        <a class="lp-btn-main" href="https://wa.me/8615088228843?text={wa}" target="_blank" rel="noopener">Plan duty with our desk on WhatsApp</a>
        <a class="lp-btn-mail" href="mailto:bob@stwadd.com?subject={subj}&body={body}">Send shipment details by email</a>
        <a class="lp-btn-ghost" href="/catalog-download.html">Download 2027 catalogue</a>
      </div>''',
 'faqs': [
  ("Is there duty on stainless steel tumblers from China?",
   "Yes - an MFN base rate applies by HS line, and Section 301 additions have applied to defined Chinese drinkware lines in recent years. Both change; verify your exact 10-digit line and effective date on the US HTS before pricing."),
  ("Do vacuum bottles and plain tumblers have the same HS code?",
   "No. Vacuum-insulated vessels fall under 9617.00, plain stainless cups and tumblers under 7323.93 as tableware. Classification follows the physical facts of the model."),
  ("Can I lower duty by shipping through another country?",
   "No. Country of origin is where the goods are manufactured; transshipment without substantial transformation is origin fraud. Legal levers are classification accuracy, valuation, consolidation and batching."),
  ("Should I buy FOB or DDP when tariffs are volatile?",
   "FOB keeps you in control of the entry; DDP fixes your landed cost. Both are workable - see the Incoterms guide and the DDP for FBA variant on this site."),
 ],
},
{
 'slug': 'a-nda-custom-drinkware-design',
 'title': 'NDA for Custom Drinkware Design: 5 Clauses to Fix Before You Share Drawings',
 'desc': 'What an NDA should actually cover before you send drinkware designs to a Chinese factory: drawing and IP ownership, mould ownership, exclusivity, penalties and acceptance. Yongkang OEM/ODM supplier, est. 2017.',
 'keywords': 'NDA water bottle design, NDA before factory drawings, custom drinkware IP protection, mould ownership China factory, oem nda clauses, protect product design supplier, Yongkang drinkware sourcing',
 'quick': ('An NDA matters most between handshake and tooling: it fixes who owns the drawings, who owns the moulds, whether the design is exclusive to you and for how long, what happens on breach, and what "accepted" means. Five clauses, one page, signed before the drawing leaves your inbox. STWADD signs NDAs as standard practice — we are a <strong>factory-backed supply company, not a reseller</strong> in Yongkang, China (est. 2017), and we expect buyers to protect their own IP as seriously as we protect our manufacturing partners\u2019 process know-how.'),
 'wa_msg': "Hi STWADD, I'm preparing a custom drinkware project and want an NDA signed before sharing drawings. Please send your standard NDA template and the design-to-sample process.",
 'mailto_subj': 'NDA before custom drinkware design',
 'mailto_body': 'Hi STWADD, please send your standard NDA template and the design-to-sample workflow (drawing, prototype, tooling, pre-production). Project: model/size ___, quantity ___ pcs.',
 'body': '''<div class="lp-quick"><strong>Quick answer:</strong> {quick}</div>

      <div class="lp-cta">
        <a class="lp-btn-main" href="https://wa.me/8615088228843?text={wa}" target="_blank" rel="noopener">Request NDA template on WhatsApp</a>
        <a class="lp-btn-mail" href="mailto:bob@stwadd.com?subject={subj}&body={body}">Email bob@stwadd.com</a>
        <a class="lp-btn-ghost" href="/catalog-download.html">Download 2027 catalogue</a>
      </div>

      <h2>When the NDA matters: the window before tooling</h2>
      <p>Most design leakage in drinkware does not happen in production — it happens in the quotation stage, when a buyer circulates drawings to several factories "for pricing". The cheapest factory wins the order; the drawing sometimes finds its way to a factory that makes nothing for you at all. The fix is sequencing, not paranoia: <strong>sign the NDA before the drawing moves</strong>, and price against a controlled spec sheet rather than a public drawing pack. Our <a href="/a-private-label-water-bottle-spec-sheet-checklist.html">spec sheet checklist</a> shows what to share for quoting and what to hold back until the NDA is in force.</p>

      <h2>Clause 1 — Drawings and IP: yours, always</h2>
      <p>The NDA should state that buyer-provided drawings, 3D files, artwork and tooling designs remain the buyer's intellectual property, are used only for the named project, and are returned or destroyed on request. Watch for the silent variant: some "standard" factory NDAs define all drawings as the factory's because "we drew the DFM corrections". Fix: DFM feedback may inform the design, but ownership of the resulting design files stays with whoever paid for the design — write it explicitly.</p>

      <h2>Clause 2 — Mould ownership: name the owner on the asset</h2>
      <p>A mould you paid for should be physically marked and contractually owned by you: it sits in the factory as a bailment, not an asset of theirs. The clause should cover: who paid, who owns, where it is stored, who may run it, and your right to move it to another factory. If you expect to scale, this is the clause that lets you switch factories without paying for the same tool twice — the economics are in our <a href="/a-custom-stainless-steel-bottle-mould-cost-guide.html">mould cost guide</a>, including the PO wording.</p>

      <h2>Clause 3 — Exclusivity: period, scope and expiry</h2>
      <p>Exclusivity is a trade: you promise volume; the factory promises not to make, quote or display your design for anyone else for a defined period (commonly 12–24 months, renewable on reorder). Define scope tightly: the exact model, decoration and packaging — not "similar products", which factories cannot honestly sign. After expiry, state what happens: usually the factory may keep making what it already tooled for stock it holds, but may not re-offer the design publicly.</p>

      <h2>Clause 4 — Breach and penalty: a number, not a feeling</h2>
      <p>"Material breach" with no consequence is decoration. Put a number in: a liquidated amount per breach or per unit produced outside the exclusivity, plus injunctive relief where enforceable. Also define evidence: order records, online listings, trade-show photographs all count. Chinese courts recognise reasonable liquidated damages clauses; have your local counsel confirm the drafting for your counterparty.</p>

      <h2>Clause 5 — Acceptance: what ends the confidentiality obligation cleanly</h2>
      <p>Define what happens at project end: samples returned, files deleted, mould disposition (ship, store, or transfer with your written release). And define the term — confidentiality that expires (typically 3–5 years for design details) is more enforceable and more honest than an eternal obligation nobody honours.</p>

      <h2>The design-to-sample workflow the NDA protects</h2>
      <ol>
        <li><strong>NDA signed</strong> → drawings and Pantone/artwork shared under the controlled spec sheet.</li>
        <li><strong>Prototype sample</strong> — free, produced on our own laser sampling machine for form and finish review.</li>
        <li><strong>DFM review</strong> — wall thickness, vacuum assembly, decoration feasibility agreed in writing.</li>
        <li><strong>Tooling</strong> — only after the pre-production sample is approved; mould ownership clause executes here.</li>
        <li><strong>Pre-production sample from production tooling</strong> — the approval gate before mass production; testing scope locked (see <a href="/a-drinkware-compliance-testing-cost-2026.html">compliance testing costs</a>).</li>
      </ol>
      <p>Sequencing is also your practical protection: if you never share production drawings before the NDA, and never approve tooling before the pre-production sample, most disputes never start. The full gate-by-gate timeline is in <a href="/a-first-time-import-order-timeline.html">first import order timeline</a>.</p>

      <div class="lp-callout"><strong>Where STWADD fits:</strong> we are a <strong>factory-backed supply company, not a reseller</strong>, established in 2017 in Yongkang, China. We sign buyer NDAs as a normal step — our own template covers the five clauses above — and we run OEM/ODM from 500 pcs with free prototype sampling. We also ask our buyers to respect the mirror obligation: our partner factories' process know-how stays ours, and we do not circulate your drawings beyond the named production line and QC team.</div>

      <h2>FAQ: NDAs with Chinese drinkware factories</h2>
      <h3>Will a Chinese factory actually sign an NDA?</h3><p>Established factories sign reasonable NDAs routinely — the sticking points are usually scope and penalties, not willingness. Refusal to sign any NDA, or insistence that all drawings become the factory's IP, is a screening signal; our guide on <a href="/how-to-compare-china-drinkware-supplier-quotes.html">comparing supplier quotes</a> lists the verification steps.</p>
      <h3>Should the NDA be in Chinese?</h3><p>For enforcement in China, yes — a Chinese-language version (or bilingual with Chinese controlling) is standard practice. Have local counsel review the penalty and jurisdiction clauses before you rely on them.</p>
      <h3>Does the NDA protect me if the factory subcontracts?</h3><p>Only if the NDA binds subcontractors too. Add a flow-down clause: the factory may not share drawings or tooling with any third party except the named component suppliers, and remains liable for their compliance.</p>
      <h3>Who owns the mould if I paid for it?</h3><p>You do — provided the PO or NDA says so and the mould is marked as your property. Without it, the mould is typically treated as the factory's asset regardless of who paid, which is why clause 2 matters more than any other single sentence.</p>

      <h2>Next step: start with a signed NDA and a free prototype</h2>
      <p>Send us your project outline; we return our standard NDA template, the controlled spec sheet format, and the design-to-sample schedule. Email <a href="mailto:bob@stwadd.com">bob@stwadd.com</a> or WhatsApp <a href="https://wa.me/8615088228843">+86 150 8822 8843</a>; see also our <a href="/oem-odm.html">OEM/ODM capabilities</a> and <a href="/sourcing-agent.html">China buying office</a>.</p>

      <div class="lp-cta">
        <a class="lp-btn-main" href="https://wa.me/8615088228843?text={wa}" target="_blank" rel="noopener">Ask for the NDA template on WhatsApp</a>
        <a class="lp-btn-mail" href="mailto:bob@stwadd.com?subject={subj}&body={body}">Email the sourcing desk</a>
        <a class="lp-btn-ghost" href="/catalog-download.html">Download 2027 catalogue</a>
      </div>''',
 'faqs': [
  ("Will a Chinese factory actually sign an NDA?",
   "Established factories sign reasonable NDAs routinely; the sticking points are scope and penalties. Refusal to sign, or insistence that all drawings become the factory's IP, is a screening signal."),
  ("Should the NDA be in Chinese?",
   "For enforcement in China, yes - a Chinese-language or bilingual version with Chinese controlling is standard practice. Have local counsel review penalty and jurisdiction clauses."),
  ("Does the NDA protect me if the factory subcontracts?",
   "Only if the NDA binds subcontractors too. Add a flow-down clause naming permitted component suppliers and keeping the factory liable for their compliance."),
  ("Who owns the mould if I paid for it?",
   "You do, provided the PO or NDA says so and the mould is marked as your property. Without it, the mould is typically treated as the factory's asset."),
 ],
},
{
 'slug': 'a-how-many-ounces-does-a-tumbler-hold',
 'title': 'How Many Ounces Does a Tumbler Hold? oz to ml Conversion and Real Usable Fill',
 'desc': 'Tumbler sizes explained: 8 to 40 oz converted to millilitres, how nominal capacity differs from real usable fill, and how to spec sizes for a retail line. Yongkang drinkware manufacturer, est. 2017.',
 'keywords': 'how many ounces does a tumbler hold, tumbler oz to ml, 20 oz tumbler ml, 40 oz tumbler capacity, tumbler size chart, drinkware capacity conversion, cup sizes retail line, Yongkang drinkware sourcing',
 'quick': ('Nominal tumbler capacity is measured to the fill line, and the common sizes convert cleanly: 8 oz ≈ 237 ml, 12 oz ≈ 355 ml, 16 oz ≈ 473 ml, 20 oz ≈ 591 ml, 24 oz ≈ 710 ml, 30 oz ≈ 887 ml, 32 oz ≈ 946 ml, 40 oz ≈ 1,183 ml. Real usable fill is a bit less than nominal — you lose roughly 5–10% to headspace under the lid and to the lid cavity itself, and a straw displaces further. STWADD is a <strong>factory-backed supply company, not a reseller</strong> in Yongkang, China (est. 2017); we publish real fill data per model in the 2027 catalogue so retail packaging claims match what the cup actually holds.'),
 'wa_msg': "Hi STWADD, I'm planning a retail tumbler line and need the capacity matrix with real usable fill per model. Please send sizes, fills and MOQ options.",
 'mailto_subj': 'Tumbler capacity matrix request',
 'mailto_body': 'Hi STWADD, please send the capacity matrix (nominal oz, ml, real usable fill) for your tumbler and bottle models, plus MOQ and FOB options for sizes ___.',
 'body': '''<div class="lp-quick"><strong>Quick answer:</strong> {quick}</div>

      <div class="lp-cta">
        <a class="lp-btn-main" href="https://wa.me/8615088228843?text={wa}" target="_blank" rel="noopener">Get the capacity matrix on WhatsApp</a>
        <a class="lp-btn-mail" href="mailto:bob@stwadd.com?subject={subj}&body={body}">Email bob@stwadd.com</a>
        <a class="lp-btn-ghost" href="/catalog-download.html">Download 2027 catalogue</a>
      </div>

      <h2>The size chart: nominal ounces to millilitres</h2>
      <table>
        <thead><tr><th style="width:18%">Nominal</th><th style="width:18%">Millilitres</th><th style="width:34%">Typical model</th><th style="width:30%">Common use</th></tr></thead>
        <tbody>
          <tr><td>8 oz</td><td>≈ 237 ml</td><td>Stemless wine / espresso tumbler</td><td>Wine lines, kids, espresso</td></tr>
          <tr><td>12 oz</td><td>≈ 355 ml</td><td>Coffee tumbler with handle</td><td>Coffee, cocktails, kids</td></tr>
          <tr><td>16 oz</td><td>≈ 473 ml</td><td>Classic pint-size tumbler</td><td>All-day carry, iced coffee</td></tr>
          <tr><td>20 oz</td><td>≈ 591 ml</td><td>Standard car-cup tumbler</td><td>The volume best-seller</td></tr>
          <tr><td>24 oz</td><td>≈ 710 ml</td><td>Tall tumbler / bottle hybrid</td><td>Gym, commute</td></tr>
          <tr><td>30 oz</td><td>≈ 887 ml</td><td>Large handled tumbler</td><td>Desk hydration</td></tr>
          <tr><td>32 oz</td><td>≈ 946 ml</td><td>Wide-mouth bottle</td><td>Sports, outdoor</td></tr>
          <tr><td>40 oz</td><td>≈ 1,183 ml</td><td>Handled mega tumbler</td><td>All-day hydration trend</td></tr>
        </tbody>
      </table>
      <p>The conversion rule: <strong>1 US fluid ounce = 29.57 ml</strong>, so multiply nominal ounces by 29.57 and round. A "20 oz" tumbler is 591 ml; UK fluid ounces (28.41 ml) differ by 4%, which matters on printed packaging for the UK market.</p>

      <h2>Nominal capacity vs real usable fill</h2>
      <p>Nominal capacity is measured to the fill line — but nobody drinks a full-to-the-line cup with a lid on. Three deductions apply:</p>
      <ul>
        <li><strong>Headspace under the lid:</strong> 5–10% of nominal volume sits between the fill line and the lid gasket; fill past it and every tilt leaks.</li>
        <li><strong>Lid cavity:</strong> a deep flip-lid or magnetic-lid recess consumes another 20–60 ml before liquid even reaches the drinking spout.</li>
        <li><strong>Straw displacement:</strong> a straw assembly displaces roughly 15–30 ml and shortens the practical fill further.</li>
      </ul>
      <p>Practical rule for packaging claims: state nominal capacity on the label ("20 oz / 591 ml"), and spec the <strong>usable fill to the spout</strong> separately if your marketing makes a "holds a full bottle of wine" style claim. Wine is the classic trap: a "25 oz / 750 ml full-bottle" claim only works if usable fill — not nominal — clears 750 ml.</p>

      <h2>Choosing sizes for a retail line</h2>
      <ol>
        <li><strong>Lead with 20 oz.</strong> It fits standard car cup holders, matches the volume best-seller, and is the size buyers compare first.</li>
        <li><strong>Pair with a 40 oz for the hydration trend</strong> — the handled mega tumbler segment keeps growing; it also anchors the price ladder.</li>
        <li><strong>Add 12 oz as the coffee/wine entry point</strong> — smallest cost, highest gift and seasonal potential.</li>
        <li><strong>Check car cup holder fit for anything ≥ 24 oz</strong> — base diameter, not capacity, is what returns products.</li>
        <li><strong>Confirm capacity claims with real fill data per model</strong> — we supply it with the spec sheet; it is also what retail QA audits first.</li>
      </ol>
      <p>For OEM/ODM sizing, capacity is set by the tooling, not the label: changing nominal capacity means new tooling (economics in our <a href="/a-custom-stainless-steel-bottle-mould-cost-guide.html">mould cost guide</a>), while relabelling an existing shell within ±1 oz tolerance is a decoration change. Our MOQ starts at 500 pcs per model.</p>

      <div class="lp-callout"><strong>Where STWADD fits:</strong> we are a <strong>factory-backed supply company, not a reseller</strong>, established in 2017 in Yongkang, China. Production runs to our specification through audited partner factories; we control spec, coatings, decoration and packaging, station QC on the line and inspect to AQL 2.5. The 2027 catalogue lists nominal and usable fill for every tumbler and bottle model, so your packaging, QA and marketplace listings all quote the same numbers.</div>

      <h2>FAQ: tumbler capacity</h2>
      <h3>How many ml is a 20 oz tumbler?</h3><p>591 ml (20 × 29.57). Real usable fill under a closed lid is typically 540–560 ml depending on the lid design; state nominal capacity on packaging and spec usable fill separately.</p>
      <h3>Does a 40 oz tumbler really hold 40 ounces?</h3><p>Nominal yes — 1,183 ml to the fill line. Under the lid, expect roughly 1,100–1,130 ml usable. If your marketing claims "holds X", size the claim to usable fill, not nominal.</p>
      <h3>Why does my "16 oz" cup not hold a full 473 ml can?</h3><p>Because the can pours to the brim while the tumbler's fill line sits below the lid gasket, and the lid cavity eats volume. Pour a 473 ml can into a 16 oz tumbler and you will typically leave 30–60 ml in the can.</p>
      <h3>What size tumbler fits a car cup holder?</h3><p>Base diameter decides, not capacity: most car cup holders take up to about 7.5 cm bases. Our 20 oz car-cup models and most 16–24 oz tumblers fit; large 30–40 oz handled models vary by model — check the spec sheet.</p>

      <h2>Next step: size your line with real fill data</h2>
      <p>Tell us the sizes and lid styles you are considering; we return the capacity matrix (nominal oz, ml, usable fill), car-cup fit dimensions, MOQ options from 500 pcs and FOB pricing per size. Email <a href="mailto:bob@stwadd.com">bob@stwadd.com</a> or WhatsApp <a href="https://wa.me/8615088228843">+86 150 8822 8843</a>.</p>

      <div class="lp-cta">
        <a class="lp-btn-main" href="https://wa.me/8615088228843?text={wa}" target="_blank" rel="noopener">Request sizes on WhatsApp</a>
        <a class="lp-btn-mail" href="mailto:bob@stwadd.com?subject={subj}&body={body}">Email the sourcing desk</a>
        <a class="lp-btn-ghost" href="/catalog-download.html">Download 2027 catalogue</a>
      </div>''',
 'faqs': [
  ("How many ml is a 20 oz tumbler?",
   "591 ml (20 x 29.57). Real usable fill under a closed lid is typically 540-560 ml depending on the lid design."),
  ("Does a 40 oz tumbler really hold 40 ounces?",
   "Nominal yes - 1,183 ml to the fill line. Under the lid, expect roughly 1,100-1,130 ml usable."),
  ("Why does my 16 oz cup not hold a full 473 ml can?",
   "The fill line sits below the lid gasket and the lid cavity consumes volume, so pouring a full can leaves 30-60 ml in the can."),
  ("What size tumbler fits a car cup holder?",
   "Base diameter decides, not capacity: most holders take up to about 7.5 cm bases. Check the model spec sheet."),
 ],
},
{
 'slug': 'a-how-to-test-stainless-steel-grade-304',
 'title': 'How to Test Stainless Steel Grade 304: Buyer Verification Methods That Work',
 'desc': 'Practical ways to verify 304 stainless steel in drinkware: magnet limits, chemical spot tests, XRF spectrometry, mill test certificates and third-party lab options. Yongkang supplier, est. 2017.',
 'keywords': 'how to test stainless steel 304, verify 304 stainless steel, 304 vs 316 test, magnet test stainless steel, xrf test water bottle, mill test certificate drinkware, food grade stainless verification, Yongkang drinkware sourcing',
 'quick': ('Four verification levels, in rising order of certainty: a magnet check (fast but only excludes, never proves), a molybdenum spot test (separates 316 from 304), a portable XRF spectrometer (non-destructive alloy readout — Cr ~18–20%, Ni ~8–10.5% says 304), and a third-party lab composition test (SGS/TUV, the version you can hand to retail QA). Paper matters as much as metal: ask for the mill test certificate with heat number traceability. STWADD is a <strong>factory-backed supply company, not a reseller</strong> in Yongkang, China (est. 2017); 304/316 material declarations and third-party test reports are part of every quotation file.'),
 'wa_msg': "Hi STWADD, I'm sourcing stainless steel drinkware and want to verify 304 grade. Please send your material declarations, MTR availability and third-party test report list.",
 'mailto_subj': '304 stainless verification documents',
 'mailto_body': 'Hi STWADD, model/size ___, quantity ___ pcs. Please send the 304 material declaration, mill test certificate availability, and third-party lab report list (SGS/TUV) for the model.',
 'body': '''<div class="lp-quick"><strong>Quick answer:</strong> {quick}</div>

      <div class="lp-cta">
        <a class="lp-btn-main" href="https://wa.me/8615088228843?text={wa}" target="_blank" rel="noopener">Request 304 documents on WhatsApp</a>
        <a class="lp-btn-mail" href="mailto:bob@stwadd.com?subject={subj}&body={body}">Email bob@stwadd.com</a>
        <a class="lp-btn-ghost" href="/catalog-download.html">Download 2027 catalogue</a>
      </div>

      <h2>Why verification is needed at all</h2>
      <p>"304 stainless steel" is a claim on a quotation, not a fact on the metal. The common substitutions — 201 for 304, 430 for 304 — cost the factory less and can pass a casual glance, but they change corrosion resistance, nickel content and food-contact compliance. The verification ladder below is what serious importers, retail QA teams and our own QC desk actually use. If you are still deciding between grades, start with our <a href="/guides/304-vs-316-stainless-steel.html">304 vs 316 comparison</a>.</p>

      <h2>Level 1 — The magnet test: fast, and only half-truthful</h2>
      <p>Annealed 304 is austenitic and essentially non-magnetic; carbon steel and ferritic grades (430) are strongly magnetic. So a magnet that <strong>sticks hard is a red flag</strong> — the shell is not 304 as annealed. But the reverse does not prove anything: deep-drawn or cold-worked parts (bottle bodies after forming, lid inserts, handles) can pick up mild magnetism without any substitution. Use the magnet to exclude, not to confirm.</p>

      <h2>Level 2 — Chemical spot tests: separating 304 from 316</h2>
      <p>Molybdenum drop kits (the classic "Mo test") react with 316 — which carries 2–3% Mo — and not with 304. That answers the 304-vs-316 question cheaply, which is the question buyers most often need answered on samples. Spot tests do not, however, prove 304 versus 201: both are non-magnetic austenitic grades, and the discriminator is nickel content, which is what the next two levels read.</p>

      <h2>Level 3 — XRF spectrometry: the alloy readout</h2>
      <p>A handheld XRF gun reads the alloy non-destructively in seconds. 304 reads approximately <strong>Cr 18–20%, Ni 8–10.5%</strong>, with Mn typically under 2%. 201 shows up immediately: similar chromium but nickel around 3.5–5.5% and manganese 5.5–7.5%. Ask any supplier to run XRF on the shell, the inner wall and the lid insert in front of you or on video — a factory with real 304 lines does this without hesitation. Retail QA teams increasingly carry XRF into factory audits; assume your customer may too.</p>

      <h2>Level 4 — Third-party lab: the version you can hand to your customer</h2>
      <p>For the compliance file — and for anything retail-bound — commission a lab test: composition per GB 4806.9 / LFGB / FDA food-contact frameworks, plus the migration testing your market requires (see our <a href="/a-drinkware-compliance-testing-cost-2026.html">compliance testing cost guide</a> and how to <a href="/a-verify-sgs-tuv-test-report.html">verify an SGS or TUV report</a>). Request per-component scope: shell, inner, lid, straw, seal — one composite report hides substitutions.</p>

      <h2>The paper trail: mill test certificates and heat numbers</h2>
      <p>Metal verification and paper verification should match. Ask the factory for the <strong>mill test certificate (MTR)</strong> from the steel coil supplier, showing grade, heat/lot number and composition. A factory that cannot produce an MTR — or cannot name the steel mill — is either trading thin or substituting. Then ask for consistency: the heat number on the MTR should trace to the coils your order runs on. This is the check that survives a customer audit even when the XRF gun is back in its case.</p>

      <h2>What a red flag looks like in practice</h2>
      <ul>
        <li>"Food-grade stainless" with no grade number, no MTR and no lab report — three absences, one conclusion.</li>
        <li>A single generic "304 report" reused across every model and year, with no model or batch linkage.</li>
        <li>Magnet sticks firmly to the shell AND the factory refuses XRF — walk away.</li>
        <li>Price far under the 304 band with a "same material, better price" story — the material is where the discount came from.</li>
      </ul>
      <p>Our <a href="/how-to-compare-china-drinkware-supplier-quotes.html">supplier quote comparison guide</a> folds material verification into the full checklist, and our <a href="/a-aql-2-5-sampling-chart-for-drinkware.html">AQL 2.5 inspection guide</a> shows how material checks fold into pre-shipment inspection sampling.</p>

      <div class="lp-callout"><strong>Where STWADD fits:</strong> we are a <strong>factory-backed supply company, not a reseller</strong>, established in 2017 in Yongkang, China. Production runs to our specification through audited partner factories; we control spec, coatings, decoration and packaging, station QC on the line and inspect to AQL 2.5. We publish our original third-party test reports on the <a href="/certifications.html">certifications page</a>, supply 304/316 material declarations with mill traceability on request, and we will run XRF on your samples — including the parts most factories would rather not show: inner welds, lid inserts and base seals.</div>

      <h2>FAQ: verifying 304 stainless steel</h2>
      <h3>Does a magnet sticking to my bottle mean it is not 304?</h3><p>Not necessarily. Formed and welded areas can be mildly magnetic while remaining genuine 304. A magnet test can only exclude strong-ferritic substitution; confirm with XRF or a lab report before accusing or accepting.</p>
      <h3>How can I tell 304 from 201 without a lab?</h3><p>Chemically, only nickel content separates them reliably — which means XRF or a lab. Spot kits that read nickel roughly exist but are less reliable; treat any field method as screening and confirm anything commercially important with an instrument or a certificate.</p>
      <h3>What documents should a 304 supplier provide?</h3><p>Grade declaration per component, mill test certificate with heat number, and third-party food-contact/composition reports tied to the model and batch. If any of the three is missing, treat the grade as unverified.</p>
      <h3>Is XRF testing destructive or expensive?</h3><p>Non-destructive and quick — most port cities have service providers, and many factories (including ours) run their own guns for incoming material checks. A handheld XRF screening session costs a fraction of one rejected container.</p>

      <h2>Next step: get the material file with your quote</h2>
      <p>Send your model and quantity; we return the 304/316 material declaration, MTR availability, third-party report list and an itemised FOB quote — documents before deposit, as standard. Email <a href="mailto:bob@stwadd.com">bob@stwadd.com</a> or WhatsApp <a href="https://wa.me/8615088228843">+86 150 8822 8843</a>.</p>

      <div class="lp-cta">
        <a class="lp-btn-main" href="https://wa.me/8615088228843?text={wa}" target="_blank" rel="noopener">Ask for 304 verification on WhatsApp</a>
        <a class="lp-btn-mail" href="mailto:bob@stwadd.com?subject={subj}&body={body}">Email the sourcing desk</a>
        <a class="lp-btn-ghost" href="/catalog-download.html">Download 2027 catalogue</a>
      </div>''',
 'faqs': [
  ("Does a magnet sticking to my bottle mean it is not 304?",
   "Not necessarily. Formed and welded areas can be mildly magnetic while remaining genuine 304. A magnet test excludes strong-ferritic substitution; confirm with XRF or a lab report."),
  ("How can I tell 304 from 201 without a lab?",
   "Only nickel content separates them reliably, which means XRF or a lab. Field spot kits are screening only; confirm anything commercially important with an instrument or certificate."),
  ("What documents should a 304 supplier provide?",
   "Grade declaration per component, mill test certificate with heat number, and third-party food-contact/composition reports tied to the model and batch."),
  ("Is XRF testing destructive or expensive?",
   "Non-destructive and quick; handheld XRF screening costs a fraction of one rejected container."),
 ],
},
]

# ---------------------------------------------------------------- engine
import urllib.parse

OLD_SLUG = 'a-reach-compliant-stainless-steel-bottle'
OLD_TITLE = 'REACH Compliance for Stainless Steel Bottles: Coatings, Inks and the SVHC Question'
OLD_DESC = 'A buyer guide to REACH for stainless steel water bottles: how the SVHC Candidate List, Article 33 and SCIP duties work, where restricted substances sit in coatings and inks, and why REACH is not food-contact approval. Factory-backed supply company in Yongkang, est. 2017.'
OLD_KEYWORDS = None  # replaced by regex

BODY_START = '<div class="unit-ai-article-detail__detail_html">'
BODY_END_MARK = '</div>\n  </div>\n</div>\n\n<script src="/assets/js/site/search-entry.js"'


def render_article(base, art):
    s = base
    slug, title, desc, kw = art['slug'], art['title'], art['desc'], art['keywords']
    old_kw = re.search(r'<meta name="keywords" content="([^"]*)"', base).group(1)

    # global slug / title / desc / keywords replacement
    s = s.replace(OLD_SLUG, slug)
    s = s.replace(OLD_TITLE, html.escape(title, quote=False))
    s = s.replace(OLD_DESC, html.escape(desc, quote=False))
    s = s.replace(old_kw, html.escape(kw, quote=False))
    s = s.replace('content="REACH Compliance for Stainless Steel Bottles: Coatings, Inks and the SVHC Question"',
                  f'content="{html.escape(title, quote=True)}"')  # og:image:alt etc.

    # dates
    s = re.sub(r'"datePublished": "[^"]*"', f'"datePublished": "{TODAY}"', s)
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{TODAY}"', s)

    # FAQ JSON-LD block
    faq_items = ',\n'.join(
        '    {\n      "@type": "Question",\n      "name": %s,\n      "acceptedAnswer": {\n        "@type": "Answer",\n        "text": %s\n      }\n    }'
        % (json_dumps(q), json_dumps(a))
        for q, a in art['faqs'])
    faq_json = ('<script type="application/ld+json">\n{\n  "@context": "https://schema.org",\n'
                '  "@type": "FAQPage",\n  "mainEntity": [\n' + faq_items + '\n  ]\n}\n</script>')
    i = s.find('"@type": "FAQPage"')
    st = s.rfind('<script type="application/ld+json">', 0, i)
    en = s.find('</script>', i) + len('</script>')
    s = s[:st] + faq_json + s[en:]

    # body
    wa = urllib.parse.quote(art['wa_msg'])
    subj = urllib.parse.quote(art['mailto_subj'])
    mbody = urllib.parse.quote(art['mailto_body'])
    body = art['body'].format(quick=art['quick'], wa=wa, subj=subj, body=mbody)
    st = s.find(BODY_START) + len(BODY_START)
    en = s.find(BODY_END_MARK)
    if st < len(BODY_START) or en < 0:
        raise RuntimeError('body markers not found for ' + slug)
    s = s[:st] + '\n\n      ' + body + '\n    ' + s[en:]

    # crumb span text (visual breadcrumb)
    s = s.replace('<span>' + OLD_TITLE + '</span>', '<span>' + html.escape(title, quote=False) + '</span>')
    return s


def json_dumps(x):
    import json
    return json.dumps(x, ensure_ascii=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--apply', action='store_true')
    args = ap.parse_args()
    base = open(BASE, encoding='utf-8').read()
    old_kw = re.search(r'<meta name="keywords" content="([^"]*)"', base).group(1)

    # internal link targets sanity check
    problems = []
    for art in ARTICLES:
        for href in set(re.findall(r'href="(/[^"#?]+)"', art['body'])):
            tgt = href.lstrip('/')
            if 'mailto' in href or 'wa.me' in href:
                continue
            if not os.path.exists(tgt):
                problems.append((art['slug'], href))

    for art in ARTICLES:
        s = render_article(base, dict(art, keywords=art['keywords']))
        out = art['slug'] + '.html'
        # sanity: no old slug/title residue
        residue = [x for x in ('REACH Compliance', OLD_DESC[:40]) if x in s]
        if residue:
            problems.append((out, 'residue: ' + ','.join(residue)))
        try:
            from html.parser import HTMLParser
            class P(HTMLParser):
                def error(self, m):
                    raise RuntimeError(m)
            p = P(); p.feed(s)
        except Exception as e:
            problems.append((out, f'HTML parse: {e}'))
        print(f"{out}: {len(s)} bytes")
        if args.apply:
            open(out, 'w', encoding='utf-8').write(s)

    if problems:
        print('\n!! PROBLEMS:')
        for a, b in problems:
            print('  ', a, '->', b)
        return 1
    print('\nno problems detected' + ('' if args.apply else '  (dry run - pass --apply to write)'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
