import os
from selenium import webdriver
from selenium.webdriver.common.by import By


def _create_driver():
    remote_url = os.getenv("SELENIUM_REMOTE_URL", "http://localhost:4444/wd/hub")
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    return webdriver.Remote(command_executor=remote_url, options=options)


def test_demo_page_title():
    driver = _create_driver()
    try:
        driver.get("https://example.com")
        h1 = driver.find_element(By.TAG_NAME, "h1")
        assert "Example Domain" in h1.text
    finally:
        driver.quit()

