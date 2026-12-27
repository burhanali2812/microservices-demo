import os
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8081")


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1365,900")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


def test_homepage_loads_and_displays_products(driver):
    driver.get(BASE_URL)

    assert driver.title == "Online Boutique"

    products = driver.find_elements(By.CSS_SELECTOR, "a[href*='/product/']")
    assert len(products) >= 1, "No product links found on homepage"

    assert "Hot Products" in driver.find_element(By.TAG_NAME, "body").text


def test_product_details_page(driver):
    driver.get(f"{BASE_URL}/product/OLJCESPC7Z")

    page_text = driver.find_element(By.TAG_NAME, "body").text

    assert "Sunglasses" in page_text
    assert "$19.99" in page_text
    assert driver.find_element(
        By.XPATH, "//button[contains(., 'Add To Cart')]"
    ).is_displayed()


def test_add_product_to_cart(driver):
    driver.get(f"{BASE_URL}/product/OLJCESPC7Z")

    driver.find_element(
        By.XPATH, "//button[contains(., 'Add To Cart')]"
    ).click()

    driver.get(f"{BASE_URL}/cart")

    WebDriverWait(driver, 10).until(
        lambda browser: "OLJCESPC7Z"
        in browser.find_element(By.TAG_NAME, "body").text
    )

    cart_text = driver.find_element(By.TAG_NAME, "body").text

    assert "Sunglasses" in cart_text
    assert "Quantity: 1" in cart_text
    assert "$19.99" in cart_text
    assert "$28.98" in cart_text
