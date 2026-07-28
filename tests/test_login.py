from selenium.webdriver.common.by import By
from .locators import *
from .urls import BASE_URL, REGISTER_URL, FORGOT_PASSWORD_URL
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login(driver, email, password):
    # Ждём появления поля Email
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(INPUT_LOGIN_EMAIL))
    driver.find_element(*INPUT_LOGIN_EMAIL).send_keys(email)
    driver.find_element(*INPUT_LOGIN_PASSWORD).send_keys(password)
    # Ждём кликабельности кнопки "Войти"
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(BUTTON_LOGIN))
    driver.find_element(*BUTTON_LOGIN).click()

def test_login_via_main_button(driver, registered_user):
    driver.get(BASE_URL)
    driver.find_element(*BUTTON_LOGIN_MAIN).click()
    login(driver, registered_user["email"], registered_user["password"])

    # Диагностика (необязательно, но оставлена для отладки)
    print("Текущий URL:", driver.current_url)
    errors = driver.find_elements(*ERROR_PASSWORD)   # используем локатор ERROR_PASSWORD
    if errors:
        print("Найдена ошибка:", errors[0].text)

    # Проверка успешного входа по появлению кнопки «Оформить заказ»
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_ORDER))
    assert driver.find_element(*BUTTON_ORDER).is_displayed()

def test_login_via_personal_cabinet_button(driver, registered_user):
    driver.get(BASE_URL)
    driver.find_element(*BUTTON_PERSONAL_CABINET).click()
    login(driver, registered_user["email"], registered_user["password"])

    print("Текущий URL:", driver.current_url)
    errors = driver.find_elements(*ERROR_PASSWORD)
    if errors:
        print("Найдена ошибка:", errors[0].text)

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_ORDER))
    assert driver.find_element(*BUTTON_ORDER).is_displayed()

def test_login_via_registration_form(driver, registered_user):
    driver.get(REGISTER_URL)
    driver.find_element(*LINK_LOGIN).click()
    login(driver, registered_user["email"], registered_user["password"])

    print("Текущий URL:", driver.current_url)
    errors = driver.find_elements(*ERROR_PASSWORD)
    if errors:
        print("Найдена ошибка:", errors[0].text)

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_ORDER))
    assert driver.find_element(*BUTTON_ORDER).is_displayed()

def test_login_via_recovery_form(driver, registered_user):
    driver.get(FORGOT_PASSWORD_URL)
    driver.find_element(*LINK_LOGIN).click()
    login(driver, registered_user["email"], registered_user["password"])

    print("Текущий URL:", driver.current_url)
    errors = driver.find_elements(*ERROR_PASSWORD)
    if errors:
        print("Найдена ошибка:", errors[0].text)

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_ORDER))
    assert driver.find_element(*BUTTON_ORDER).is_displayed()