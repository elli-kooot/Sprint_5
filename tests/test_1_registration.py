from data import Data
from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import random

class TestRegistration:
    # позитивный тест регистрации
    def test_registration_successfully(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(Data.BASE_URL)
        
        #Ждем когда появится кнопка "Войти в аккаунт" и нажимаем
        wait.until(EC.visibility_of_element_located(MainPage.LOGIN_MAIN_PAGE)).click()
        
        #Ждем когда появится кнопка "Зарегистрироваться" и нажимаем
        wait.until(EC.visibility_of_element_located(LoginPage.LINK_REGISTRATION)).click()

        #Формируем рандомный email
        random_email = f"elli_kotova_56_{random.randint(1000, 9999)}@yandex.ru"

        #Находим поля Имя, Email, Пароль и вводим корректные данные
        wait.until(EC.visibility_of_element_located(RegistrationForm.FIELD_REG_NAME)).send_keys("Элли")
        driver.find_element(*RegistrationForm.FIELD_REG_EMAIL).send_keys(random_email)
        driver.find_element(*RegistrationForm.FIELD_REG_PASSWORD).send_keys("123456")

        #Находим и нажимаем кнопку "Зарегистрироваться"
        wait.until(EC.visibility_of_element_located(RegistrationForm.BUTTON_REGISTRATION)).click()

        #Проверяем, что появилась форма входа в аккаунт
        assert wait.until(EC.url_contains("/login"))



    # негативный тест регистрации
    def test_registration__error_message(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(Data.BASE_URL)

        #Ждем когда появится кнопка "Войти в аккаунт" и нажимаем
        wait.until(EC.visibility_of_element_located(MainPage.LOGIN_MAIN_PAGE)).click()
            
        #Ждем когда появится кнопка "Зарегистрироваться" и нажимаем
        wait.until(EC.visibility_of_element_located(LoginPage.LINK_REGISTRATION)).click()
        
        #Формируем рандомный email
        random_email = f"elli_kotova_56_{random.randint(1000, 9999)}@yandex.ru"
        
        #Находим поля Имя, Email, Пароль и вводим корректные Имя и email, но некорректный пароль
        wait.until(EC.visibility_of_element_located(RegistrationForm.FIELD_REG_NAME)).send_keys("Элли")
        driver.find_element(*RegistrationForm.FIELD_REG_EMAIL).send_keys(random_email)
        driver.find_element(*RegistrationForm.FIELD_REG_PASSWORD).send_keys("123")
        
        #Находим и нажимаем кнопку "Зарегистрироваться"
        wait.until(EC.visibility_of_element_located(RegistrationForm.BUTTON_REGISTRATION)).click()
        
        #Проверяем, что появилось сообщение об ошибке
        assert wait.until(EC.visibility_of_element_located(RegistrationForm.REG_ERROR_MESSAGE))