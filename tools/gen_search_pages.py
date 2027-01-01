#!/usr/bin/env python3
"""生成各语言的搜索页面。"""
import os, json

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

META = {
 'en': dict(path='search.html', lang='en', dir='ltr', hreflang='en',
   title='Search Products, Guides &amp; Factory Resources | STWADD',
   desc='Search STWADD for insulated bottles, tumblers, flasks, MOQ, materials and OEM guides. Instant results across products, buying guides and factory articles.',
   h1='Search STWADD',
   lead='Find products, buying guides and factory answers in seconds.',
   suggest='Popular: insulated tumbler &middot; MOQ &middot; 316 steel &middot; custom logo bottle',
   og='en_US'),
 'ru': dict(path='ru/search.html', lang='ru', dir='ltr', hreflang='ru',
   title='Поиск по продукции и каталогу | STWADD',
   desc='Поиск по STWADD: термобутылки, тумблеры, фляги, MOQ, материалы и OEM-руководства.',
   h1='Поиск по STWADD',
   lead='Найдите продукцию, руководства по закупке и ответы фабрики за секунды.',
   suggest='Популярное: термокружка &middot; MOQ &middot; сталь 316 &middot; бутылка с логотипом',
   og='ru_RU'),
 'es': dict(path='es/search.html', lang='es', dir='ltr', hreflang='es',
   title='Buscar productos y guías | STWADD',
   desc='Busca en STWADD: botellas, vasos térmicos, MOQ, materiales y guías OEM.',
   h1='Buscar en STWADD',
   lead='Encuentra productos, guías de compra y respuestas de fábrica en segundos.',
   suggest='Popular: vaso térmico &middot; MOQ &middot; acero 316 &middot; botella con logo',
   og='es_ES'),
 'pt': dict(path='pt/search.html', lang='pt', dir='ltr', hreflang='pt',
   title='Buscar produtos e guias | STWADD',
   desc='Busque no STWADD: garrafas, copos térmicos, MOQ, materiais e guias OEM.',
   h1='Buscar no STWADD',
   lead='Encontre produtos, guias de compra e respostas de fábrica em segundos.',
   suggest='Popular: copo térmico &middot; MOQ &middot; aço 316 &middot; garrafa com logotipo',
   og='pt_BR'),
 'ar': dict(path='ar/search.html', lang='ar', dir='rtl', hreflang='ar',
   title='البحث عن المنتجات والأدلة | STWADD',
   desc='ابحث في STWADD عن الزجابات والأكواب الحرارية والحد الأدنى للطلب والمواد وأدلة OEM.',
   h1='البحث في STWADD',
   lead='اعثر على المنتجات وأدلة الشراء وإجابات المصنع في ثوانٍ.',
   suggest='الأكثر بحثاً: كوب حراري &middot; الحد الأدنى &middot; فولاذ 316 &middot; زجاجة بشعار',
   og='ar_AE'),
}

# 每个语言的首页链接
HOME = {'en': '/', 'ru': '/ru/', 'es': '/es/', 'pt': '/pt/', 'ar': '/ar/'}

