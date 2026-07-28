# Раздел «Конструктор» 
from .locators import *
from .urls import BASE_URL
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_navigate_to_buns_section(driver):
    """Проверка перехода к разделу «Булки»"""
    driver.get(BASE_URL)
    # Сначала кликаем по другой вкладке, потом по «Булкам», чтобы гарантированно сработало переключение
    sauces_tab = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TAB_SAUCES))
    driver.execute_script("arguments[0].click();", sauces_tab)
    buns_tab = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TAB_BUNS))
    driver.execute_script("arguments[0].click();", buns_tab)
    # Ждём появления заголовка «Булки» и скроллим к нему
    buns_header = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(SECTION_HEADER_BUNS))
    driver.execute_script("arguments[0].scrollIntoView(true);", buns_header)
    assert buns_header.is_displayed()

def test_navigate_to_sauces_section(driver):
    """Проверка перехода к разделу «Соусы»"""
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TAB_SAUCES)).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(SECTION_HEADER_SAUCES))
    assert driver.find_element(*SECTION_HEADER_SAUCES).is_displayed()

def test_navigate_to_fillings_section(driver):
    """Проверка перехода к разделу «Начинки»"""
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(TAB_FILLINGS)).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(SECTION_HEADER_FILLINGS))
    assert driver.find_element(*SECTION_HEADER_FILLINGS).is_displayed()