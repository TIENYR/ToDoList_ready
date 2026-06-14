import flet as ft
import login
import register
import account
import session
import db

CURRENT_USER_ID = None

def main(page: ft.Page):
    global CURRENT_USER_ID
    page.window_resizable = False
    page.window_width = 1200
    page.window_height = 600
    page.window_center()
    page.padding = 0

    def route_change(e):
        page.views.clear()

        if page.route == "/login":
            login.show_login(page, lambda uid: set_user(uid))
        
        elif page.route == "/register":
            register.show_register(page)
        
        elif page.route == "/account":
            account.show_account(page, CURRENT_USER_ID)

        page.update()
    
    def set_user(uid):
        global CURRENT_USER_ID
        CURRENT_USER_ID = uid
        session.save_session(uid)
        page.go("/account")

    def view_pop(e):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    def check_existing_session():
        global CURRENT_USER_ID
        user_id = session.load_session()
        if user_id:
            user = db.get_user_by_id(user_id)
            if user:
                CURRENT_USER_ID = user_id
                page.go("/account")
                return True
            else:
                session.clear_session()
        return False
    
    page.on_route_change = route_change
    page.on_view_pop = view_pop
    
    if not check_existing_session():
        page.go("/login")

ft.app(target=main)