
Проект "Автотесты для сервиса Stellar Burgers".

Включает:
    файл с URL:
        data.py

    файл с локаторами:
        locators.py

    файл с фикстурами:
        contest.py

    файлы с тестами:
    test_1_registration.py:
        test_registration_successfully - позитивный тест регистрации
        test_registration__error_message - негативный тест регистрации

    test_2_login.py:
        test_login_from_main_page_successfully - тестируем вход в личный кабинет с главной страницы
        test_login_with_button_in_header_successfully - тестируем вход в личный кабинет через кнопку Личный кабинет в шапке
        test_login_with_button_in_registration_form_successfully - тестируем вход в личный кабинет через кнопку войти под формой регистрации
        test_login_with_link_forgot_password_successfully - тестируем вход в личный кабинет через кнопку забыли пароль
        test_login_from_main_page_error_message - негативный тест на вход в личный кабинет

    test_3_navigator.py:
        test_personal_account_authorized_user_switch_over - тестируем переход в личный кабинет в шапке для авторизованного пользователя
        test_personal_account_not_authorized_user_switch_over - тестируем переход в личный кабинет в шапке для неавторизованного пользователя
        test_from_personal_account_to_constructor_cross_butten_constructor_switch_over - тестируем переход из личный кабинета в конструктор через кнопку в шапке
        test_from_personal_account_to_constructor_cross_butten_logo_switch_over - тестируем переход из личного кабинета в конструктор через логотип в шапке

    test_4_logout.py:
        test_logout_with_button_from_personal_page - тестируем выход по кнопке Выход в личном кабинете

    test_5_constructor.py:
        test_go_to_buns_from_sauces - тестируем переход к разделу "Булки"
        test_go_to_sauces_from_buns - тестируем переход к разделу "Соусы"
        test_go_to_filling_from_buns - тестируем переход к разделу "Начинки"