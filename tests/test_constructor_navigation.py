# tests/test_constructor_navigation.py
from selenium.webdriver.common.by import By
from .locators import *                         # все локаторы (теперь включая BUTTON_ORDER)
from .urls import BASE_URL, LOGIN_URL, PROFILE
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login(driver, email, password):
    """Вспомогательная функция авторизации"""
    driver.get(LOGIN_URL)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(INPUT_LOGIN_EMAIL))
    driver.find_element(*INPUT_LOGIN_EMAIL).send_keys(email)
    driver.find_element(*INPUT_LOGIN_PASSWORD).send_keys(password)
    driver.find_element(*BUTTON_LOGIN).click()
    # Признак успешного входа — появление кнопки «Оформить заказ»
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_ORDER))

def test_navigate_to_constructor_via_button(driver, registered_user):
    """Переход из личного кабинета в конструктор по клику на «Конструктор»"""
    login(driver, registered_user["email"], registered_user["password"])

    # Переход в личный кабинет
    driver.find_element(*BUTTON_PERSONAL_CABINET).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(PROFILE))

    # Клик по кнопке «Конструктор» (локатор уже исправлен в locators.py)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(BUTTON_CONSTRUCTOR)).click()

    # Проверка, что вернулись на главную (кнопка «Оформить заказ»)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_ORDER))
    assert driver.find_element(*BUTTON_ORDER).is_displayed()

def test_navigate_to_constructor_via_logo(driver, registered_user):
    """Переход из личного кабинета в конструктор по клику на логотип Stellar Burgers"""
    login(driver, registered_user["email"], registered_user["password"])

    driver.find_element(*BUTTON_PERSONAL_CABINET).click()
    WebDriverWait(driver, 10).until(EC.url_to_be(PROFILE))

    # Клик по логотипу
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGO)).click()

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_ORDER))
    assert driver.find_element(*BUTTON_ORDER).is_displayed()