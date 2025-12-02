# Создание .py‑файла под задание и импорт библиотек

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import random

# Шаг 1. Получение запроса пользователя
# Запрос у пользователя строки поиска:
query = input("Введите запрос для Википедии:")
# Создание объекта браузера и переход на главную страницу сайта
browser = webdriver.Chrome()
browser.get("https://ru.wikipedia.org/wiki/Заглавная_страница")

# Шаг 2. Переход по первоначальному запросу
# Поиск поля поиска
browser.find_element(By.ID, "searchInput")