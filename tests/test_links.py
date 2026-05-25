import os

def test_internal_links(page):
    links = page.query_selector_all('a[href^="#"]')
    for link in links:
        href = link.get_attribute("href")
        if href != "#":
            assert page.query_selector(href) is not None, f"Broken internal link: {href}"

def test_asset_links(page):
    # Check images
    images = page.query_selector_all('img')
    for img in images:
        src = img.get_attribute("src")
        if src:
            if not src.startswith("http"):
                clean_src = src.replace("./", "").replace("//", "/")
                assert os.path.exists(clean_src), f"Missing local image: {src} (cleaned: {clean_src})"

def test_resume_download(page):
    resume_link = page.query_selector('a[href$=".pdf"]')
    assert resume_link is not None
    href = resume_link.get_attribute("href")
    assert os.path.exists(href), f"Resume file not found: {href}"
