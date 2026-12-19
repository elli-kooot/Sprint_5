from data import Data
from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestLogin:
    # тестируем вход в личный кабинет с главной страницы
    def test_login_from_main_page_successfully(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(Data.BASE_URL)

        # ждем когда кнопка "Войти в аккаунт" будет кликабельна и нажимаем
        wait.until(EC.visibility_of_element_located(MainPage.LOGIN_MAIN_PAGE)).click()

        # находим поля Email, Пароль и вводим корректные данные
        driver.find_element(*LoginPage.FIELD_LOGIN_EMAIL).send_keys('elli_kotova_56_111@yandex.ru')
        driver.find_element(*LoginPage.FIELD_LOGIN_PASSWORD).send_keys("123456")

        # находим и нажимаем кнопку "Войти"
        wait.until(EC.visibility_of_element_located(LoginPage.BUTTON_LOGIN)).click()

        # ждем что появилась кнопка "Оформить заказ"
        assert wait.until(EC.visibility_of_element_located(MainPage.BUTTON_ORDER))



    # тестируем вход в личный кабинет через кнопку Личный кабинет в шапке
    def test_login_with_button_in_header_successfully(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(Data.BASE_URL)

        # ждем когда кнопка "Личный кабинет" будет кликабельна и нажимаем
        wait.until(EC.visibility_of_element_located(SiteHeader.BUTTON_LOGIN_HEADER)).click()

        # находим поля Email, Пароль и вводим корректные данные
        driver.find_element(*LoginPage.FIELD_LOGIN_EMAIL).send_keys('elli_kotova_56_111@yandex.ru')
        driver.find_element(*LoginPage.FIELD_LOGIN_PASSWORD).send_keys("123456")

        # находим и нажимаем кнопку "Войти"
        wait.until(EC.visibility_of_element_located(LoginPage.BUTTON_LOGIN)).click()

        # ждем что появилась кнопка "Оформить заказ"
        assert wait.until(EC.visibility_of_element_located(MainPage.BUTTON_ORDER))



    # тестируем вход в личный кабинет через кнопку войти под формой регистрации
    def test_login_with_button_in_registration_form_successfully(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(Data.REGISTRATION_URL)

        # ждем когда кнопка "Войти в аккаунт" будет кликабельна и нажимаем
        wait.until(EC.visibility_of_element_located(RegistrationForm.LINK_LOGIN)).click()

        # находим поля Email, Пароль и вводим корректные данные
        driver.find_element(*LoginPage.FIELD_LOGIN_EMAIL).send_keys('elli_kotova_56_111@yandex.ru')
        driver.find_element(*LoginPage.FIELD_LOGIN_PASSWORD).send_keys("123456")

        # находим и нажимаем кнопку "Войти"
        wait.until(EC.visibility_of_element_located(LoginPage.BUTTON_LOGIN)).click()

        # ждем что появилась кнопка "Оформить заказ"
        assert wait.until(EC.visibility_of_element_located(MainPage.BUTTON_ORDER))



    # тестируем вход в личный кабинет через кнопку забыли пароль
    def test_login_with_link_forgot_password_successfully(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(Data.LOGIN_URL)

        # ждем когда кнопка "Восстановить пароль" будет кликабельна и нажимаем
        wait.until(EC.visibility_of_element_located(LoginPage.FORGOT_PASSWORD)).click() #не знаю надо ли писать новый локатор, если он совпадает на обеих страницах

        # проверяем, что появилось окно ввода email
        assert wait.until(EC.visibility_of_element_located(ForgotPassword.FIELD_EMAIL))



    # негативный тест на вход в личный кабинет
    def test_login_from_main_page_error_message(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(Data.BASE_URL)

        # ждем когда кнопка "Войти в аккаунт" будет кликабельна и нажимаем
        wait.until(EC.visibility_of_element_located(MainPage.LOGIN_MAIN_PAGE)).click()

        # находим поля Email, Пароль и вводим корректные данные
        driver.find_element(*LoginPage.FIELD_LOGIN_EMAIL).send_keys('elli_kotova_56_111@yandex.ru')
        driver.find_element(*LoginPage.FIELD_LOGIN_PASSWORD).send_keys("123")

        # находим и нажимаем кнопку "Войти"
        wait.until(EC.visibility_of_element_located(LoginPage.BUTTON_LOGIN)).click()

        # проверяем, что появилось сообщение об ошибке
        assert wait.until(EC.visibility_of_element_located(LoginPage.LOGIN_ERROR_MESSAGE))
