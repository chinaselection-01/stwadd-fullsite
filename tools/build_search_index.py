#!/usr/bin/env python3
"""构建 stwadd.com 站内搜索索引。

每种语言生成一个 JSON 索引文件：/search-index/{lang}.json
条目字段：u(url) t(title) d(description) k(keywords) x(text excerpt)

设计取舍：
- 只索引正文摘要（不含导航/页脚/脚本），避免索引膨胀
- 按语言拆分，搜索页只加载当前语言的索引
- 用紧凑的字段缩写，减小 JSON 体积
"""
import os, re, json, glob, html, unicodedata
from html.parser import HTMLParser

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'search-index')

LANGS = {
    'en': ['*.html', 'products/*.html', 'guides/*.html', 'video/*.html'],
    'ru': ['ru/*.html', 'ru/guides/*.html', 'ru/video/*.html'],
    'es': ['es/*.html', 'es/guides/*.html', 'es/video/*.html'],
    'pt': ['pt/*.html', 'pt/guides/*.html', 'pt/video/*.html'],
    'ar': ['ar/*.html', 'ar/guides/*.html', 'ar/video/*.html'],
}
# 正文摘要长度（字符）。约 300 字足够覆盖标题+首段的产品关键词
EXCERPT = 320


class Extractor(HTMLParser):
    """提取 title/description/keywords/h1/正文纯文本。"""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ''
        self.desc = ''
        self.keywords = ''
        self.h1 = ''
        self.body = []
        self._in = None      # 当前收集的标签
        self._buf = []
        self._skip = 0       # 跳过计数（script/style/nav/header/footer/aside）

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag in ('script', 'style', 'noscript'):
            self._skip += 1
            return
        if tag in ('nav', 'header', 'footer', 'aside'):
            self._skip += 1
            return
        if tag == 'meta':
            n = (d.get('name') or '').lower()
            if n == 'description' and not self.desc:
                self.desc = d.get('content') or ''
            elif n == 'keywords' and not self.keywords:
                self.keywords = d.get('content') or ''
            return
        if self._skip:
            return
        if tag in ('title', 'h1'):
            self._in = tag
            self._buf = []
        elif tag in ('p', 'h2', 'h3', 'li'):
            self._in = tag
            self._buf = []

    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript', 'nav', 'header', 'footer', 'aside'):
            if self._skip:
                self._skip -= 1
            return
        if self._in == tag:
            text = ' '.join(x.strip() for x in self._buf if x.strip())
            text = re.sub(r'\s+', ' ', text).strip()
            if tag == 'title':
                self.title = text
            elif tag == 'h1':
                if not self.h1:
                    self.h1 = text
            elif text:
                self.body.append(text)
            self._in = None
            self._buf = []

    def handle_data(self, data):
        if self._in:
            self._buf.append(data)


def norm(s):
    """去 HTML 实体、压缩空白。"""
    s = html.unescape(s or '')
    return re.sub(r'\s+', ' ', s).strip()


def norm_url(path):
    """转成站内绝对路径。"""
    p = path.replace('\\', '/')
    if p.endswith('/index.html'):
        p = p[:-len('index.html')]
    elif p == 'index.html':
        p = ''
    return '/' + p if p else '/'


def build():
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for lang, patterns in LANGS.items():
        files = []
        for pat in patterns:
            files.extend(glob.glob(os.path.join(ROOT, pat)))
        files = sorted(set(f for f in files if os.path.isfile(f)))

        entries = []
        seen = set()
        for path in files:
            rel = os.path.relpath(path, ROOT).replace('\\', '/')
            try:
                raw = open(path, encoding='utf-8', errors='replace').read()
            except Exception:
                continue
            p = Extractor()
            try:
                p.feed(raw)
            except Exception:
                pass

            url = norm_url(rel)
            if url in seen:
                continue
            seen.add(url)

            title = norm(p.title)
            desc = norm(p.desc)
            h1 = norm(p.h1)
            kw = norm(p.keywords)
            body = ' '.join(p.body)
            body = norm(body)[:EXCERPT]

            # 没有标题的页面跳过（多为工具页/空壳）
            if not title and not h1:
                continue
            # 搜索页本身不入索引（避免搜到搜索页自身）
            if url.endswith('/search.html'):
                continue

            entries.append({
                'u': url,
                't': (title or h1)[:180],
                'd': desc[:260],
                'k': kw[:200],
                'x': body,
            })

        # 去重：同名标题只保留第一个
        out = []
        tseen = set()
        for e in entries:
            key = re.sub(r'\s*\|\s*STWADD\s*$', '', e['t'], flags=re.I).strip().lower()
            if key and key in tseen:
                continue
            tseen.add(key)
            out.append(e)

        payload = {'lang': lang, 'items': out}
        fp = os.path.join(OUT, f'{lang}.json')
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(payload, f, ensure_ascii=False, separators=(',', ':'))
        size = os.path.getsize(fp)
        total += size
        print(f'{lang}: {len(out)} 条, {size/1024:.0f} KB')

    print(f'合计 {total/1024:.0f} KB')


if __name__ == '__main__':
    build()
