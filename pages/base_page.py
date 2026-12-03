import allure
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# На сайте добавление ингредиента сделано через "родной" HTML5 drag&drop.
# Обычный ActionChains.drag_and_drop в Selenium такие события не генерирует,
# поэтому мы имитируем их через JavaScript — это стандартный рабочий приём.
DRAG_AND_DROP_JS = """
function simulateHTML5DragAndDrop(sourceNode, targetNode) {
    var dataTransfer = new DataTransfer();
    var dragStartEvent = new DragEvent('dragstart', {dataTransfer: dataTransfer, bubbles: true, cancelable: true});
    sourceNode.dispatchEvent(dragStartEvent);
    var dragOverEvent = new DragEvent('dragover', {dataTransfer: dataTransfer, bubbles: true, cancelable: true});
    targetNode.dispatchEvent(dragOverEvent);
    var dropEvent = new DragEvent('drop', {dataTransfer: dataTransfer, bubbles: true, cancelable: true});
    targetNode.dispatchEvent(dropEvent);
    var dragEndEvent = new DragEvent('dragend', {dataTransfer: dataTransfer, bubbles: true, cancelable: true});
    sourceNode.dispatchEvent(dragEndEvent);
}
return simulateHTML5DragAndDrop(arguments[0], arguments[1]);
"""


class BasePage:
    # Тексты из реальной разметки: «Лента Заказов» — с большой буквы,
    # поэтому ищем по короткому фрагменту без учёта регистра хвоста
    CONSTRUCTOR_TAB = (By.XPATH, '//p[contains(text(), "Конструктор")]')
    ORDER_FEED_TAB = (By.XPATH, '//p[contains(text(), "Лента")]')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Подождать видимость элемента")
    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Подождать наличие элемента в DOM")
    def wait_present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Кликнуть по элементу")
    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            # элемент перекрыт — кликаем через JS как запасной план
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        return self.wait_visible(locator).text

    @allure.step("Найти все элементы по локатору")
    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Кликнуть по вкладке «Конструктор»")
    def click_constructor_tab(self):
        self.click(self.CONSTRUCTOR_TAB)

    @allure.step("Кликнуть по вкладке «Лента заказов»")
    def click_order_feed_tab(self):
        self.click(self.ORDER_FEED_TAB)

    @allure.step("Перетащить ингредиент в конструктор (HTML5 drag&drop через JS)")
    def html5_drag_and_drop(self, source_element, target_element):
        self.driver.execute_script(
            DRAG_AND_DROP_JS, source_element, target_element)
