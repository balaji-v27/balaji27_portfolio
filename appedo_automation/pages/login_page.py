from pages.base_page import BasePage
from config import settings

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.url = settings.BASE_URL
    
    def load(self):
        print(f"Navigating to {self.url}...")
        self.navigate(self.url)
    
    def click_student_login(self):
        print("Clicking 'Student Login (LDAP)' button...")
        # Using the specific selector we found to be working and unique
        self.get_by_role("button", name="Student Login (LDAP)").click()

    def login(self, username, password):
        print("Filling credentials...")
        # Using the correct placeholders identified by the browser agent
        self.get_by_placeholder("Enter your User Id", exact=False).fill(username)
        self.get_by_placeholder("Enter your password", exact=False).fill(password)
        
        print("Clicking 'Sign in'...")
        self.get_by_role("button", name="Sign in").click()
