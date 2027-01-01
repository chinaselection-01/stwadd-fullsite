#!/usr/bin/env python3
"""为 magnet wine glass 产品页构建多关键词站内链接。

背景：
  products/350ml-detachable-stem-wine-tumbler-magnetic-2in1-insulated-goblet.html
  是站内一个真实产品页，但只有 1 条入链（来自 index.html，锚文本 "Product details"，
  无关键词），且没有 ru/es/pt/ar 语言版本。它几乎没拿到任何站内话语权。

做法：
  在语义相关的来源页上，用「每页不同」的关键词锚文本指向它，
  锚文本覆盖不同的搜索意图（magnetic wine glass / detachable stem wine tumbler /
  2-in-1 magnetic wine goblet ...），避免锚文本单一化。

约束（与本项目既有教训一致）：
  - 只做加法：只插入新链接，绝不删除或改写既有正文/链接。
  - 来源页必须是 index 状态（给 noindex 页加链 = 权重黑洞）。
  - 目标页已收录于根 sitemap，不改动 sitemap。
  - 锚文本各不相同，且与该页上下文真的相关（不硬塞）。
"""
import re
import sys

TARGET = "/products/350ml-detachable-stem-wine-tumbler-magnetic-2in1-insulated-goblet.html"
TARGET_ABS = "https://stwadd.com" + TARGET

# ── 每个来源页一条链接，锚文本各不相同且贴合该页主题 ──────────────────────
# (来源文件, 锚文本, 插入模式, 注入的 HTML)
# 模式说明：
#   rel_grid     → 追加到 <div class="rel-grid"> 的卡片网格（产品页的相关产品位）
#   long_tail_grid → 追加到长尾页的 <div class="grid"> 型号网格（真实型号位）
#   paragraph    → 插入正文段落中的句子（框架文章页，无 rel-grid）
PLAN = [
    (
        "t-stwadd-s-stainless-steel-wine-tumbler.html",
        "magnetic wine glass",
        "rel_grid",
        '<a class="rel-card" href="{t}">\n'
        '      <img loading="lazy" src="/images/detachable-stem-wine-tumbler-magnetic.jpg" '
        'alt="350ml magnetic wine glass with detachable stem, 2-in-1 insulated wine goblet" '
        'width="800" height="800">\n'
        '      <span>350ml Magnetic Wine Glass, Detachable Stem 2-in-1 Insulated Goblet</span></a>',
    ),
    (
        "p-for-office-insulated-wine-tumbler-40oz-by-stwadd.html",
        "detachable stem wine tumbler",
        "rel_grid",
        '<a class="rel-card" href="{t}">\n'
        '      <img loading="lazy" src="/images/detachable-stem-wine-tumbler-2in1.jpg" '
        'alt="Detachable stem wine tumbler switching between stemmed goblet and stemless travel cup" '
        'width="800" height="800">\n'
        '      <span>350ml Detachable Stem Wine Tumbler, Magnetic 2-in-1 Insulated Goblet</span></a>',
    ),
    (
        "hot-selling-300ml-double-wall-304-stainless-steel-wine-insulated-glass-goblet-wine-cup-customized-champagne-glass.html",
        "2-in-1 magnetic wine goblet",
        "rel_grid",
        '<a class="rel-card" href="{t}">\n'
        '      <img loading="lazy" src="/images/detachable-stem-wine-tumbler-black.jpg" '
        'alt="2-in-1 magnetic wine goblet with removable magnetic stem, insulated stainless steel" '
        'width="800" height="800">\n'
        '      <span>2-in-1 Magnetic Wine Goblet, 350ml Detachable-Stem Insulated Wine Tumbler</span></a>',
    ),
    (
        "2024-hot-sales-8oz-stemless-champagne-glasses-double-wall-stainless-steel-champagne-flute-tumbler-vacuum-drink-cups-with-lids.html",
        "magnetic stemmed wine tumbler",
        "rel_grid",
        '<a class="rel-card" href="{t}">\n'
        '      <img loading="lazy" src="/images/detachable-stem-wine-tumbler-specs.jpg" '
        'alt="Magnetic stemmed wine tumbler, 350ml insulated stainless steel with detachable magnetic foot" '
        'width="800" height="800">\n'
        '      <span>350ml Magnetic Stemmed Wine Tumbler, 2-in-1 Insulated Goblet</span></a>',
    ),
    (
        "wine-tumbler-with-handle-12oz-16oz-double-wall-stainless-steel-vacuum-insulated-metal-wholesale-bulk-custom-300pcs.html",
        "magnetic 2-in-1 wine tumbler",
        "rel_grid",
        '<a class="rel-card" href="{t}">\n'
        '      <img loading="lazy" src="/images/detachable-stem-wine-tumbler-magnetic.jpg" '
        'alt="Magnetic 2-in-1 wine tumbler with detachable magnetic stem, 350ml insulated stainless steel" '
        'width="800" height="800">\n'
        '      <span>350ml Magnetic 2-in-1 Wine Tumbler, Detachable-Stem Insulated Wine Glass</span></a>',
    ),
    (
        "oem-odm-12oz-wine-tumbler-long-tail.html",
        "magnetic detachable stem wine glass",
        "long_tail_grid",
        '<article class="pcard">\n'
        '        <div class="thumb"><img src="https://stwadd.com/images/detachable-stem-wine-tumbler-magnetic.jpg" '
        'alt="Magnetic detachable stem wine glass, 350ml 2-in-1 insulated stainless steel wine goblet" '
        'loading="lazy" width="800" height="800"></div>\n'
        '        <div class="body"><span class="tag">REAL MODEL · 2-IN-1 DESIGN</span>\n'
        '          <h3>350ml Magnetic Detachable Stem Wine Glass, 2-in-1 Insulated Wine Tumbler</h3>\n'
        '          <a href="https://stwadd.com{t}" target="_blank" rel="noopener">{a}</a>\n'
        '        </div>\n'
        '      </article>',
    ),
    (
        "oem-odm-20oz-wine-tumbler-long-tail.html",
        "wine tumbler with a magnetic detachable stem",
        "long_tail_grid",
        '<article class="pcard">\n'
        '        <div class="thumb"><img src="https://stwadd.com/images/detachable-stem-wine-tumbler-2in1.jpg" '
        'alt="Wine tumbler with a magnetic detachable stem, 2-in-1 stemmed goblet and stemless travel cup" '
        'loading="lazy" width="800" height="800"></div>\n'
        '        <div class="body"><span class="tag">REAL MODEL · 2-IN-1 DESIGN</span>\n'
        '          <h3>Wine Tumbler With A Magnetic Detachable Stem, 350ml 2-in-1 Insulated Wine Glass</h3>\n'
        '          <a href="https://stwadd.com{t}" target="_blank" rel="noopener">{a}</a>\n'
        '        </div>\n'
        '      </article>',
    ),
    (
        "flasks.html",
        "insulated magnetic wine glass",
        "card_grid",
        '<a class="card" href="{t}"><div class="img">'
        '<img loading="lazy" src="/images/detachable-stem-wine-tumbler-black.jpg" '
        'alt="Insulated magnetic wine glass, 350ml 304 stainless steel inner with detachable magnetic stem" '
        'onerror="this.style.display=\'none\'" width="800" height="800"></div>'
        '<div class="body"><div class="name">350ml Insulated Magnetic Wine Glass, Detachable-Stem 2-in-1 Wine Goblet</div></div></a>',
    ),
    (
        "tumblers.html",
        "magnetic stem wine glass",
        "card_grid",
        '<a class="card" href="{t}"><div class="img">'
        '<img loading="lazy" src="/images/detachable-stem-wine-tumbler-specs.jpg" '
        'alt="Magnetic stem wine glass, 350ml insulated wine tumbler with removable magnetic foot" '
        'onerror="this.style.display=\'none\'" width="800" height="800"></div>'
        '<div class="body"><div class="name">350ml Magnetic Stem Wine Glass, 2-in-1 Detachable-Stem Wine Tumbler</div></div></a>',
    ),
    (
        "a-how-insulated-wine-tumblers-preserve-flavor-and-temperature.html",
        "magnetic wine tumbler",
        "paragraph",
        'Our <a href="{t}">magnetic wine tumbler</a> takes that idea one step further: a detachable magnetic stem lets the same 350ml cup serve as an elegant stemmed goblet or a stemless travel tumbler.',
    ),
    (
        "a-what-are-the-key-features-of-an-insulated-wine-tumbler.html",
        "magnetic stemmed wine glass",
        "paragraph",
        'One design worth noting is the <a href="{t}">magnetic stemmed wine glass</a>, which pairs a detachable magnetic stem with double-wall insulation so it works as both a goblet and a travel cup.',
    ),
]

