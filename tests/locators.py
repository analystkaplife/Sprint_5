from selenium.webdriver.common.by import By

# --- Главная страница ---
BUTTON_LOGIN_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")  # кнопка «Войти в аккаунт»
BUTTON_PERSONAL_CABINET = (By.XPATH, "//a[@href='/account']")  # кнопка «Личный кабинет»
LOGO = (By.XPATH, "//a[@href='/']/child::*[local-name()='svg']")  # логотип Stellar Burgers
BUTTON_CONSTRUCTOR = (By.XPATH, "//*[text()='Конструктор']")  # кнопка «Конструктор»
BUTTON_ORDER = (By.XPATH, "//button[text()='Оформить заказ']")  # кнопка «Оформить заказ» (признак авторизации/главной)

# --- Разделы конструктора ---
TAB_BUNS = (By.XPATH, "//span[text()='Булки']/parent::div")  # вкладка «Булки»
TAB_SAUCES = (By.XPATH, "//span[text()='Соусы']/parent::div")  # вкладка «Соусы»
TAB_FILLINGS = (By.XPATH, "//span[text()='Начинки']/parent::div")  # вкладка «Начинки»
SECTION_HEADER_BUNS = (By.XPATH, "//h2[text()='Булки']")  # заголовок раздела «Булки»
SECTION_HEADER_SAUCES = (By.XPATH, "//h2[text()='Соусы']")
SECTION_HEADER_FILLINGS = (By.XPATH, "//h2[text()='Начинки']")

# --- Форма регистрации ---
LINK_REGISTER = (By.XPATH, "//a[@href='/register']")  # ссылка «Зарегистрироваться»
INPUT_NAME = (By.XPATH, "//label[text()='Имя']/following-sibling::input")  # поле «Имя»
INPUT_EMAIL = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # поле Email
INPUT_PASSWORD = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # поле Пароль
BUTTON_REGISTER = (By.XPATH, "//button[text()='Зарегистрироваться']")  # кнопка отправки
ERROR_PASSWORD = (By.XPATH, "//p[contains(@class, 'input__error')]")  # ошибка некорректного пароля

# --- Форма входа ---
LINK_LOGIN = (By.XPATH, "//a[@href='/login']")  # ссылка «Войти» на форме регистрации/восстановления
INPUT_LOGIN_EMAIL = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # поле Email в форме входа
INPUT_LOGIN_PASSWORD = (By.XPATH, "//input[@type='password']")  # поле Пароль в форме входа
BUTTON_LOGIN = (By.XPATH, "//button[text()='Войти']")  # кнопка «Войти»

# --- Личный кабинет ---
BUTTON_LOGOUT = (By.XPATH, "//button[text()='Выход']")  # кнопка «Выйти»
TEXT_PROFILE = (By.XPATH, "//p[text()='В этом разделе вы можете изменить свои персональные данные']")  # текст в ЛК
LINK_RECOVERY = (By.XPATH, "//a[@href='/forgot-password']")  # ссылка «Восстановить пароль»