CSS = """
:root{--red:#c41e3a;--dark:#111418;--blue:#2f6fb0;--line:#e6e8eb;--bg:#fff;--muted:#6b7280}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif;color:var(--dark);background:#f6f7f9;line-height:1.65}
a{color:inherit;text-decoration:none}
.header{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;padding:12px 24px}
.logo{font-weight:800;font-size:22px;color:var(--red);letter-spacing:.5px}
.logo span{color:var(--dark)}
.nav{display:flex;gap:22px;font-size:15px}
.nav a:hover{color:var(--red)}
.cta{background:var(--red);color:#fff;padding:9px 18px;border-radius:6px;font-weight:600;font-size:14px}
.wrap{max-width:960px;margin:0 auto;padding:0 20px}
.crumb{font-size:13px;color:var(--muted);padding:14px 0}
.crumb a:hover{color:var(--red)}
.s-hero{background:#fff;border:1px solid var(--line);border-radius:12px;padding:30px;margin-bottom:20px}
.s-hero h1{font-size:28px;margin-bottom:8px}
.s-hero p{color:#374151;margin-bottom:20px}
.s-form{display:flex;gap:10px}
.s-form input{flex:1;min-width:0;border:1px solid var(--line);border-radius:8px;padding:13px 16px;font-size:16px;font-family:inherit;outline:none}
.s-form input:focus{border-color:var(--blue);box-shadow:0 0 0 3px rgba(47,111,176,.14)}
.s-form button{background:var(--red);color:#fff;border:0;border-radius:8px;padding:13px 26px;font-size:15px;font-weight:600;cursor:pointer;font-family:inherit}
.s-form button:hover{background:#a81a31}
.s-count{font-size:13px;color:var(--muted);margin:0 0 12px}
.s-item{background:#fff;border:1px solid var(--line);border-radius:10px;padding:18px 20px;margin-bottom:12px}
.s-title{font-size:18px;margin-bottom:6px;line-height:1.35}
.s-title a:hover{color:var(--red)}
.s-desc{font-size:14px;color:#4b5563;margin-bottom:8px}
.s-more{font-size:13px;color:var(--blue);font-weight:600}
.s-empty{background:#fff;border:1px dashed var(--line);border-radius:10px;padding:26px;text-align:center;color:var(--muted)}
.s-suggest{margin-top:10px;font-size:13px;color:var(--muted);text-align:center}
mark{background:#fff3c4;color:inherit;padding:0 2px;border-radius:2px}
.footer{background:#0c0f14;color:#9ca3af;padding:30px 0;font-size:14px;margin-top:30px}
.footer .wrap{display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px}
.footer a{color:#cbd5e1}
.footer a:hover{color:#fff}
@media(max-width:640px){.s-form{flex-direction:column}.s-hero{padding:22px}.s-hero h1{font-size:22px}}
"""

NAV = {
 'en': [('Home','/'),('Products','/all-products.html'),('Guides','/guides/index.html'),('OEM/ODM','/oem-odm.html'),('Sourcing','/sourcing-agent.html'),('Contact','/contact-us.html')],
 'ru': [('Главная','/ru/'),('Продукция','/ru/product.html'),('Guides','/ru/guides/index.html'),('OEM/ODM','/ru/p-oem-odm-bulk-insulated-water-bottles-factory-for-outdoor.html'),('Контакты','/ru/contact-us.html')],
 'es': [('Inicio','/es/'),('Productos','/es/product.html'),('Guides','/es/guides/index.html'),('OEM/ODM','/es/p-oem-odm-bulk-insulated-water-bottles-factory-for-outdoor.html'),('Contacto','/es/contact-us.html')],
 'pt': [('Início','/pt/'),('Produtos','/pt/product.html'),('Guides','/pt/guides/index.html'),('OEM/ODM','/pt/p-oem-odm-bulk-insulated-water-bottles-factory-for-outdoor.html'),('Contato','/pt/contact-us.html')],
 'ar': [('الرئيسية','/ar/'),('المنتجات','/ar/product.html'),('الأدلة','/ar/guides/index.html'),('OEM/ODM','/ar/p-oem-odm-bulk-insulated-water-bottles-factory-for-outdoor.html'),('اتصل بنا','/ar/contact-us.html')],
}

def esc(s):
    return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')

