from selenium import webdriver
import requests

driver = webdriver.Chrome()
driver.get("https://www.google.com")

links = driver.find_elements("tag name", "a")
print(f"Total Links: {len(links)}")

for link in links:
    url = link.get_attribute("href")
    if not url:
        continue
    try:
        r = requests.get(url, timeout=5)
        print(f"OK - {url}" if r.status_code == 200 else f"BROKEN - {url} - {r.status_code}")
    except:
        print(f"BROKEN - {url}")

driver.quit()