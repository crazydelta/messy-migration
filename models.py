# models.py
from werkzeug.security import generate_password_hash, check_password_hash

def fetch_all_users(db):
    cur = db.execute("SELECT id, name, email FROM users")
    return cur.fetchall()

def fetch_user(db, user_id):
    cur = db.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
    return cur.fetchone()

def insert_user(db, name, email, password):
    hashed = generate_password_hash(password)
    cur = db.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)", (name, email, hashed))
    db.commit()
    return cur.lastrowid

def update_user(db, user_id, name, email):
    db.execute("UPDATE users SET name = ?, email = ? WHERE id = ?", (name, email, user_id))
    db.commit()

def delete_user(db, user_id):
    db.execute("DELETE FROM users WHERE id = ?", (user_id,))
    db.commit()

def search_users(db, name):
    cur = db.execute("SELECT id, name, email FROM users WHERE name LIKE ?", (f"%{name}%",))
    return cur.fetchall()

def authenticate_user(db, email, password):
    cur = db.execute("SELECT id, password FROM users WHERE email = ?", (email,))
    row = cur.fetchone()
    if row and check_password_hash(row['password'], password):
        return row['id']
    return None
