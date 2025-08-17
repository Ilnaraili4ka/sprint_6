from tests.conftest import *
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
import pytest
import data



class TestScooterOrder:
    @allure.title("Проверка позитивного сценария заказа самоката")
    @pytest.mark.parametrize("test_data", data.DataScooterOrder.test_cases)
    def test_scooter_order(self, driver, test_data):

        order_page= OrderPage(driver)

        # 1. Клик по кнопке
        getattr(order_page, f"start_order_from_{test_data['entry_method']}")()

        # 2. Заполнение формы и клик Далее
        order_page.fill_data (
            name=test_data ["name"],
            surname=test_data["surname"],
            address=test_data["address"],
            metro=test_data["metro"],
            phone=test_data["phone"])
        order_page.click_button_further()

        # 3. Заполнение формы Про аренду и клик Заказать
        order_page.input_date(date=test_data["date"])
        getattr(order_page, f"input_orger_{test_data['period_locator']}")()
        order_page.click_button_order()

        # 4. Проверка подтверждения заказа
        assert order_page.is_order_confirmed(), "Нет подтверждения заказа"
        order_page.click_button_yes()

        assert order_page.order_has_been_placed(), "Нет баннера об успешном оформлении"
        order_page.click_button_status()

    @allure.title("Проверка перехода на главную")
    def test_of_going_to_main_page(self, driver):
        home_page = HomePageScooter(driver)
        home_page.click_scooter_logo()
        assert home_page.is_main_page(), "Не вернулись на главную"

    @allure.title("Проверка перехода в Дзен")
    def test_of_going_to_dzen_page(self, driver):
        home_page = HomePageScooter(driver)
        home_page.check_yandex_redirect()
        assert home_page.is_dzen_page(), "Текущая страница не Дзен"