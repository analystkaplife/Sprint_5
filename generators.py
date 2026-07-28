import random
import string

def generate_email(name="PAVEL", surname="IKONOPISTSEV", cohort="5111", domain="yandex.ru"):
    """Генерирует email в формате имя_фамилия_номер_когорты_3цифры@домен"""
    digits = ''.join(random.choices(string.digits, k=3))
    return f"{name}_{surname}_{cohort}_{digits}@{domain}"

def generate_password(length=8):
    """Генерирует пароль из букв и цифр длиной не менее 6 символов"""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))