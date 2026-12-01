# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys

# driver = webdriver.Chrome()
# driver.maximize_window()

# # 1. Open Wikipedia home page & search
# driver.get("https://www.wikipedia.org/")
# searchbar = driver.find_element(By.XPATH, "//input[@id='searchInput']")
# searchbar.send_keys("Artificial Intelligence", Keys.RETURN)
# time.sleep(3)

# # 2. Read heading & paragraphs
# heading = driver.find_element(By.ID, "firstHeading")
# print("Heading:", heading.text)

# paras = driver.find_elements(By.XPATH, "//p")
# print("Para 1:", paras[1].text)
# print("Para 2:", paras[2].text)

# # 3. Count all links on the page
# links = driver.find_elements(By.TAG_NAME, "a")
# print("Total links:", len(links))

# # 4. Scroll down & take a screenshot
# driver.execute_script("window.scrollBy(0, 500)")
# time.sleep(1)
# driver.save_screenshot("wikipedia_demo.png")

# # 5. Go back & close browser
# driver.back()
# time.sleep(2)
# print("Back on page:", driver.title)

# driver.quit()