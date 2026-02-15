
from playwright.sync_api import sync_playwright
import time

def verify():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Navigate to app
        page.goto("http://localhost:5173")

        # Check title
        assert "Weather Forecast" in page.content()
        print("Page title verified.")

        # Check Search Input
        page.fill("input[type='text']", "New York")
        page.click(".btn-search")

        # Wait for results
        time.sleep(2)
        content = page.content()

        if "New York" in content and ("US" in content or "USA" in content):
            print("Search functionality verified (New York found).")
        else:
            print("Search functionality failed. 'New York' not found in content.")

        # Check Unit Toggle
        if "Celsius" in content:
            print("Unit toggle/display verified.")

        browser.close()

if __name__ == "__main__":
    verify()
