"""搜索在「索引请求失败」场景下的行为验证。

场景 A：索引返回 404 → 页面应显示本地化错误提示，不能永久卡在 Loading
场景 B：索引首次 500、重试后成功 → 页面应自动恢复并显示结果
"""
import sys
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import sync_playwright

ROOT = "/Users/mapingyuan/WorkBuddy/2026-07-24-11-47-23/stwadd-fullsite"
STATE = {"mode": "404", "hits": 0}


class FlakyHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        return ROOT + path

    def do_GET(self):
        if "/search-index/" in self.path:
            STATE["hits"] += 1
            if STATE["mode"] == "404":
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b"not found")
                return
            if STATE["mode"] == "flaky" and STATE["hits"] == 1:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(b"boom")
                return
            time.sleep(0.5)
        return super().do_GET()

    def log_message(self, *a):
        pass


def check(page, label, expect_has, expect_not=()):
    txt = page.query_selector("#stwadd-search-results").inner_text().strip()
    ok = expect_has.lower() in txt.lower() and all(k.lower() not in txt.lower() for k in expect_not)
    print(f"{'PASS' if ok else 'FAIL'} | {label} | 文案: {txt[:90].replace(chr(10), ' | ')}")
    return ok


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 8902), FlakyHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    results = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="chrome")
            page = browser.new_page()

            # A: 404
            STATE["mode"] = "404"
            STATE["hits"] = 0
            page.goto("http://127.0.0.1:8902/search.html", wait_until="domcontentloaded")
            page.fill("#stwadd-search-input", "tumbler")
            page.wait_for_timeout(4000)
            results.append(check(page, "索引404 → 本地化错误提示",
                                 "Search index unavailable", ("Loading",)))

            # B: 首次500，重试后成功
            STATE["mode"] = "flaky"
            STATE["hits"] = 0
            page.goto("http://127.0.0.1:8902/search.html", wait_until="domcontentloaded")
            page.fill("#stwadd-search-input", "tumbler")
            page.wait_for_timeout(6000)
            results.append(check(page, "首次500→重试成功 → 自动出结果",
                                 "Tumbler", ("Loading", "unavailable")))
            print(f"      索引请求次数 = {STATE['hits']}（应为 2：首发+重试）")

            browser.close()
    finally:
        server.shutdown()
    print("=" * 70)
    print(f"总计 {len(results)}，通过 {sum(results)}")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
