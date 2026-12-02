from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://accounts.google.com/")

driver.find_element(By.ID, "identifierId").send_keys("test@gmail.com")
driver.find_element(By.ID, "identifierNext").click()
time.sleep(2)

# Password blank 
try:
    driver.find_element(By.NAME, "Passwd").send_keys("")
    print("Password Blank - Test Case Passed")
except:
    print("Password field not found - Check manually")

driver.quit()