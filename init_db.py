# init_db.py
import sqlite3
from werkzeug.security import generate_password_hash

def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    ''')
    users = [
        ('John Doe','john@example.com', generate_password_hash('password123')),
        ('Jane Smith','jane@example.com', generate_password_hash('secret456')),
        ('Bob Johnson','bob@example.com', generate_password_hash('qwerty789')),
    ]
    cursor.executemany("INSERT OR IGNORE INTO users (name, email, password) VALUES (?, ?, ?)", users)
    conn.commit()
    conn.close()
    print("Database initialized with hashed passwords.")

if __name__ == '__main__':
    init_db()
