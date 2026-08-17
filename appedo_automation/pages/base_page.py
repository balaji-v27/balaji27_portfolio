from playwright.sync_api import Page, Locator

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        self.page.goto(url)

    def get_by_role(self, role: str, name: str = None) -> Locator:
        return self.page.get_by_role(role, name=name)

    def get_by_placeholder(self, text: str, exact: bool = False) -> Locator:
        return self.page.get_by_placeholder(text, exact=exact)
    
    def wait_for_load(self):
        self.page.wait_for_load_state("networkidle")
