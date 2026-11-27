#!/usr/bin/env python3
"""Playwright smoke test for the PSL HyperFrames promo (docs/psl/demo/hyperframes-psl-promo/index.html).

Validates the HyperFrames render contract actually executes in a browser:
GSAP loaded, a paused timeline exists, and the three scenes render.

Run on a desktop/CI with Playwright + Chromium installed:
    pip install playwright && playwright install chromium
    python docs/psl/demo/tests/test_hyperframes_promo.py
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
TARGET = (HERE.parent / "hyperframes-psl-promo" / "index.html").as_uri()
OUT = HERE / "output" / "hyperframes-promo.png"
OUT.parent.mkdir(parents=True, exist_ok=True)


def main() -> int:
    failures = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        errors = []
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))

        page.goto(TARGET, wait_until="networkidle")
        page.wait_for_timeout(800)

        # GSAP loaded?
        has_gsap = page.evaluate("typeof window.gsap !== 'undefined'")
        if not has_gsap:
            failures.append("GSAP not loaded")
        # paused timeline registered?
        has_timeline = page.evaluate(
            "!!(window.__timelines && window.__timelines['main'] && window.__timelines['main'].paused())"
        )
        if not has_timeline:
            failures.append("window.__timelines['main'] paused timeline missing")
        # composition markup present?
        if page.locator("[data-composition-id]").count() == 0:
            failures.append("no [data-composition-id] element")
        # can we seek the timeline?
        try:
            page.evaluate("window.__timelines['main'].seek(3)")
            page.wait_for_timeout(300)
        except Exception as e:  # noqa
            failures.append(f"timeline seek failed: {e}")

        page.screenshot(path=str(OUT), full_page=False)
        browser.close()

    if errors:
        failures.append(f"console/page errors: {errors[:3]}")
    if failures:
        print("FAIL:", "; ".join(failures))
        print(f"screenshot: {OUT}")
        return 1
    print("PASS: HyperFrames promo renders, GSAP + paused timeline present, seek works")
    print(f"screenshot: {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
