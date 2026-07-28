# tests/test_constructor_navigation.py
from locators import *
from urls import BASE_URL, PROFILE
from helpers import login
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestConstructorNavigation:

    def test_navigate_to_constructor_via_button(self, driver, registered_user):
        """Переход из личного кабинета в конструктор по клику на «Конструктор»"""
        login(driver, registered_user["email"], registered_user["password"])

        # Переход в личный кабинет
        driver.find_element(*BUTTON_PERSONAL_CABINET).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(PROFILE))

        # Клик по кнопке «Конструктор»
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(BUTTON_CONSTRUCTOR)).click()

        # Проверка, что вернулись на главную (ожидание внутри assert)
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(BUTTON_ORDER)
        ).is_displayed()

    def test_navigate_to_constructor_via_logo(self, driver, registered_user):
        """Переход из личного кабинета в конструктор по клику на логотип Stellar Burgers"""
        login(driver, registered_user["email"], registered_user["password"])

        driver.find_element(*BUTTON_PERSONAL_CABINET).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(PROFILE))

        # Клик по логотипу
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGO)).click()

        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(BUTTON_ORDER)
        ).is_displayed()