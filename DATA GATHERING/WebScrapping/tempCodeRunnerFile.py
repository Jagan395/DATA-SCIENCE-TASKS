import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
driver=webdriver.Chrome()
driver.get("https://www.google.com/")
time.sleep(1)
search=driver.find_element(by=By.NAME,value='q')
search.send_keys("myntra")
search.send_keys(Keys.ENTER)
time.sleep(3)