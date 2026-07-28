# tests/test_profile.py
from .locators import *
from .urls import BASE_URL, LOGIN_URL, PROFILE
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login(driver, email, password):
    """Вспомогательная функция для авторизации"""
    driver.get(LOGIN_URL)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(INPUT_LOGIN_EMAIL))
    driver.find_element(*INPUT_LOGIN_EMAIL).send_keys(email)
    driver.find_element(*INPUT_LOGIN_PASSWORD).send_keys(password)
    driver.find_element(*BUTTON_LOGIN).click()
    # Ожидаем появления кнопки «Оформить заказ» — признак успешного входа
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_ORDER))

def test_navigate_to_personal_cabinet(driver, registered_user):
    """Пункт задания: переход по клику на «Личный кабинет»"""
    login(driver, registered_user["email"], registered_user["password"])
    driver.find_element(*BUTTON_PERSONAL_CABINET).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(PROFILE))
    assert driver.current_url == PROFILE