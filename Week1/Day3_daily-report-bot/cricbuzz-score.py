from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/")
    matchScore = page.locator("//span[text()='1st Test • New Zealand tour of Australia, 2026-27']").click()
    content = page.locator('div[class="flex flex-col gap-0"]').text_content()
    print(f"Match Score Details: {content}")
    page.screenshot(path="cricbuzz.png")
    browser.close()