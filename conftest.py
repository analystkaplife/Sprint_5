import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from tests.locators import *
from tests.urls import REGISTER_URL, LOGIN_URL
from tests.generators import generate_email, generate_password

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    yield driver
    driver.quit()

@pytest.fixture
def test_user():
    email = generate_email()
    password = generate_password()
    name = "TestUser"
    return {"email": email, "password": password, "name": name}

@pytest.fixture
def registered_user(driver, test_user):
    driver.get(REGISTER_URL)
    driver.find_element(*INPUT_NAME).send_keys(test_user["name"])
    driver.find_element(*INPUT_EMAIL).send_keys(test_user["email"])
    driver.find_element(*INPUT_PASSWORD).send_keys(test_user["password"])
    driver.find_element(*BUTTON_REGISTER).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(LOGIN_URL))
    return test_user