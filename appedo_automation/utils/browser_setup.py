from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
from config import settings

class BrowserManager:
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

    def start_browser(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=settings.HEADLESS, 
            channel=settings.BROWSER_CHANNEL
        )
        self.context = self.browser.new_context(ignore_https_errors=True)
        self.page = self.context.new_page()
        return self.page

    def close_browser(self):
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
