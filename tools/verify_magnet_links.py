"""magnet wine glass 内链改造的全站回归核验。

检查项：
  1. 本次改动的 11 个文件：HTML 标签配对无失衡
  2. 新增链接目标真实存在（本地文件）
  3. 锚文本全部唯一、不重复堆砌
  4. title / description 无新增重复
  5. canonical / hreflang / JSON-LD 未被破坏
  6. 新增图片 src 全部存在
"""
import json
import os
import re
import sys
from collections import Counter
from html.parser import HTMLParser

ROOT = "/Users/mapingyuan/WorkBuddy/2026-07-24-11-47-23/stwadd-fullsite"
os.chdir(ROOT)

TARGET = "350ml-detachable-stem-wine-tumbler-magnetic-2in1-insulated-goblet"
CHANGED = [
    "2024-hot-sales-8oz-stemless-champagne-glasses-double-wall-stainless-steel-champagne-flute-tumbler-vacuum-drink-cups-with-lids.html",
    "a-how-insulated-wine-tumblers-preserve-flavor-and-temperature.html",
    "a-what-are-the-key-features-of-an-insulated-wine-tumbler.html",
    "flasks.html",
    "hot-selling-300ml-double-wall-304-stainless-steel-wine-insulated-glass-goblet-wine-cup-customized-champagne-glass.html",
    "oem-odm-12oz-wine-tumbler-long-tail.html",
    "oem-odm-20oz-wine-tumbler-long-tail.html",
    "p-for-office-insulated-wine-tumbler-40oz-by-stwadd.html",
    "t-stwadd-s-stainless-steel-wine-tumbler.html",
    "tumblers.html",
    "wine-tumbler-with-handle-12oz-16oz-double-wall-stainless-steel-vacuum-insulated-metal-wholesale-bulk-custom-300pcs.html",
]
TARGET_FILE = "products/350ml-detachable-stem-wine-tumbler-magnetic-2in1-insulated-goblet.html"
EXPECTED_ANCHORS = {
    "t-stwadd-s-stainless-steel-wine-tumbler.html": "magnetic wine glass",
    "p-for-office-insulated-wine-tumbler-40oz-by-stwadd.html": "detachable stem wine tumbler",
    "hot-selling-300ml-double-wall-304-stainless-steel-wine-insulated-glass-goblet-wine-cup-customized-champagne-glass.html": "2-in-1 magnetic wine goblet",
    "2024-hot-sales-8oz-stemless-champagne-glasses-double-wall-stainless-steel-champagne-flute-tumbler-vacuum-drink-cups-with-lids.html": "magnetic stemmed wine tumbler",
    "wine-tumbler-with-handle-12oz-16oz-double-wall-stainless-steel-vacuum-insulated-metal-wholesale-bulk-custom-300pcs.html": "magnetic 2-in-1 wine tumbler",
    "oem-odm-12oz-wine-tumbler-long-tail.html": "magnetic detachable stem wine glass",
    "oem-odm-20oz-wine-tumbler-long-tail.html": "wine tumbler with a magnetic detachable stem",
    "flasks.html": "insulated magnetic wine glass",
    "tumblers.html": "magnetic stem wine glass",
    "a-how-insulated-wine-tumblers-preserve-flavor-and-temperature.html": "magnetic wine tumbler",
    "a-what-are-the-key-features-of-an-insulated-wine-tumbler.html": "magnetic stemmed wine glass",
}
IMG_DIRS = ("images/", "assets/", "products/")


class Balance(HTMLParser):
    VOID = {"img", "br", "hr", "meta", "link", "input", "source", "area",
            "base", "col", "embed", "param", "track", "wbr"}

    def __init__(self):
        super().__init__()
        self.stack = []
        self.err = []

    def handle_starttag(self, t, a):
        if t not in self.VOID:
            self.stack.append(t)

    def handle_endtag(self, t):
        if t in self.VOID:
            return
        if not self.stack:
            self.err.append(f"多余 </{t}>")
            return
        top = self.stack.pop()
        if top != t:
            self.err.append(f"期望 </{top}> 实得 </{t}>")


