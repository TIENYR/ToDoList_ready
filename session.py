import os
import json

SESSION_FILE = "session.json"

def save_session(user_id):
    """Сохраняет ID пользователя в файл"""
    with open(SESSION_FILE, "w") as f:
        json.dump({"user_id": user_id}, f)

def load_session():
    """Загружает ID пользователя из файла, если он есть"""
    if os.path.exists(SESSION_FILE):
        try:
            with open(SESSION_FILE, "r") as f:
                data = json.load(f)
                return data.get("user_id")
        except:
            return None
    return None

def clear_session():
    """Удаляет файл сессии (при выходе)"""
    if os.path.exists(SESSION_FILE):
        os.remove(SESSION_FILE)