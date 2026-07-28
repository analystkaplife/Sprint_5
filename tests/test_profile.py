# tests/test_profile.py
from locators import *
from urls import PROFILE
from helpers import login
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestProfile:

    def test_navigate_to_personal_cabinet(self, driver, registered_user):
        """Переход по клику на «Личный кабинет»"""
        login(driver, registered_user["email"], registered_user["password"])
        driver.find_element(*BUTTON_PERSONAL_CABINET).click()
        WebDriverWait(driver, 10).until(EC.url_to_be(PROFILE))
        assert driver.current_url == PROFILE