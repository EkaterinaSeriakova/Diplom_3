# UI-тесты Stellar Burgers

Автоматизированные UI-тесты веб-приложения Stellar Burgers (Selenium WebDriver).

## Структура проекта

- `pages/` — Page Object'ы страниц (главная, логин, лента заказов);
- `tests/` — тестовые сценарии и фикстуры (`conftest.py`);
- `api_client.py` — API-помощник для регистрации/логина пользователей перед UI-тестами;
- `helpers.py` — генерация тестовых данных.

## Запуск тестов

python -m pytest tests --alluredir=allure_results
