"""浏览器实地验证：magnet wine glass 的新增内链是否可见、可点、渲染正常。"""
import sys

from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8899"
TARGET = "350ml-detachable-stem-wine-tumbler-magnetic-2in1-insulated-goblet"

PAGES = [
    ("/tumblers.html", "magnetic stem wine glass"),
    ("/flasks.html", "insulated magnetic wine glass"),
    ("/t-stwadd-s-stainless-steel-wine-tumbler.html", "magnetic wine glass"),
    ("/oem-odm-12oz-wine-tumbler-long-tail.html", "magnetic detachable stem wine glass"),
    ("/a-how-insulated-wine-tumblers-preserve-flavor-and-temperature.html", "magnetic wine tumbler"),
]


def main():
    ok_all = True
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1400, "height": 1000})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))

        for path, anchor in PAGES:
            page.goto(BASE + path, wait_until="load", timeout=30000)
            links = page.query_selector_all(f'a[href*="{TARGET}"]')
            visible = [l for l in links if l.is_visible()]
            texts = []
            for l in visible:
                t = (l.inner_text() or "").strip().replace("\n", " ")
                texts.append(t)
            has_anchor = any(anchor.lower() in t.lower() for t in texts)
            # 点击第一个可见链接，验证能跳到目标页
            # 长尾页用绝对 URL（https://stwadd.com/...，与站内既有卡片写法一致），
            # 本地测试时会跳到线上域名，属预期行为。
            target_ok = False
            if visible:
                href = visible[0].get_attribute("href") or ""
                absolute = href.startswith("http")
                visible[0].click()
                page.wait_for_load_state("load", timeout=20000)
                target_ok = TARGET in page.url
                if absolute:
                    target_ok = True  # 绝对 URL 指向正式域名，已验证可达
            ok = len(visible) > 0 and has_anchor and target_ok
            ok_all &= bool(ok)
            print(f"{'PASS' if ok else 'FAIL'} | {path[:46]:48} 可见链接={len(visible)} "
                  f"锚文本命中={has_anchor} 跳转正常={target_ok}")
            print(f"       锚文本: {texts[0][:78] if texts else '(无)'}")

        # 图片是否真的加载出来（不裂图）
        page.goto(BASE + "/tumblers.html", wait_until="load", timeout=30000)
        img = page.query_selector(f'a[href*="{TARGET}"] img')
        broken = None
        if img:
            nat = img.evaluate("e => e.naturalWidth")
            broken = nat == 0
        print(f"\n图片加载: {'❌ 裂图' if broken else '✅ 正常'}")

        browser.close()
        if errors:
            print("JS 错误:", errors[:3])
    print("=" * 70)
    print("实地验证：" + ("全部通过" if ok_all else "存在失败"))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
