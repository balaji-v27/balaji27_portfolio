from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, channel="chrome")
        context = browser.new_context(ignore_https_errors=True)
        page = context.new_page()
        
        url = "https://qa.appedo.com:9779/"
        print(f"Navigating to {url}...")
        page.goto(url)
        print("Page loaded.")

        # Student Login
        try:
            print("Clicking 'Student' login...")
            page.get_by_role("button", name="Student Login (LDAP)").click()
            
            print("Filling credentials...")
            page.get_by_placeholder("Enter your User Id", exact=False).fill("CH25Q001")
            page.get_by_placeholder("Enter your password", exact=False).fill("Welcome@123")
            
            print("Clicking 'Sign in'...")
            page.get_by_role("button", name="Sign in").click()
            # Alternative if button name differs:
            # page.get_by_text("Sign in").click()

            print("Login submitted. Waiting for navigation...")
            page.wait_for_load_state("networkidle")
            print("Login flow complete.")
            
        except Exception as e:
            import traceback
            print(f"Error during login: {e}")
            traceback.print_exc()

        import time
        print("Browser will close in 10 seconds...")
        time.sleep(10)
        browser.close()

if __name__ == "__main__":
    run()
