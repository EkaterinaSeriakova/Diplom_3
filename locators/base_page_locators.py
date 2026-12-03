from selenium.webdriver.common.by import By

# Тексты из реальной разметки: «Лента Заказов» — с большой буквы,
# поэтому ищем по короткому фрагменту без учёта регистра хвоста
CONSTRUCTOR_TAB = (By.XPATH, '//p[contains(text(), "Конструктор")]')
ORDER_FEED_TAB = (By.XPATH, '//p[contains(text(), "Лента")]')
