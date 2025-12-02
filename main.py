# Создание .py‑файла под задание и импорт библиотек

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time
import random

WIKI_BASE_URL = "https://ru.wikipedia.org"


def open_browser():
    # выбирает нужный драйвер
    browser = webdriver.Chrome()
    browser.maximize_window()
    return browser


def open_wiki_search(browser, query: str):
    """Открывает главную страницу и переходит по запросу пользователя."""
    browser.get(f"{WIKI_BASE_URL}/wiki/Заглавная_страница")
    assert "Википедия" in browser.title
    time.sleep(2)

    search_box = browser.find_element(By.ID, "searchInput")
    search_box.clear()
    search_box.send_keys(query)
    search_box.send_keys(Keys.RETURN)
    time.sleep(2)

def read_paragraphs(browser):
    """Постепенно выводит параграфы текущей статьи."""
    paragraphs = browser.find_elements(By.TAG_NAME, "p")
    if not paragraphs:
        print("На странице не найдено параграфов.")
        return

    for paragraph in paragraphs:
        text = paragraph.text.strip()
        if not text:
            continue
        print("-" * 80)
        print(text)
        cmd = input('\nEnter — следующий абзац, "q" — вернуться в меню: ').strip().lower()
        if cmd == "q":
            break
