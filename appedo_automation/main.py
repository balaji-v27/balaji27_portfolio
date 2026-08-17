import time
import traceback
from utils.browser_setup import BrowserManager
from pages.login_page import LoginPage
from config import settings

def main():
    browser_manager = BrowserManager()
    
    try:
        page = browser_manager.start_browser()
        login_page = LoginPage(page)
        
        # execution flow
        login_page.load()
        login_page.click_student_login()
        
        login_page.login(settings.USERNAME, settings.PASSWORD)
        
        print("Login submitted. Waiting for navigation...")
        login_page.wait_for_load()
        print("Login flow complete successfully.")
        
    except Exception as e:
        print(f"An error occurred: {e}")
        traceback.print_exc()
        # In a real framework, we might take a screenshot here
        if browser_manager.page:
             browser_manager.page.screenshot(path="error_screenshot.png")
    
    finally:
        print("Browser will close in 5 seconds...")
        time.sleep(5)
        browser_manager.close_browser()

if __name__ == "__main__":
    main()
