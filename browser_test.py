from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://www.guvi.in/")
print("page Title:", driver.title)
print("Current URL:",driver.current_url)
driver.quit()
