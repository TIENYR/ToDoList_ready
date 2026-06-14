import flet as ft
import settings

def show_register(page):
    login = ft.TextField(label="Логин", hint_text="Придумайте логин (мин. 6 символов)", width=325)
    password = ft.TextField(label="Пароль", hint_text="Придумайте пароль (мин. 6 символов)", password=True, width=325)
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

    def do_register(e):
        settings.do_register(
            login=login.value,
            password=password.value,
            on_success=lambda: page.go("/login"),
            update_ui=update_ui
        )

    register_screen = ft.Container(
        content=ft.Column(
            [
                ft.Text("Регистрация", size=35, weight=ft.FontWeight.BOLD),
                login, password,
                ft.ElevatedButton("Создать аккаунт", on_click=do_register),
                ft.ElevatedButton("Назад", on_click=lambda _: page.go("/login")),
                success_text, error_text
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
        ),
        expand=True,
        alignment=ft.alignment.center,
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_left, end=ft.alignment.bottom_right,
            colors=["#1a1a1a", "#2b2b2b", "#333333"], stops=[0.0, 0.5, 1.0],
        ),
    )
    
    page.views.append(ft.View("/register", [register_screen]))