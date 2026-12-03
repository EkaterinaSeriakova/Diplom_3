from selenium.webdriver.common.by import By

# заголовок страницы ленты — по нему проверяем, что переход состоялся
FEED_TITLE = (By.XPATH, '//h1[contains(text(), "Лента заказов")]')

# В реальной разметке «за все время» — без «ё», а число может стоять
# до или после подписи, поэтому берём оба соседних <p>
TOTAL_ORDERS_LABEL = (By.XPATH, '//p[contains(text(), "Выполнено за все время")]')
TODAY_ORDERS_LABEL = (By.XPATH, '//p[contains(text(), "Выполнено за сегодня")]')
IN_PROGRESS_LIST = (
    By.XPATH, '//p[contains(text(), "В работе")]/following-sibling::ul//li')
