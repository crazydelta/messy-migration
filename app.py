# app.py
from flask import Flask
from routes import bp
from db import close_db
import sqlite3

app = Flask(__name__)
app.register_blueprint(bp)
app.teardown_appcontext(close_db)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
