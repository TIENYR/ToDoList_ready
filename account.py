import flet as ft
import db
import session

def logout(page):
    session.clear_session()
    page.go("/login")

def close_dlg(dlg, page):
    dlg.open = False
    page.update()


def show_add_task_dialog(page, user_id, load_tasks_callback):
    task_field = ft.TextField(label="Новая задача", hint_text="Что нужно сделать?", width=300)
    
    tag_dropdown = ft.Dropdown(
        label="Тэг",
        value="Обычная",
        options=[
            ft.dropdown.Option("Обычная"),
            ft.dropdown.Option("Важная"),
            ft.dropdown.Option("Срочная"),
            ft.dropdown.Option("Идея"),
        ],
        width=200,
    )
    
    def save_task(e):
        if task_field.value:
            db.add_task(user_id, task_field.value, tag_dropdown.value)
            dlg.open = False
            page.update()
            load_tasks_callback()
        else:
            task_field.error_text = "Введите задачу!"
            page.update()
    
    dlg = ft.AlertDialog(
        title=ft.Text("Добавить задачу", size=20, weight=ft.FontWeight.BOLD),
        content=ft.Column([task_field, tag_dropdown], spacing=10),
        actions=[
            ft.TextButton("Отмена", on_click=lambda _: close_dlg(dlg, page)),
            ft.TextButton("Сохранить", on_click=save_task),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )
    page.dialog = dlg
    dlg.open = True
    page.update()

def show_account(page, user_id):
    user_data = db.get_user_by_id(user_id)
    if not user_data:
        page.go("/login")
        return

    user_login = user_data[1]
    user_password = user_data[2]

    show_password = False
    password_display = ft.Text("Password: ******", size=15, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE)

    def toggle_password(e):
        nonlocal show_password
        show_password = not show_password
        if show_password:
            password_display.value = f"Password: {user_password}"
        else:
            password_display.value = "Password: ******"
        page.update()

    tasks_list = ft.Column(spacing=10, expand=True, scroll=ft.ScrollMode.AUTO)

    def toggle_task(task_id, done):
        db.update_task_done(task_id, 1 if done else 0)
        load_tasks()

    def delete_task(task_id):
        db.delete_task(task_id)
        load_tasks()

    def load_tasks():
        tasks_list.controls.clear()
        tasks = db.get_tasks(user_id)
        
        if not tasks:
            tasks_list.controls.append(
                ft.Text("Нет задач. Нажмите +", color=ft.colors.GREY_400, size=14)
            )
            page.update()
            return
        
        for task_id, task_text, done, tag in tasks:
            tag_color = {
                "Обычная": ft.colors.GREY_400,
                "Важная": ft.colors.ORANGE_400,
                "Срочная": ft.colors.RED_400,
                "Идея": ft.colors.GREEN_400,
            }.get(tag, ft.colors.GREY_400)
            
            task_row = ft.Row(
                [
                    ft.Checkbox(
                        value=bool(done),
                        on_change=lambda e, tid=task_id: toggle_task(tid, e.control.value)
                    ),
                    ft.Text(task_text, size=16, color=ft.colors.WHITE, expand=True),
                    ft.Text(tag, size=14, color=tag_color, weight=ft.FontWeight.BOLD),
                    ft.IconButton(
                        icon=ft.icons.DELETE,
                        icon_color=ft.colors.RED_400,
                        on_click=lambda e, tid=task_id: delete_task(tid)
                    ),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            )
            tasks_list.controls.append(task_row)
        
        page.update()


    # --- КАРТОЧКА АККАУНТА ---
    account_card = ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(ft.icons.ACCOUNT_CIRCLE, size=100, color=ft.colors.WHITE),
                        ft.Column(
                            [
                                ft.Text(f"Login: {user_login}", size=15, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE),
                                password_display,
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        ft.TextButton("Показать пароль", on_click=toggle_password, style=ft.ButtonStyle(color=ft.colors.BLUE)),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                ft.Divider(color=ft.colors.GREY_700, thickness=2),
                ft.Text("Настройки аккаунта", size=20, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE),
                ft.ElevatedButton(
                    "Выйти", 
                    on_click=lambda _: logout(page), 
                    bgcolor=ft.colors.RED_700, 
                    color=ft.colors.WHITE, 
                    width=200
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
        ),
        width=560,
        expand=True,
        border_radius=10,
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_left, 
            end=ft.alignment.bottom_right,
            colors=["#1a1a1a", "#2b2b2b", "#333333"], 
            stops=[0.0, 0.5, 1.0],
        ),
    )

    # --- КАРТОЧКА ЗАДАЧ ---
    tasks_card = ft.Container(
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Text("Задачи", size=24, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE),
                        ft.IconButton(
                            icon=ft.icons.ADD_CIRCLE,
                            icon_size=30,
                            icon_color=ft.colors.WHITE,
                            tooltip="Добавить задачу",
                            on_click=lambda _: show_add_task_dialog(page, user_id, load_tasks)
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(color=ft.colors.GREY_700, thickness=1),
                tasks_list,
            ],
            spacing=15,
            expand=True,
        ),
        width=560,
        expand=True,
        border_radius=10,
        padding=20,
        gradient=ft.LinearGradient(
            begin=ft.alignment.top_right, 
            end=ft.alignment.bottom_left,
            colors=["#1a1a1a", "#2b2b2b", "#333333"], 
            stops=[0.0, 0.5, 1.0],
        ),
    )

    # --- ВЕРХНЯЯ ПАНЕЛЬ ---
    upper_bar = ft.Container(
        content=ft.Row(
                    [
                        ft.Text("ToDo List", size=25, weight=ft.FontWeight.W_800, color=ft.colors.WHITE)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),   
        height=39,
        border_radius=7,
    )

    main_row = ft.Container(
        content=ft.Row([account_card, tasks_card], alignment=ft.MainAxisAlignment.CENTER),
        expand=True,
    )
    
    full_screen = ft.Container(
        content=ft.Column([upper_bar, main_row]),
        expand=True,
          gradient=ft.LinearGradient(
            begin=ft.alignment.top_left, 
            end=ft.alignment.bottom_right,
            colors=["#1a1a1a", "#2b2b2b", "#333333"], 
            stops=[0.0, 0.5, 1.0],
        ),
    )
    
    load_tasks()
    
    page.views.append(ft.View("/account", [full_screen]))
    page.update()