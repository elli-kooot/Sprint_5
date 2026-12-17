from data import Data
from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



# тестируем переход к разделу "Булки"
def test_go_to_buns_from_sauces(driver):
    wait = WebDriverWait(driver, 10)
    driver.get(Data.BASE_URL)

    # ждем когда кнопка "Войти в аккаунт" будет кликабельна и нажимаем
    wait.until(EC.element_to_be_clickable(MainPage.LOGIN_MAIN_PAGE)).click()

    # находим поля Email, Пароль и вводим корректные данные
    driver.find_element(*LoginPage.FIELD_LOGIN_EMAIL).send_keys('elli_kotova_56_111@yandex.ru')
    driver.find_element(*LoginPage.FIELD_LOGIN_PASSWORD).send_keys("123456")

    # находим и нажимаем кнопку "Войти"
    wait.until(EC.element_to_be_clickable(LoginPage.BUTTON_LOGIN)).click()

    # переходим на вкладку "Соусы"
    wait.until(EC.element_to_be_clickable(ConstructorPage.SAUCES_PASSIV)).click()

    # переходим на вкладку "Булки"
    wait.until(EC.element_to_be_clickable(ConstructorPage.BUNS_PASSIV)).click()

    # проверяем, что вкладка "Булки" активна
    buns_activ = wait.until(EC.visibility_of_element_located(ConstructorPage.BUNS_ACTIV))
    assert buns_activ.is_displayed()



# тестируем переход к разделу "Соусы"
def test_go_to_sauces_from_buns(driver):
    wait = WebDriverWait(driver, 10)
    driver.get(Data.BASE_URL)

    # ждем когда кнопка "Войти в аккаунт" будет кликабельна и нажимаем
    wait.until(EC.element_to_be_clickable(MainPage.LOGIN_MAIN_PAGE)).click()

    # находим поля Email, Пароль и вводим корректные данные
    driver.find_element(*LoginPage.FIELD_LOGIN_EMAIL).send_keys('elli_kotova_56_111@yandex.ru')
    driver.find_element(*LoginPage.FIELD_LOGIN_PASSWORD).send_keys("123456")

    # находим и нажимаем кнопку "Войти"
    wait.until(EC.element_to_be_clickable(LoginPage.BUTTON_LOGIN)).click()

    # переходим на вкладку "Соусы"
    wait.until(EC.element_to_be_clickable(ConstructorPage.SAUCES_PASSIV)).click()

    # проверяем, что вкладка "Соусы" активна
    sauces_activ = wait.until(EC.visibility_of_element_located(ConstructorPage.SAUCES_ACTIV))
    assert sauces_activ.is_displayed()




# тестируем переход к разделу "Начинки"
def test_go_to_filling_from_buns(driver):
    wait = WebDriverWait(driver, 10)
    driver.get(Data.BASE_URL)

    # ждем когда кнопка "Войти в аккаунт" будет кликабельна и нажимаем
    wait.until(EC.element_to_be_clickable(MainPage.LOGIN_MAIN_PAGE)).click()

    # находим поля Email, Пароль и вводим корректные данные
    driver.find_element(*LoginPage.FIELD_LOGIN_EMAIL).send_keys('elli_kotova_56_111@yandex.ru')
    driver.find_element(*LoginPage.FIELD_LOGIN_PASSWORD).send_keys("123456")

    # находим и нажимаем кнопку "Войти"
    wait.until(EC.element_to_be_clickable(LoginPage.BUTTON_LOGIN)).click()

    # переходим на вкладку "Начинки"
    wait.until(EC.element_to_be_clickable(ConstructorPage.FILLING_PASSIV)).click()

    # проверяем, что вкладка "Начинки" активна
    filling_activ = wait.until(EC.visibility_of_element_located(ConstructorPage.FILLING_ACTIV))
    assert filling_activ.is_displayed()




