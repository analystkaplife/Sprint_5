# helpers.py (находится в корне проекта)
from locators import *
from urls import LOGIN_URL
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login(driver, email, password):
    """Вспомогательная функция авторизации"""
    driver.get(LOGIN_URL)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(INPUT_LOGIN_EMAIL))
    driver.find_element(*INPUT_LOGIN_EMAIL).send_keys(email)
    driver.find_element(*INPUT_LOGIN_PASSWORD).send_keys(password)
    driver.find_element(*BUTTON_LOGIN).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_ORDER))

def register_user(driver, name, email, password):
    """Вспомогательная функция регистрации пользователя"""
    from urls import REGISTER_URL
    driver.get(REGISTER_URL)
    driver.find_element(*INPUT_NAME).send_keys(name)
    driver.find_element(*INPUT_EMAIL).send_keys(email)
    driver.find_element(*INPUT_PASSWORD).send_keys(password)
    driver.find_element(*BUTTON_REGISTER).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(LOGIN_URL))