for key, m in META.items():
    is_en = key == 'en'
    home = HOME[key]
    base = '' if is_en else '/' + key
    # 各语言页的 URL 前缀（用于 canonical / hreflang）
    def u(p):
        if is_en:
            return p
        return '/' + key + (p if p.startswith('/') else '/' + p)

    alts = []
    alts.append('    <link rel="alternate" hreflang="x-default" href="https://stwadd.com/search.html" />')
    for k2, m2 in META.items():
        alts.append(f'    <link rel="alternate" hreflang="{m2["hreflang"]}" href="https://stwadd.com/{m2["path"]}" />')

    # NAV 里已经是站内完整路径（不含语言前缀），需按语言加前缀
    def navlink(p):
        # NAV 中已是站内完整路径（各语言项已含语言前缀），此处只补全首页形式
        return p
    nav_html = '\n'.join(f'      <a href="{navlink(p)}">{esc(t)}</a>' for t, p in NAV[key])

    html = f"""<!DOCTYPE html>
<html lang="{m['lang']}" dir="{m['dir']}">
<head>
<meta charset="UTF-8">
<meta http-equiv="Content-Security-Policy" content="upgrade-insecure-requests">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{m['title']}</title>
<meta name="description" content="{m['desc']}">
<link rel="canonical" href="https://stwadd.com/{m['path']}">
{chr(10).join(alts)}
<meta property="og:title" content="{m['title']}">
<meta property="og:description" content="{m['desc']}">
<meta property="og:url" content="https://stwadd.com/{m['path']}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="STWADD">
<meta property="og:locale" content="{m['og']}">
<meta property="og:image" content="https://stwadd.com/images/og-default.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "STWADD",
  "url": "https://stwadd.com/",
  "potentialAction": {{
    "@type": "SearchAction",
    "target": {{ "@type": "EntryPoint", "urlTemplate": "https://stwadd.com/search.html?q={{search_term_string}}" }},
    "query-input": "required name=search_term_string"
  }}
}}
</script>
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{ "@type": "ListItem", "position": 1, "name": "{esc(m['h1'])}", "item": "https://stwadd.com/{m['path']}" }}
  ]
}}
</script>
<style>{CSS}</style>
</head>
<body>
<header class="header">
  <a class="logo" href="{home}">ST<span>WADD</span></a>
  <nav class="nav">
{nav_html}
  </nav>
  <a class="cta" href="{navlink('/contact-us.html')}">Inquiry Now</a>
</header>

<div class="wrap">
  <div class="crumb"><a href="{home}">Home</a> &rsaquo; <span>Search</span></div>

  <section class="s-hero">
    <h1>{m['h1']}</h1>
    <p>{m['lead']}</p>
    <form class="s-form" id="stwadd-search-form" role="search">
      <input type="search" id="stwadd-search-input" name="q" autocomplete="off"
             placeholder="{{PLACEHOLDER}}" aria-label="Search">
      <button type="submit">{{BTNLABEL}}</button>
    </form>
    <p class="s-suggest" style="text-align:left;margin-top:12px">{m['suggest']}</p>
  </section>

  <p class="s-count" id="stwadd-search-count"></p>
  <div id="stwadd-search-results">
    <div class="s-empty">{{LOADING}}</div>
  </div>
</div>

<footer class="footer">
  <div class="wrap">
    <span>&copy; {esc('Yongkang STWADD Houseware Co., Ltd.')}</span>
    <span><a href="{navlink('/contact-us.html')}">Contact</a> &middot; <a href="{navlink('/all-products.html')}">Products</a></span>
  </div>
</footer>

<script>
window.STWADD_SEARCH = {{ lang: "{key}", index: "/search-index/{key}.json", limit: 30 }};
</script>
<script src="/assets/js/site/search.js"></script>
<script src="/assets/js/site/search-entry.js" defer></script>
</body>
</html>
"""
    # 占位符本地化
    ph = {'en':'Search products, guides, MOQ, materials…','ru':'Поиск: продукция, каталог, MOQ, материалы…',
          'es':'Buscar productos, guías, MOQ, materiales…','pt':'Buscar produtos, guias, MOQ, materiais…',
          'ar':'ابحث عن المنتجات والأدلة والكميات…'}[key]
    btn = {'en':'Search','ru':'Искать','es':'Buscar','pt':'Buscar','ar':'بحث'}[key]
    ld = {'en':'Loading index…','ru':'Загрузка индекса…','es':'Cargando índice…',
          'pt':'Carregando índice…','ar':'جارٍ تحميل الفهرس…'}[key]
    html = html.replace('{PLACEHOLDER}', ph).replace('{LOADING}', ld)
    html = html.replace('{BTNLABEL}', btn)

    p = os.path.join(ROOT, m['path'])
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(html)
    print('生成', m['path'], len(html), '字符')
