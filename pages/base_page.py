import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://qa-scooter.praktikum-services.ru/"

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(self.base_url)

    @allure.step("Найти элемент {locator}")
    def find_element(self, locator):
        return WebDriverWait(self.driver, 3).until(
            expected_conditions.presence_of_element_located(locator)
        )

    @allure.step("Кликнуть на элемент {locator}")
    def click_element(self, locator):
        self.find_element(locator).click()

    @allure.step("Ввести текст '{text}' в элемент {locator}")
    def input_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Дождаться видимости элемента {locator}")
    def wait_for_element_visible(self, locator):
        return WebDriverWait(self.driver).until(
            expected_conditions.visibility_of_element_located(locator)
        )

    @allure.step("Дождаться кликабельности элемента {locator}")
    def wait_for_element_clickable(self, locator):
        return WebDriverWait(self.driver).until(
            expected_conditions.element_to_be_clickable(locator)
        )

    @allure.step("Получить текст элемента {locator}")
    def get_text(self, locator):
        return self.find_element(locator).text
