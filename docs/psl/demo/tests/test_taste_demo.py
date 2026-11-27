#!/usr/bin/env python3
"""Playwright smoke test for the PSL Taste demo (docs/psl/demo/taste-psl-ui.html).

Run on a desktop/CI with Playwright + Chromium installed:
    pip install playwright && playwright install chromium
    python docs/psl/demo/tests/test_taste_demo.py

The sandbox cannot download Chromium (egress to cdn.playwright.dev is blocked),
so this script is intended to run where a browser is available.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
TARGET = (HERE.parent / "taste-psl-ui.html").as_uri()
OUT = HERE / "output" / "taste-demo.png"
OUT.parent.mkdir(parents=True, exist_ok=True)


def main() -> int:
    failures = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        errors = []
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))

        page.goto(TARGET, wait_until="networkidle")
        page.wait_for_timeout(600)

        # assertions
        if not page.locator("section").count():
            failures.append("no <section> screens found")
        if not page.locator("[data-enter]").count():
            failures.append("no hero entrance element ([data-enter])")
        if "إرفاق" not in page.inner_text("body"):
            failures.append("attach button text missing")
        if page.locator(".pulse").count() == 0:
            failures.append("status pulse (dealt moment) missing")

        page.screenshot(path=str(OUT), full_page=True)
        browser.close()

    if errors:
        failures.append(f"console/page errors: {errors[:3]}")
    if failures:
        print("FAIL:", "; ".join(failures))
        print(f"screenshot: {OUT}")
        return 1
    print("PASS: taste demo rendered, all key elements present")
    print(f"screenshot: {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
