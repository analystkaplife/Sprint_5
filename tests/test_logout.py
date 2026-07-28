# tests/test_logout.py
from .locators import *
from .urls import BASE_URL, LOGIN_URL, PROFILE
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login(driver, email, password):
    driver.get(LOGIN_URL)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(INPUT_LOGIN_EMAIL))
    driver.find_element(*INPUT_LOGIN_EMAIL).send_keys(email)
    driver.find_element(*INPUT_LOGIN_PASSWORD).send_keys(password)
    driver.find_element(*BUTTON_LOGIN).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_ORDER))

def test_logout(driver, registered_user):
    """Выход из аккаунта по кнопке «Выход» в личном кабинете"""
    login(driver, registered_user["email"], registered_user["password"])

    driver.find_element(*BUTTON_PERSONAL_CABINET).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(PROFILE))

    # Ждём кнопку «Выход» и кликаем
    logout_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(BUTTON_LOGOUT)
    )
    logout_btn.click()

    WebDriverWait(driver, 10).until(EC.url_to_be(LOGIN_URL))
    assert driver.find_element(*BUTTON_LOGIN).is_displayed()