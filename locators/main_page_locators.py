from selenium.webdriver.common.by import By

CONSTRUCTOR_TITLE = (By.XPATH, '//h1[contains(text(), "Соберите бургер")]')

# Карточка булки — кликаем по всей ссылке, а не по тексту внутри:
# клик по <p> иногда перехватывается соседними элементами
BUN_CARD = (
    By.XPATH, '//a[.//p[contains(text(), "Краторная булка N-200i")]]')
# цена булки — чтобы отличить её от счётчика при поиске цифр в карточке
BUN_PRICE = "1255"

INGREDIENT_MODAL_TITLE = (
    By.XPATH, '//h2[contains(text(), "Детали ингредиента")]')
MODAL_CLOSE_BUTTON = (
    By.XPATH, '//button[contains(@class, "Modal_modal__close")]')

# слот конструктора: тег заранее не знаем, ищем любой элемент с текстом
CONSTRUCTOR_BUN_SLOT = (
    By.XPATH, '//*[contains(text(), "Перетяните булочку сюда")]')

ORDER_BUTTON = (By.XPATH, '//button[contains(text(), "Оформить заказ")]')
PERSONAL_ACCOUNT_BUTTON = (By.XPATH, '//p[contains(text(), "Личный")]')

# модалка заказа всегда в DOM (с заглушкой 9999) — ограничиваем поиск ею
ORDER_MODAL_XPATH = (
    '//section[contains(@class, "Modal")]'
    '[.//p[contains(text(), "идентификатор заказа")]]')
ORDER_NUMBER_IN_MODAL = (
    By.XPATH,
    ORDER_MODAL_XPATH + '//*[contains(@class, "text_type_digits-large")]')
ORDER_MODAL_CLOSE = (
    By.XPATH,
    ORDER_MODAL_XPATH + '//button[contains(@class, "Modal_modal__close")]')
