import sqlite3

Connection = sqlite3.connect("Data.db")
cursor = Connection.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS users
    (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL            
    );""")

cursor.execute("""CREATE TABLE IF NOT EXISTS tasks
    (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    task TEXT NOT NULL,
    done INTEGER DEFAULT 0,
    tag TEXT DEFAULT 'Обычная',           
    FOREIGN KEY (user_id) REFERENCES users(id)
    );""")

Connection.commit()
Connection.close()

def new_user(login, password): 
    Connection = sqlite3.connect("Data.db")
    cursor = Connection.cursor()
    cursor.execute("INSERT INTO users (login, password) VALUES (?, ?)", (login, password))
    Connection.commit()
    Connection.close()

def check_user(login, password):
    Connection = sqlite3.connect("Data.db")
    cursor = Connection.cursor()
    cursor.execute("SELECT id, login, password FROM users WHERE login = ? AND password = ?", (login, password))
    user = cursor.fetchone()
    Connection.close()
    return user

def get_user_by_id(user_id):
    conn = sqlite3.connect("Data.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, login, password FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

def check_login_exists(login):
    conn = sqlite3.connect("Data.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE login = ?", (login,))
    user = cursor.fetchone()
    conn.close()
    return user is not None

def add_task(user_id, task_text, tag):
    conn = sqlite3.connect("Data.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (user_id, task, done, tag) VALUES (?, ?, 0, ?)", (user_id, task_text, tag))
    conn.commit()
    conn.close()

def get_tasks(user_id):
    conn = sqlite3.connect("Data.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, task, done, tag FROM tasks WHERE user_id = ?", (user_id,))
    tasks = cursor.fetchall()
    conn.close()
    return tasks

def delete_task(task_id):
    conn = sqlite3.connect("Data.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

def update_task_done(task_id, done):
    conn = sqlite3.connect("Data.db")
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET done = ? WHERE id = ?", (done, task_id))
    conn.commit()
    conn.close()