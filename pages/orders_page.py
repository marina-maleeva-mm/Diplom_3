import allure

from locators.orders_page_locators import OrdersPageLocators
from pages.base_page import BasePage
from urls import Urls
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time


class OrdersPage(BasePage):
    @allure.step("Открыть страницу Лента заказов")
    def open_orders_page(self):
        self.open_url(Urls.ORDERS_PAGE)

    @allure.step("Проверить, что страница Лента заказов открыта")
    def is_orders_page_opened(self):
        return self.find_visible_element(OrdersPageLocators.ORDERS_HEADER).is_displayed()

    @allure.step("Получить значение счётчика Выполнено за всё время")
    def get_total_orders_counter(self):
        return int(self.get_text_from_element(OrdersPageLocators.TOTAL_ORDERS_COUNTER))

    @allure.step("Получить значение счётчика Выполнено за сегодня")
    def get_today_orders_counter(self):
        return int(self.get_text_from_element(OrdersPageLocators.TODAY_ORDERS_COUNTER))

    @allure.step("Получить список заказов в работе")
    def get_orders_in_work(self):
        elements = self.driver.find_elements(*OrdersPageLocators.ORDERS_IN_WORK)
        return [element.text.lstrip("0") for element in elements]

    @allure.step("Проверить, что номер заказа есть в разделе В работе")
    def is_order_number_in_work(self, order_number):
        time.sleep(15)
        return order_number in self.get_orders_in_work()
    
