import os

# Base URL
BASE_URL = "https://qa.appedo.com:9779/"

# Credentials (in a real scenario, use environment variables)
USERNAME = os.getenv("APPEDO_USER", "CH25Q001")
PASSWORD = os.getenv("APPEDO_PASSWORD", "Welcome@123")

# Timeouts
DEFAULT_TIMEOUT = 30000
NETWORK_IDLE_TIMEOUT = 10000

# Browser Config
HEADLESS = False
BROWSER_CHANNEL = "chrome"
