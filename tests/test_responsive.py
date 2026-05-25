import os

def capture_at_size(browser, width, height, name):
    page = browser.new_page(viewport={"width": width, "height": height})
    file_path = f"file://{os.path.abspath('index.html')}"
    page.goto(file_path)
    os.makedirs("tests/screenshots", exist_ok=True)
    page.screenshot(path=f"tests/screenshots/{name}.png", full_page=True)
    page.close()

def test_responsive_screenshots(browser_instance):
    viewports = [
        (1920, 1080, "desktop"),
        (768, 1024, "tablet"),
        (375, 667, "mobile")
    ]
    for w, h, name in viewports:
        capture_at_size(browser_instance, w, h, name)
        assert os.path.exists(f"tests/screenshots/{name}.png")
