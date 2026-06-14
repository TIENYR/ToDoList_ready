import flet as ft
import settings

def show_login(page, on_success):
    login = ft.TextField(label="Логин", hint_text="Введите логин", width=300)
    password = ft.TextField(label="Пароль", hint_text="Введите пароль", password=True, width=300)
    error_text = ft.Text("", color=ft.colors.RED, size=15)
    success_text = ft.Text("", color=ft.colors.GREEN, size=15)

    def update_ui(msg, is_error):
        if is_error:
            error_text.value = msg
            success_text.value = ""
        else:
            success_text.value = msg
            error_text.value = ""
        page.update()

    def do_login(e):
        settings.do_login(login.value, password.value, on_success, update_ui)

    content = ft.Container(
        content=ft.Column(
            [
                ft.Text("Авторизация", size=35, weight=ft.FontWeight.BOLD),
                login, 
                password,
                ft.ElevatedButton("Войти", on_click=do_login),
                ft.Container(height=2),
                ft.Text(
                    spans=[
                        ft.TextSpan("Нет аккаунта? ", style=ft.TextStyle(color=ft.colors.WHITE)),
                        ft.TextSpan("Зарегистрируйся", style=ft.TextStyle(color=ft.colors.BLUE, weight=ft.FontWeight.BOLD),
                                   on_click=lambda _: page.go("/register")),
                    ],
                ),
                success_text, 
                error_text
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
        ),

        expand=True,
        alignment=ft.alignment.center,

        gradient=ft.LinearGradient(
            begin=ft.alignment.top_left, 
            end=ft.alignment.bottom_right,
            colors=["#1a1a1a", "#2b2b2b", "#333333"], 
            stops=[0.0, 0.5, 1.0],
        ),
    )
    page.views.append(ft.View("/login", [content]))