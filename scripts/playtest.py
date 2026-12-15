from pathlib import Path

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in [(1340, 880), (375, 810)]:
        t = b.new_page(viewport={"width": w, "height": h}, has_touch=w < 500)
        errors = []
        t.on("pageerror", errors.append)
        t.goto(Path("docs/index.html").resolve().as_uri())
        t.locator(".stop").first.tap() if w < 500 else t.locator(".stop").first.click()
        t.keyboard.press("ArrowDown")
        assert t.locator("body").inner_text().find("sketchbook unlocked") != -1
        t.locator("#bag").click()
        t.keyboard.press("Escape")
        t.reload()
        for n in [1, 0, 1, 1, 0, 0, 1]:
            t.locator("#card button").first.click()
            score = t.locator("#score").inner_text()
            t.locator("#card button").nth(1 - n).click()
            assert "Signal lost" in t.locator("#feedback").inner_text()
            assert t.locator("#card details").first.evaluate("el => el.open")
            assert t.locator("#score").inner_text() == score
            t.locator("#card button").nth(n).click()
            assert "restored" in t.locator("#card").inner_text(), t.locator(
                "#card"
            ).inner_text()
            assert t.evaluate("document.documentElement.scrollWidth") <= w
        t.locator("#relay").click()
        assert "Relay online" in t.locator("#card").inner_text()
        t.reload()
        assert "Relay online" in t.locator("#card").inner_text()
        t.close()
        assert not errors, [str(error) for error in errors]
        print(w, "passed")
