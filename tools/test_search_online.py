"""线上验收：在真实 stwadd.com 上复现此前的故障窗口。

做法：用 Playwright 的路由拦截给索引请求加 4 秒延迟，
模拟用户在索引下载期间就输入关键词的场景——这正是旧代码卡死的情形。
"""
import sys

from playwright.sync_api import sync_playwright

ONLINE = "https://stwadd.com"

CASES = [
    ("", "insulated tumbler", "tumbler"),
    ("/ru", "сталь 316", "сталь"),
    ("/es", "vaso termico", "vaso"),
    ("/pt", "copo termico", "copo"),
    ("/ar", "كوب حراري", "كوب"),
]


def main():
    ok_all = True
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()

        # 给索引请求加延迟，稳定复现下载窗口
        def handler(route):
            import time
            time.sleep(4)
            route.continue_()

        page.route("**/search-index/*.json", handler)

        for lang_dir, query, expect in CASES:
            page.goto(f"{ONLINE}{lang_dir}/search.html", wait_until="domcontentloaded", timeout=45000)
            page.wait_for_timeout(100)          # 索引仍在下载
            page.fill("#stwadd-search-input", query)   # 下载期间就输入
            page.wait_for_timeout(7000)
            box = page.query_selector("#stwadd-search-results")
            txt = (box.inner_text() if box else "").strip()
            cnt = page.query_selector("#stwadd-search-count")
            count = cnt.inner_text().strip() if cnt else ""
            stuck = any(k in txt for k in ("Loading", "Загруз", "Cargando", "Carregando", "جارٍ"))
            hit = expect.lower() in txt.lower()
            ok = hit and not stuck and count
            ok_all &= bool(ok)
            print(f"{'PASS' if ok else 'FAIL'} | {ONLINE}{lang_dir}/search.html | {query!r} | {count} | "
                  f"{'卡死' if stuck else ('命中' if hit else '未命中')} | {txt[:70].replace(chr(10), ' | ')}")

        browser.close()
    print("=" * 78)
    print("线上验收：" + ("全部通过" if ok_all else "存在失败"))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
