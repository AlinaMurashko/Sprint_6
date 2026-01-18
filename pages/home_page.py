import allure
from locators.home_page_locators import HomePageLocators
from pages.base_page import BasePage

class HomePage(BasePage):
    @allure.step("Нажать на кнопку 'Заказать' вверху страницы")
    def click_order_button_top(self):
        self.click_element(HomePageLocators.ORDER_BUTTON_TOP)

    @allure.step("Нажать на кнопку 'Заказать' внизу страницы")
    def click_order_button_bottom(self):
        self.click_element(HomePageLocators.ORDER_BUTTON_BOTTOM)

    @allure.step("Кликнуть на логотип Самоката")
    def click_scooter_logo(self):
        self.click_element(HomePageLocators.SCOOTER_LOGO)

    @allure.step("Кликнуть на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(HomePageLocators.YANDEX_LOGO)
