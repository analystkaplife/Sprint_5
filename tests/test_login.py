# tests/test_login.py
from locators import *
from urls import BASE_URL, REGISTER_URL, FORGOT_PASSWORD_URL
from helpers import login
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestLogin:

    def test_login_via_main_button(self, driver, registered_user):
        """Вход по кнопке «Войти в аккаунт» на главной"""
        driver.get(BASE_URL)
        driver.find_element(*BUTTON_LOGIN_MAIN).click()
        login(driver, registered_user["email"], registered_user["password"])
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(BUTTON_ORDER)
        ).is_displayed()

    def test_login_via_personal_cabinet_button(self, driver, registered_user):
        """Вход через кнопку «Личный кабинет»"""
        driver.get(BASE_URL)
        driver.find_element(*BUTTON_PERSONAL_CABINET).click()
        login(driver, registered_user["email"], registered_user["password"])
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(BUTTON_ORDER)
        ).is_displayed()

    def test_login_via_registration_form(self, driver, registered_user):
        """Вход через кнопку в форме регистрации"""
        driver.get(REGISTER_URL)
        driver.find_element(*LINK_LOGIN).click()
        login(driver, registered_user["email"], registered_user["password"])
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(BUTTON_ORDER)
        ).is_displayed()

    def test_login_via_recovery_form(self, driver, registered_user):
        """Вход через кнопку в форме восстановления пароля"""
        driver.get(FORGOT_PASSWORD_URL)
        driver.find_element(*LINK_LOGIN).click()
        login(driver, registered_user["email"], registered_user["password"])
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(BUTTON_ORDER)
        ).is_displayed()