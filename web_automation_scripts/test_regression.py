#to run: pytest test_regression.py -m regression


#pytest test_regression.py -m regression --html=report.html --self-contained-html
import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    drv = webdriver.Chrome()
    yield drv
    drv.quit()


@pytest.mark.regression
def test_login(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(1)

    assert "inventory.html" in driver.current_url


@pytest.mark.regression
def test_add_to_cart(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(1)

    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    time.sleep(1)

    assert driver.find_element(By.CLASS_NAME, "inventory_item_name").text == "Sauce Labs Backpack"