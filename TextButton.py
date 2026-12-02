from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.google.com")

box = driver.find_element(By.NAME, "q")
box.send_keys("Software Testing")
print("Text Entered:", box.get_attribute("value"))

driver.quit()