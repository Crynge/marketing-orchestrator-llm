from __future__ import annotations

import os
from pathlib import Path

from playwright.sync_api import sync_playwright


def main() -> None:
    target_url = os.environ.get("SMOKE_URL", "http://127.0.0.1:3000")
    screenshot_path = (
        Path(__file__).resolve().parents[1] / "docs" / "screenshots" / "dashboard-home.png"
    )
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 1400}, device_scale_factor=1)
        page.goto(target_url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(2500)
        page.screenshot(path=str(screenshot_path), full_page=True)
        title = page.locator("h1").text_content()
        assert title == "Marketing Orchestrator LLM"
        browser.close()


if __name__ == "__main__":
    main()
