
import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

# Create folder
os.makedirs("mobiles", exist_ok=True)

# Open Flipkart
driver.get("https://www.flipkart.com/")

# Search Realme mobiles
search = wait.until(
    EC.element_to_be_clickable((By.NAME, "q"))
)

search.send_keys("mobiles realme")
search.send_keys(Keys.ENTER)

time.sleep(3)

# Select RAM filter
driver.find_element(
    By.XPATH,
    '//*[@id="container"]/div/div[3]/div/div[1]/div/div[1]/div/section[2]/div[2]/div/div[2]/div/label/div[2]'
).click()

time.sleep(3)

# Pagination and HTML storage
page = 1

while True:

    # Scroll to bottom
    driver.execute_script("""
        window.scrollTo(0, document.documentElement.scrollHeight);
    """)

    time.sleep(2)

    # Get current page HTML
    html = driver.page_source

    # Save each page separately
    filename = f"mobiles/page_{page}.html"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Page {page} saved: {filename}")

    try:
        next_button = wait.until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//a[.//span[normalize-space()='Next']]"
            ))
        )

        old_html = driver.page_source

        next_button.click()

        # Wait for next page to load
        wait.until(lambda d: d.page_source != old_html)

        page += 1

    except TimeoutException:
        print("No more pages available.")
        break

print("Total pages saved:", page)
