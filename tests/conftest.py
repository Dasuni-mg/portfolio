import os
import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser_instance():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()

@pytest.fixture(scope="module")
def page(browser_instance):
    page = browser_instance.new_page()
    file_path = f"file://{os.path.abspath('index.html')}"
    page.goto(file_path)
    yield page
    page.close()
