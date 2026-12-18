from data import Data
from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestNavigator:
    # тестируем переход в личный кабинет в шапке для авторизованного пользователя
    def test_personal_account_authorized_user_switch_over(self, driver):
        wait = WebDriverWait(driver, 30)
        driver.get(Data.BASE_URL)

        # сначала входим
        wait.until(EC.element_to_be_clickable(MainPage.LOGIN_MAIN_PAGE)).click()
        driver.find_element(*LoginPage.FIELD_LOGIN_EMAIL).send_keys('elli_kotova_56_111@yandex.ru')
        driver.find_element(*LoginPage.FIELD_LOGIN_PASSWORD).send_keys("123456")
        wait.until(EC.element_to_be_clickable(LoginPage.BUTTON_LOGIN)).click()
        
        # кликаем на кнопку Личный кабинет в шапке
        wait.until(EC.element_to_be_clickable(SiteHeader.BUTTON_PERSONAL_PAGE)).click()

        # Проверяем наличие кнопки Выход
        assert wait.until(EC.visibility_of_element_located(PersonalPage.BUTTON_LOGOUT))


    # тестируем переход в личный кабинет в шапке для неавторизованного пользователя
    def test_personal_account_not_authorized_user_switch_over(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(Data.BASE_URL)

        # кликаем на кнопку Личный кабинет в шапке
        wait.until(EC.visibility_of_element_located(SiteHeader.BUTTON_LOGIN_HEADER)).click()

        #проверяем что открылась страница авторизации
        assert driver.current_url == Data.LOGIN_URL



    # тестируем переход из личный кабинета в конструктор через кнопку в шапке
    def test_from_personal_account_to_constructor_cross_butten_constructor_switch_over(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(Data.BASE_URL)

        # сначала входим
        wait.until(EC.visibility_of_element_located(MainPage.LOGIN_MAIN_PAGE)).click()
        driver.find_element(*LoginPage.FIELD_LOGIN_EMAIL).send_keys('elli_kotova_56_111@yandex.ru')
        driver.find_element(*LoginPage.FIELD_LOGIN_PASSWORD).send_keys("123456")
        wait.until(EC.visibility_of_element_located(LoginPage.BUTTON_LOGIN)).click()

        # переходим в личный кабинет
        wait.until(EC.visibility_of_element_located(SiteHeader.BUTTON_PERSONAL_PAGE)).click()

        # кликаем на кнопку Конструктор в шапке
        wait.until(EC.visibility_of_element_located(SiteHeader.BUTTON_CONSTRUCTOR)).click()

        # ждем что появилась кнопка "Оформить заказ"
        assert wait.until(EC.visibility_of_element_located(MainPage.BUTTON_ORDER))



        # тестируем переход из личного кабинета в конструктор через логотип в шапке
    def test_from_personal_account_to_constructor_cross_butten_logo_switch_over(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(Data.BASE_URL)

        # сначала входим
        wait.until(EC.visibility_of_element_located(MainPage.LOGIN_MAIN_PAGE)).click()
        driver.find_element(*LoginPage.FIELD_LOGIN_EMAIL).send_keys('elli_kotova_56_111@yandex.ru')
        driver.find_element(*LoginPage.FIELD_LOGIN_PASSWORD).send_keys("123456")
        wait.until(EC.visibility_of_element_located(LoginPage.BUTTON_LOGIN)).click()

        # переходим в личный кабинет
        wait.until(EC.visibility_of_element_located(SiteHeader.BUTTON_PERSONAL_PAGE)).click()

        # кликаем на кнопку с Логотипом в шапке
        wait.until(EC.visibility_of_element_located(SiteHeader.BUTTON_LOGO)).click()

        # ждем что появилась кнопка "Оформить заказ"
        assert wait.until(EC.visibility_of_element_located(MainPage.BUTTON_ORDER))