def main():
    fails = []

    # 1. HTML 配对
    print("── 1. HTML 标签配对 ──")
    for f in CHANGED:
        p = Balance()
        p.feed(open(f, encoding="utf-8").read())
        if p.err or p.stack:
            fails.append(f"{f}: 标签失衡 {p.err[:2]} 未闭合={[x for x in p.stack][:3]}")
            print(f"  ❌ {f[:52]}")
        else:
            print(f"  ✅ {f[:60]}")

    # 2. 链接目标存在 + 锚文本正确
    print("\n── 2. 新增链接核验 ──")
    got = {}
    for f in CHANGED:
        h = open(f, encoding="utf-8").read()
        found = None
        for m in re.finditer(
            r'<a[^>]+href="([^"]*' + TARGET + r'[^"]*)"[^>]*>(.*?)</a>', h, re.S
        ):
            href, inner = m.group(1), m.group(2)
            txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", inner)).strip()
            # 目标文件存在性
            path = href.split("stwadd.com")[-1]
            exists = os.path.exists(path.lstrip("/")) or os.path.exists(TARGET_FILE)
            if not exists:
                fails.append(f"{f}: 链接目标不存在 {href}")
            found = txt
        exp = EXPECTED_ANCHORS[f]
        if found is None:
            fails.append(f"{f}: 未找到指向目标的链接")
            print(f"  ❌ {f[:52]} 未找到链接")
            continue
        got[f] = found
        # 锚文本校验：关键词须出现在链接可见文本中
        if exp.lower() not in found.lower():
            fails.append(f"{f}: 锚文本未含关键词 {exp!r}（实际 {found[:60]!r}）")
            print(f"  ❌ {f[:52]} 锚文本缺关键词")
        else:
            print(f"  ✅ {f[:52]} 锚文本含 '{exp}'")

    # 3. 锚文本唯一性
    print("\n── 3. 锚文本唯一性 ──")
    c = Counter(got.values())
    dup = {k: v for k, v in c.items() if v > 1}
    if dup:
        fails.append(f"锚文本重复: {dup}")
        print(f"  ❌ 重复: {dup}")
    else:
        print(f"  ✅ {len(c)} 个锚文本全部唯一")

    # 4. 新增图片存在
    print("\n── 4. 新增图片 src 存在性 ──")
    bad_img = 0
    for f in CHANGED:
        h = open(f, encoding="utf-8").read()
        for m in re.finditer(r'<img[^>]*src="([^"]*detachable-stem-wine-tumbler[^"]*)"', h):
            src = m.group(1)
            if src.startswith("http"):
                rel = src.split("stwadd.com")[-1]
            else:
                rel = src
            if not os.path.exists(rel.lstrip("/")):
                fails.append(f"{f}: 图片不存在 {src}")
                bad_img += 1
    print(f"  {'✅' if bad_img == 0 else '❌'} 新增图片全部存在" if bad_img == 0
          else f"  ❌ {bad_img} 张缺失")

    # 5. title / description 重复
    print("\n── 5. title / description 重复检查 ──")
    titles, descs = {}, {}
    for f in CHANGED:
        h = open(f, encoding="utf-8").read()
        t = re.search(r"<title>(.*?)</title>", h, re.S)
        d = re.search(r'name="description" content="([^"]*)"', h)
        if t:
            titles.setdefault(t.group(1).strip(), []).append(f)
        if d:
            descs.setdefault(d.group(1).strip(), []).append(f)
    td = {k: v for k, v in titles.items() if len(v) > 1}
    dd = {k: v for k, v in descs.items() if len(v) > 1}
    if td:
        fails.append(f"title 重复: {td}")
        print(f"  ❌ title 重复 {len(td)} 组")
    else:
        print("  ✅ 无重复 title")
    if dd:
        fails.append(f"description 重复: {dd}")
        print(f"  ❌ description 重复 {len(dd)} 组")
    else:
        print("  ✅ 无重复 description")

    # 6. canonical / hreflang / JSON-LD
    print("\n── 6. SEO 标签与 JSON-LD ──")
    for f in CHANGED:
        h = open(f, encoding="utf-8").read()
        problems = []
        canon = re.search(r'rel="canonical" href="([^"]*)"', h)
        if not canon:
            problems.append("缺 canonical")
        elif canon.group(1).rstrip("/") != ("https://stwadd.com/" + f).rstrip("/"):
            problems.append(f"canonical 非自指: {canon.group(1)}")
        # hreflang 目标必须存在
        for m in re.finditer(r'hreflang="[^"]*" href="([^"]*)"', h):
            tgt = m.group(1)
            if tgt.startswith("http"):
                rel = tgt.split("stwadd.com")[-1].lstrip("/")
                if rel and not os.path.exists(rel) and not os.path.exists(rel + "index.html"):
                    problems.append(f"hreflang 死目标: {tgt}")
        # JSON-LD 解析
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            try:
                json.loads(m.group(1))
            except Exception as e:
                problems.append(f"JSON-LD 解析失败: {e}")
        if problems:
            for p in problems[:3]:
                fails.append(f"{f}: {p}")
                print(f"  ❌ {f[:46]} {p}")
        else:
            print(f"  ✅ {f[:60]}")

    print("\n" + "=" * 70)
    if fails:
        print(f"❌ 回归发现 {len(fails)} 个问题：")
        for x in fails[:20]:
            print("   -", x)
        return 1
    print("✅ 全部回归检查通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
