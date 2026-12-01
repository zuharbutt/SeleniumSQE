import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.maximize_window()

####saucedemo######
driver.get("https://www.saucedemo.com/")

username = driver.find_element(By.ID, "user-name")
username.send_keys("standard_user")

password = driver.find_element(By.ID, "password")
password.send_keys("secret_sauce")
time.sleep(5)

loginbutton = driver.find_element(By.ID, "login-button")
loginbutton.click()

# dropdown = driver.find_element(By.XPATH, "//span[@class='select_container']")
# dropdown.click()
# time.sleep(5)

# option = driver.find_element(By.CSS_SELECTOR, "#header_container > div.header_secondary_container > div > span > select > option:nth-child(3)")
# option.click()
# time.sleep(5)

##if we dropdown using select####
dropdown = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
dropdown.select_by_visible_text("Price (low to high)")

items = driver.find_elements(By.XPATH, "//div[@class='inventory_item_name ']")
print(items[0].text)
print(items[1].text)
print(items[2].text)

driver.quit()
