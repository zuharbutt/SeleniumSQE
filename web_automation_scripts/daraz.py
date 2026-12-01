# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys

# driver = webdriver.Chrome()
# driver.maximize_window()

# # 1. Open Daraz & search for a product
# driver.get("https://www.daraz.pk/")
# time.sleep(3)

# search = driver.find_element(By.ID, "q")
# search.send_keys("wireless mouse", Keys.RETURN)
# time.sleep(4)

# # 2. Click the first product in search results
# product = driver.find_element(By.CSS_SELECTOR, 'a[href*="-i"][href*=".html"]')
# product.click()
# time.sleep(3)

# # 3. Print product title & price
# title = driver.find_element(By.TAG_NAME, "h1")
# print("Product:", title.text)

# price = driver.find_element(By.CSS_SELECTOR, '[class*="pdp-price"]')
# print("Price:", price.text)

# # 4. Click "Add to Cart" & take a screenshot
# add_btn = driver.find_element(By.XPATH, "//*[text()='Add to Cart']")
# add_btn.click()
# time.sleep(3)

# driver.save_screenshot("daraz_demo.png")
# print("Screenshot saved!")

# driver.quit()