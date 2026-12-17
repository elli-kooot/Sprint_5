from selenium.webdriver.common.by import By #импортирует класс для локаторов

class MainPage:
    LOGIN_MAIN_PAGE=(By.XPATH, "//button[text()='Войти в аккаунт']") # кнопка войти в аккаунт на главной странице
    BUTTON_ORDER=(By.XPATH, "//button[text()='Оформить заказ']") # кнопка оформить заказ на главной, появляется, когда пользователь авторизован

class SiteHeader:
    BUTTON_LOGIN_HEADER=(By.XPATH, "//*[@id='root']/div/header/nav/a/p") #кнопка войти в аккаунт в шапке страницы
    BUTTON_CONSTRUCTOR=(By.XPATH, "//p[contains(@class, 'AppHeader') and text()='Конструктор']") # кнопка Конструктор в шапке
    BUTTON_LOGO=(By.XPATH, "//*[@id='root']/div/header/nav/div/a")
    BUTTON_PERSONAL_PAGE = (By.XPATH, "//p[contains(@class, 'AppHeader_header__linkText') and text()='Личный Кабинет']") # кнопка личный кабинет

class LoginPage:
    FIELD_LOGIN_EMAIL=(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[1]/div/div/input") #поле ввода Email
    FIELD_LOGIN_PASSWORD=(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input") #поле ввода пароля
    BUTTON_LOGIN=(By.XPATH, "//input[@type='password']/following::button[contains(@class, 'button_button_type_primary') and normalize-space()='Войти'][1]") #кнопка Войти
    LINK_REGISTRATION=(By.XPATH, "//*[@id='root']/div/main/div/div/p[1]/a") #ссылка зарегестрироваться
    LOGIN_ERROR_MESSAGE=(By.XPATH, "//p[contains(@class, 'input__error')]") # сообщение об ошибке (совпадает с сообщением об ошибке при регистрации)
    FORGOT_PASSWORD=(By.XPATH, "//a[contains(@class, 'Auth_link') and text()='Восстановить пароль']") # ссылка восстановить пароль

class RegistrationForm:
    FIELD_REG_NAME=(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[1]/div/div/input") #поле ввода Имя
    FIELD_REG_EMAIL=(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input") #поле ввода Email
    FIELD_REG_PASSWORD=(By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[3]/div/div/input") #поле ввода пароля
    BUTTON_REGISTRATION=(By.XPATH, "//button[text()='Зарегистрироваться']") # кнопка зарегестрироваться
    REG_ERROR_MESSAGE=(By.XPATH, "//p[text()='Некорректный пароль']") # сообщение об ошибке
    LINK_LOGIN=(By.XPATH, "//a[contains(@class, 'Auth_link') and text()='Войти']") #ссылка войти под формой регистрации и на странице "забыли пароль"  #не знаю надо ли писать новый локатор, если он совпадает на обеих страницах

class ForgotPassword:
    FIELD_EMAIL=(By.XPATH, "//input[contains(@class, 'text')]") # поле ввода email на странице восставновления пароля

class PersonalPage:
    BUTTON_LOGOUT=(By.XPATH, "//button[text()='Выход']")
    BUTTON_SAVE=(By.XPATH, "//button[text()='Сохранить']")

class ConstructorPage:
    BUNS_PASSIV=(By.XPATH, "//div[contains(@class, 'tab_tab__') and contains(., 'Булки')]")
    BUNS_ACTIV=(By.XPATH, "//div[contains(@class, 'type_current') and contains(., 'Булки')]")
    SAUCES_PASSIV=(By.XPATH, "//div[contains(@class, 'tab_tab__') and contains(., 'Соусы')]")
    SAUCES_ACTIV=(By.XPATH, "//div[contains(@class, 'type_current') and contains(., 'Соусы')]")
    FILLING_PASSIV=(By.XPATH, "//div[contains(@class, 'tab_tab__') and contains(., 'Начинки')]")
    FILLING_ACTIV=(By.XPATH, "//div[contains(@class, 'type_current') and contains(., 'Начинки')]")
