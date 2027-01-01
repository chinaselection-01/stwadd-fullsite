"""STWADD 搜索功能端到端验证（本地静态服务器 + 线上）。"""
import json
import sys
import time

from playwright.sync_api import sync_playwright

LOCAL = "http://127.0.0.1:8899"
ONLINE = "https://stwadd.com"

CASES = [
    # (base, lang_dir, query, 期望至少命中关键词之一)
    (LOCAL, "", "insulated tumbler", ["tumbler", "bottle"]),
    (LOCAL, "", "MOQ", ["moq"]),
    (LOCAL, "", "316 steel", ["steel", "316"]),
    (LOCAL, "/ru", "сталь", ["сталь", "steel", "316"]),
    (LOCAL, "/es", "vaso termico", ["vaso", "térmic", "termic"]),
    (LOCAL, "/pt", "copo termico", ["copo", "térmic", "termic"]),
    (LOCAL, "/ar", "كوب", ["كوب"]),
    (ONLINE, "", "insulated tumbler", ["tumbler", "bottle"]),
    (ONLINE, "/ru", "сталь", ["сталь", "steel"]),
    (ONLINE, "/es", "vaso termico", ["vaso", "térmic"]),
    (ONLINE, "/pt", "copo termico", ["copo", "térmic"]),
    (ONLINE, "/ar", "كوب", ["كوب"]),
]


def run_case(page, base, lang_dir, query, expect):
    url = f"{base}{lang_dir}/search.html"
    page.goto(url, wait_until="domcontentloaded", timeout=45000)
    page.wait_for_timeout(400)
    box = page.query_selector("#stwadd-search-results")
    # 等索引就绪：占位文案消失
    for _ in range(80):
        txt = (box.inner_text() if box else "").strip()
        if txt and "Loading" not in txt and "Загрузка" not in txt and "Cargando" not in txt \
           and "Carregando" not in txt and "جارٍ" not in txt:
            break
        page.wait_for_timeout(250)
    page.fill("#stwadd-search-input", query)
    page.wait_for_timeout(1200)
    txt = (box.inner_text() if box else "").strip()
    count_txt = ""
    cnt = page.query_selector("#stwadd-search-count")
    if cnt:
        count_txt = cnt.inner_text().strip()
    hits = [k for k in expect if k.lower() in txt.lower()]
    ok = bool(hits) and "0 results" not in count_txt and "results" not in count_txt.lower()[:1]
    if not hits and ("Loading" in txt or "Загруз" in txt or "Cargando" in txt or "جارٍ" in txt):
        ok = False
        reason = "卡在 loading"
    else:
        reason = "命中" if hits else f"未命中，期望其一 {expect}；实际前 120 字：{txt[:120]}"
    status = "PASS" if (hits and txt) else "FAIL"
    return status, reason, count_txt, txt[:80].replace("\n", " | ")


def main():
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(f"[console.{m.type}] {m.text}")
                if m.type == "error" else None)

        for base, lang_dir, query, expect in CASES:
            try:
                status, reason, count_txt, snippet = run_case(page, base, lang_dir, query, expect)
            except Exception as e:  # noqa: BLE001
                status, reason, count_txt, snippet = "ERROR", repr(e), "", ""
            results.append((base, lang_dir, query, status, reason, count_txt, snippet))

        # 专项：索引下载完成前就输入，不应永久卡 loading
        page.goto(f"{LOCAL}/search.html", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(120)
        page.fill("#stwadd-search-input", "tumbler")
        page.wait_for_timeout(3500)
        box = page.query_selector("#stwadd-search-results")
        early = (box.inner_text() if box else "").strip()
        results.append((
            "LOCAL", "(early-input)", "tumbler",
            "PASS" if ("tumbler" in early.lower() and "Loading" not in early) else "FAIL",
            f"提前输入后结果：{early[:100].replace(chr(10), ' | ')}",
            "", "",
        ))

        browser.close()

    print("=" * 78)
    for base, lang, q, status, reason, count, snippet in results:
        print(f"{status:5} | {base:26} {lang:12} | {q:18} | {count:12} | {reason}")
    print("=" * 78)
    bad = [r for r in results if r[3] != "PASS"]
    print(f"总计 {len(results)}，通过 {len(results) - len(bad)}，失败 {len(bad)}")
    if errors:
        print("页面错误：")
        for e in errors[:10]:
            print("  ", e)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
