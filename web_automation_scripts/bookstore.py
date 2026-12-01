import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://automationbookstore.dev")
time.sleep(2)

box = driver.find_element(By.XPATH, "//input[@id='searchBar']")
box.send_keys("a")
time.sleep(2)

titles = driver.find_elements(By.XPATH, "//h2")

print(titles[0].text)
print(titles[1].text)
print(titles[2].text)

driver.quit()


