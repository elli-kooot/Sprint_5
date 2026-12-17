from data import Data
from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# тестируем выход по кнопке Выход в личном кабинете
def test_logout_with_button_from_personal_page(driver):
    wait = WebDriverWait(driver, 10)
    driver.get(Data.BASE_URL)

    # сначала входим
    wait.until(EC.presence_of_element_located(MainPage.LOGIN_MAIN_PAGE)).click()
    wait.until(EC.presence_of_element_located(LoginPage.FIELD_LOGIN_EMAIL)).send_keys('elli_kotova_56_111@yandex.ru')
    wait.until(EC.presence_of_element_located(LoginPage.FIELD_LOGIN_PASSWORD)).send_keys("123456")
    
    # нажимаем кнопку войти
    wait.until(EC.element_to_be_clickable(LoginPage.BUTTON_LOGIN)).click()

    # ждем авторизацию
    wait.until(lambda d: '/login' not in d.current_url)

    # переходим в личный кабинет
    wait.until(EC.element_to_be_clickable(SiteHeader.BUTTON_PERSONAL_PAGE)).click()

    # нажимаем на кнопку Выход в личном кабинете
    wait.until(EC.element_to_be_clickable(PersonalPage.BUTTON_LOGOUT)).click()

    # проверяем результат
#    actual_url = Data.LOGIN_URL
#    assert driver.current_url == actual_url
    wait.until(lambda d: '/login' in d.current_url)
    assert driver.current_url == Data.LOGIN_URL