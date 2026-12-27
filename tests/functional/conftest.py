import os
import re
import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver:
            os.makedirs("reports/screenshots", exist_ok=True)
            filename = re.sub(r"[^a-zA-Z0-9_-]", "_", item.name)
            path = f"reports/screenshots/{filename}.png"
            driver.save_screenshot(path)
            print(f"\nFailure screenshot saved: {path}")
