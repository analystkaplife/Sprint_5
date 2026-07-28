# tests/test_constructor.py
from locators import *
from urls import BASE_URL
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestConstructor:

    def test_navigate_to_buns_section(self, driver):
        """Проверка перехода к разделу «Булки»"""
        driver.get(BASE_URL)
        # Переключаемся на «Соусы», чтобы гарантированно уйти от активных «Булок»
        sauces_tab = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TAB_SAUCES))
        driver.execute_script("arguments[0].click();", sauces_tab)
        # Кликаем по «Булкам»
        buns_tab = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TAB_BUNS))
        driver.execute_script("arguments[0].click();", buns_tab)
        # Проверяем, что заголовок раздела отображается (ожидание внутри assert)
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(SECTION_HEADER_BUNS)
        ).is_displayed()

    def test_navigate_to_sauces_section(self, driver):
        """Проверка перехода к разделу «Соусы»"""
        driver.get(BASE_URL)
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TAB_SAUCES)).click()
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(SECTION_HEADER_SAUCES)
        ).is_displayed()

    def test_navigate_to_fillings_section(self, driver):
        """Проверка перехода к разделу «Начинки»"""
        driver.get(BASE_URL)
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TAB_FILLINGS)).click()
        assert WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(SECTION_HEADER_FILLINGS)
        ).is_displayed()