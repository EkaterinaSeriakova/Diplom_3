import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

import api_client
from helpers import generate_user_data

import os
from selenium.webdriver.firefox.options import Options as FirefoxOptions


def pytest_addoption(parser):
    """Регистрируем опцию --browser: chrome, firefox или оба."""
    parser.addoption("--browser", default="both", choices=["chrome", "firefox", "both"])


def pytest_generate_tests(metafunc):
    """Параметризуем driver в зависимости от опции --browser.

    Это «ранняя» параметризация: срабатывает на этапе сбора тестов,
    поэтому метки [chrome]/[firefox] всегда совпадают с реальным браузером.
    """
    if "driver" in metafunc.fixturenames:
        browser = metafunc.config.getoption("--browser")
        if browser == "both":
            metafunc.parametrize("browser_name", ["chrome", "firefox"], indirect=True)
        else:
            metafunc.parametrize("browser_name", [browser], indirect=True)

@pytest.fixture
def browser_name(request):
    """Принимает значение из параметризации: 'chrome' или 'firefox'."""
    return request.param

@pytest.fixture
def driver(browser_name):
    if browser_name == "chrome":
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    else:
        options = FirefoxOptions()
        # если Firefox стоит в нестандартном месте — путь можно задать переменной
        firefox_path = os.environ.get("FIREFOX_BINARY")
        if firefox_path:
            options.binary_location = firefox_path
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()), options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def user():
    """Уникальный пользователь через API. Возвращает email и password."""
    data = generate_user_data()
    response = api_client.register_user(data["email"], data["password"], data["name"])
    assert response.status_code == 200, f"Регистрация через API не удалась: {response.text}"
    return data


@pytest.fixture
def logged_in_driver(driver, user):
    """Браузер с уже залогиненным пользователем."""
    from pages.login_page import LoginPage
    from pages.main_page import MainPage

    login_page = LoginPage(driver).open()
    login_page.fill_email(user["email"])
    login_page.fill_password(user["password"])
    login_page.click_login_button()
    # ждём, что залогинились: на главной появилась кнопка оформления заказа
    MainPage(driver).wait_visible(MainPage.ORDER_BUTTON)
    return driver
