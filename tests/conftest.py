import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from generators import generate_email, generate_password

@pytest.fixture(scope="function")
def driver():
    """Фикстура для создания и завершения работы драйвера"""
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    yield driver
    driver.quit()

@pytest.fixture
def test_user():
    """Фикстура, возвращающая сгенерированные тестовые данные"""
    email = generate_email()
    password = generate_password()
    name = "TestUser"
    return {"email": email, "password": password, "name": name}

@pytest.fixture
def registered_user(driver, test_user):
    """Фикстура для регистрации пользователя (сложная логика предусловия)"""
    from helpers import register_user
    register_user(driver, test_user["name"], test_user["email"], test_user["password"])
    return test_user