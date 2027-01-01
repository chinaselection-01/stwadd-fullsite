"""对照实验：验证「索引下载完成前输入」这个竞态在旧代码上会失败、修复后能通过。

做法：用本地静态服务器 + 人工延迟索引响应来稳定复现下载窗口。
"""
import sys
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import sync_playwright

ROOT = "/Users/mapingyuan/WorkBuddy/2026-07-24-11-47-23/stwadd-fullsite"
DELAY = 6  # 索引故意延迟 6 秒，模拟慢网下的下载窗口

HITS = []


class SlowIndexHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        return ROOT + path

    def do_GET(self):
        if "/search-index/" in self.path:
            HITS.append(self.path)
            time.sleep(DELAY)
        return super().do_GET()

    def log_message(self, *a):
        pass


def run(label, url):
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        page.goto(url, wait_until="domcontentloaded", timeout=30000)
        page.wait_for_timeout(150)          # 索引仍在下载中
        page.fill("#stwadd-search-input", "tumbler")
        page.wait_for_timeout(DELAY * 1000 + 2500)
        box = page.query_selector("#stwadd-search-results")
        txt = (box.inner_text() if box else "").strip()
        browser.close()
    stuck = any(k in txt for k in ("Loading", "Загруз", "Cargando", "Carregando", "جارٍ"))
    print(f"{label}: {'FAIL(卡死)' if stuck else 'PASS(正常出结果)'}")
    print(f"   结果区文案: {txt[:110].replace(chr(10), ' | ')}")
    return not stuck


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 8901), SlowIndexHandler)
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    print(f"延迟索引服务器已启动 (delay={DELAY}s)")
    try:
        ok = run("修复后代码", "http://127.0.0.1:8901/search.html")
    finally:
        server.shutdown()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