REL_CARD_RE = re.compile(r'(<div class="rel-grid">)(.*?)(</div>)', re.S)
REL_CARD_BLOCK_RE = re.compile(r'<div class="rel-grid">(.*?)</div>', re.S)
# 分类页的主产品网格：<div class="grid"> ... </div>，内含 <a class="card">
CARD_GRID_RE = re.compile(r'<div class="grid">(.*?)</div>\s*</section>', re.S)
# grid 容器可能带 id：<div class="grid" id="grid">
GRID_OPEN_RE = re.compile(r'<div class="grid"(?:\s[^>]*)?>')


def inject_rel_grid(html, card_html):
    """在 rel-grid 里追加一张卡片。"""
    m = REL_CARD_BLOCK_RE.search(html)
    if not m:
        return None
    inner = m.group(1)
    return html[:m.start(1)] + inner + card_html + html[m.end(1):]


def inject_card_grid(html, card_html):
    """在分类页的主产品网格（<div class="grid"> 内含 <a class="card">）追加一张卡。

    grid 内的 card 自带嵌套 div（img/body），且闭合后紧跟 FAQ 区块而非 </section>，
    因此用 div 深度计数定位真正的闭合点，比正则可靠。
    """
    m = re.search(r'<div class="grid">', html)
    if not m:
        return None
    i = m.end()
    depth = 1
    j = i
    while j < len(html) and depth > 0:
        nxt = re.search(r"<div\b|</div>", html[j:])
        if not nxt:
            return None
        tok = nxt.group(0)
        j += nxt.start() + len(tok)
        depth += 1 if tok == "<div" else -1
    if depth != 0:
        return None
    if 'class="card"' not in html[i:j]:
        return None
    # 插到最后一个 </a> 之后，保证新卡在网格内
    last = html.rfind("</a>", i, j)
    if last < 0:
        return None
    ins = last + len("</a>")
    return html[:ins] + card_html + html[ins:]


