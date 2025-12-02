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

def collect_internal_links(browser, limit=10):
    """
    Собирает внутренние ссылки из основного содержимого статьи.
    Возвращает список кортежей (текст, полный_url).
    """
    links_data = []

    try:
        content = browser.find_element(By.ID, "mw-content-text")
    except Exception:
        # если не нашли блок контента — пытаемся по всей странице
        content = browser

    links = content.find_elements(By.TAG_NAME, "a")

    for link in links:
        href = link.get_attribute("href")
        text = link.text.strip()

        if not href or not text:
            continue

        # внутренние ссылки на статьи
        if href.startswith(f"{WIKI_BASE_URL}/wiki/"):
            links_data.append((text, href))

    # убираем дубли по href, сохраняем порядок
    unique = []
    seen = set()
    for text, href in links_data:
        if href not in seen:
            seen.add(href)
            unique.append((text, href))

    return unique[:limit]


def choose_and_follow_link(browser):
    """Даёт выбрать одну из внутренних ссылок и переходит по ней."""
    links = collect_internal_links(browser, limit=10)

    if not links:
        print("Не удалось найти связанные внутренние статьи.")
        return

    print("\nДоступные связанные статьи:")
    for i, (text, href) in enumerate(links, start=1):
        print(f"{i}. {text} ({href})")

    while True:
        choice = input('Введите номер статьи для перехода или "q" для отмены: ').strip().lower()
        if choice == "q":
            return
        if not choice.isdigit():
            print("Введите номер или q.")
            continue
        idx = int(choice)
        if not (1 <= idx <= len(links)):
            print("Некорректный номер.")
            continue

        _, href = links[idx - 1]
        browser.get(href)
        time.sleep(2)
        return

def main():
    browser = open_browser()
    try:
        query = input("Введите запрос для поиска в Википедии: ").strip()
        if not query:
            print("Пустой запрос. Завершение.")
            return

        open_wiki_search(browser, query)

        while True:
            print("\nТекущая страница:", browser.title)
            print("Выберите действие:")
            print("1 — листать параграфы текущей статьи")
            print("2 — перейти на одну из внутренних статей")
            print("3 — выйти из программы")

            choice = input("Ваш выбор: ").strip()

            if choice == "1":
                read_paragraphs(browser)
            elif choice == "2":
                choose_and_follow_link(browser)
            elif choice == "3":
                print("Выход из программы.")
                break
            else:
                print("Некорректный выбор. Повторите ввод.")

    finally:
        browser.quit()


if __name__ == "__main__":
    main()