# tests/test_registration.py
from locators import *
from generators import generate_email, generate_password
from urls import REGISTER_URL, LOGIN_URL
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestRegistration:

    def test_successful_registration(self, driver):
        """Успешная регистрация"""
        email = generate_email()
        password = generate_password()
        name = "Test User"
        driver.get(REGISTER_URL)
        driver.find_element(*INPUT_NAME).send_keys(name)
        driver.find_element(*INPUT_EMAIL).send_keys(email)
        driver.find_element(*INPUT_PASSWORD).send_keys(password)
        driver.find_element(*BUTTON_REGISTER).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(LOGIN_URL))
        assert driver.find_element(*BUTTON_LOGIN).is_displayed()

    def test_registration_with_short_password_error(self, driver):
        """Ошибка для некорректного пароля"""
        email = generate_email()
        password = "12345"
        name = "Test"
        driver.get(REGISTER_URL)
        driver.find_element(*INPUT_NAME).send_keys(name)
        driver.find_element(*INPUT_EMAIL).send_keys(email)
        driver.find_element(*INPUT_PASSWORD).send_keys(password)
        driver.find_element(*BUTTON_REGISTER).click()
        error = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(ERROR_PASSWORD))
        assert "Некорректный пароль" in error.text