def inject_long_tail(html, card_html):
    """在长尾页的型号 grid 里追加一张卡片。

    grid 容器可能是 <div class="grid"> 或 <div class="grid" id="grid">，
    且内部 article 含有嵌套 div（thumb/body），因此用「div 深度计数定位 grid 闭合点
    + 取其中最后一个 </article>」来定插入点。
    """
    m = GRID_OPEN_RE.search(html)
    if not m:
        return None
    i = m.end()
    depth = 1
    j = i
    while j < len(html) and depth > 0:
        nxt = re.search(r"<div\b|</div>", html[j:])
        if not nxt:
            return None
        tok = nxt.group(0)
        j += nxt.start() + len(tok)
        depth += 1 if tok == "<div" else -1
    if depth != 0:
        return None
    last = html.rfind("</article>", i, j)
    if last < 0:
        return None
    ins = last + len("</article>")
    return html[:ins] + card_html + html[ins:]


def inject_paragraph(html, sentence_html):
    """在正文里找到讨论「传统红酒杯 vs 保温杯」的那一段，在其末尾追加一句带链接的话。

    判据：该段落同时提到 wine glass / wine tumbler 与 insulated / stainless steel，
    且段落够长（说明是正文论述而非导航文案）。
    """
    # 只在 <p> 里找，且要求段落文本足够长
    best = None
    for m in re.finditer(r"<p\b[^>]*>(.*?)</p>", html, re.S):
        inner = m.group(1)
        txt = re.sub(r"<[^>]+>", " ", inner)
        txt = re.sub(r"\s+", " ", txt).strip()
        if len(txt) < 200:
            continue
        if not re.search(r"wine glass|wine tumbler|glassware", txt, re.I):
            continue
        if not re.search(r"insulat|stainless", txt, re.I):
            continue
        best = m
        break
    if best is None:
        return None
    # 在该段落结束标签前插入
    close = best.end() - len("</p>")
    return html[:close] + " " + sentence_html + html[close:]


def main():
    changed = []
    for fname, anchor, mode, card in PLAN:
        try:
            html = open(fname, encoding="utf-8").read()
        except FileNotFoundError:
            print(f"SKIP  {fname} (文件不存在)")
            continue

        # 安全闸：来源页必须是 index 状态
        robots = re.search(r'name="robots" content="([^"]*)"', html)
        if robots and "noindex" in robots.group(1):
            print(f"SKIP  {fname} (noindex，权重黑洞)")
            continue
        # 安全闸：不得已有指向目标的链接
        if "350ml-detachable-stem-wine-tumbler-magnetic-2in1-insulated-goblet" in html:
            print(f"SKIP  {fname} (已存在指向目标的链接)")
            continue

        card_html = card.format(t=TARGET, a=anchor)
        if mode == "rel_grid":
            new_html = inject_rel_grid(html, card_html)
        elif mode == "card_grid":
            new_html = inject_card_grid(html, card_html)
        elif mode == "long_tail_grid":
            new_html = inject_long_tail(html, card_html)
        else:
            new_html = inject_paragraph(html, card_html)

        if new_html is None:
            print(f"FAIL  {fname} (未找到插入位置)")
            continue
        if new_html == html:
            print(f"FAIL  {fname} (内容未变化)")
            continue

        # 校验：链接确实写进去了
        if TARGET not in new_html:
            print(f"FAIL  {fname} (链接未写入)")
            continue
        # 校验：锚文本必须出现在「指向目标的链接」的文本内容里
        # （卡片里锚文本包在 <span>/<h3> 中，不能用裸字符串全文查找）
        link_ok = False
        for lm in re.finditer(
            r'<a[^>]+href="[^"]*350ml-detachable-stem-wine-tumbler-magnetic-2in1-insulated-goblet[^"]*"[^>]*>(.*?)</a>',
            new_html, re.S,
        ):
            ltxt = re.sub(r"<[^>]+>", "", lm.group(1)).strip()
            if anchor.lower() in ltxt.lower():
                link_ok = True
                break
        if not link_ok:
            print(f"FAIL  {fname} (锚文本未出现在目标链接中: {anchor})")
            continue

        open(fname, "w", encoding="utf-8").write(new_html)
        changed.append((fname, anchor))
        print(f"OK    {fname}  锚文本: {anchor!r}")

    print("=" * 70)
    print(f"已修改 {len(changed)} 个文件")
    anchors = [a for _, a in changed]
    dup = {a for a in anchors if anchors.count(a) > 1}
    if dup:
        print(f"!! 锚文本重复: {dup}")
        return 1
    print(f"锚文本全部唯一 ({len(set(anchors))} 个)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
