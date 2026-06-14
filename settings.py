import db
import time

# Логика входа
def do_login(login, password, on_success, update_ui):
    user = db.check_user(login, password)
    if user:
        update_ui("✅ Успешный вход", is_error=False)
        time.sleep(1)
        on_success(user[0])
    else:
        update_ui("❌ Аккаунт не найден", is_error=True)

# Логика регистрации
def do_register(login, password, on_success, update_ui):
    if len(login) == 0:
        update_ui("⚠️ Строка логина пуста!", is_error=True)
        return False
    if len(password) == 0:
        update_ui("⚠️ Строка пароля пуста!", is_error=True)
        return False
    if len(login) < 6:
        update_ui("⚠️ Логин должен быть не менее 6 символов!", is_error=True)
        return False
    if len(password) < 6:
        update_ui("⚠️ Пароль должен быть не менее 6 символов!", is_error=True)
        return False
    if db.check_login_exists(login):
        update_ui("⚠️ Пользователь с таким логином уже существует!", is_error=True)
        return False
    
    
    update_ui("✅ Успешная регистрация!", is_error=False)
    db.new_user(login, password)
    time.sleep(1)
    on_success()
    return True





