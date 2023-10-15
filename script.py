import time
import os
from datetime import datetime

import requests
from bs4 import BeautifulSoup

# Define the URL of the website you want to poll
website_url = "https://omakase.in/en/r/gv412216"
button_selector = ".p-r_reserve_action_reserve"  # Replace with the actual selector for your button

session_cookie = os.environ.get('SESSION_COOKIE')

session = requests.Session()
session.headers.update({'Cookie': session_cookie})

# Function to check the button's disabled status
def check_button_status():
    try:
        # Send an HTTP GET request to the website
        response = response = session.get(website_url)
        response.raise_for_status()  # Raise an exception for HTTP errors
        
        # Parse the HTML content
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find the button element by its selector
        button = soup.select_one(button_selector).find_all()[0]
        
        print(button)

        if button is not None and 'disabled' in button.get('class', []):
            print(f"Button is disabled at {datetime.now()}")
        else:
            print(f"Button is enabled at {datetime.now()}")
    except Exception as e:
        print(f"Error: {e}")

# Define the polling schedule
now = datetime.now()
start_time = datetime.now().replace(hour=15, minute=0, second=0, microsecond=0)
end_time = datetime.now().replace(hour=18, minute=0, second=0, microsecond=0)

# Poll every 30 seconds between 3pm and 5pm
while True:
    check_button_status()
    time.sleep(15)
