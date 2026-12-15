from pathlib import Path

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in [(1340, 880), (375, 810)]:
        t = b.new_page(viewport={"width": w, "height": h}, has_touch=w < 500)
        t.on("pageerror", lambda e: print(e))
        t.goto(Path("docs/index.html").resolve().as_uri())
        t.locator(".stop").first.tap() if w < 500 else t.locator(".stop").first.click()
        t.keyboard.press("ArrowDown")
        assert t.locator("body").inner_text().find("sketchbook unlocked") != -1
        t.locator("#bag").click()
        t.keyboard.press("Escape")
        t.reload()
        for n in [1, 0, 1, 1, 0, 0, 1]:
            t.locator("#card button").first.click()
            t.locator("#card button").nth(n).click()
            assert "restored" in t.locator("#card").inner_text(), t.locator(
                "#card"
            ).inner_text()
            assert t.evaluate("document.documentElement.scrollWidth") <= w
        t.locator("#relay").click()
        assert "Relay online" in t.locator("#card").inner_text()
        t.reload()
        assert "Relay online" in t.locator("#card").inner_text()
        print(w, "passed")
