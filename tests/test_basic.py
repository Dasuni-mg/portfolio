import os

def test_page_title(page):
    assert "Dasuni Nuwanika- portfolio" in page.title()

def test_sections_visible(page):
    sections = [
        "welcome-hero", "about", "education", "skills",
        "experience", "profiles", "portfolio", "contact"
    ]
    for section_id in sections:
        assert page.is_visible(f"#{section_id}")

def test_no_console_errors(page):
    errors = []
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    page.reload()
    assert len(errors) == 0, f"Console errors found: {errors}"
