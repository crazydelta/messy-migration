# tests/test_api.py
import subprocess
import time
import requests
import pytest

BASE = "http://127.0.0.1:5000"
PROC = None

@pytest.fixture(scope="module", autouse=True)
def app_server():
    global PROC
    # initialize DB
    subprocess.run(["python", "init_db.py"], check=True)
    # start server
    PROC = subprocess.Popen(["python", "app.py"])
    time.sleep(1)
    yield
    PROC.terminate()
    PROC.wait()

def test_get_home():
    r = requests.get(BASE + "/")
    assert r.status_code == 200 and "User Management System" in r.text

def test_login_success():
    r = requests.post(BASE + "/login", json={"email":"john@example.com","password":"password123"})
    assert r.status_code == 200 and r.json().get("status") == "success"

def test_login_failure():
    r = requests.post(BASE + "/login", json={"email":"wrong","password":"bad"})
    assert r.json().get("status") == "failed"

def test_create_user_and_fetch():
    payload = {"name":"Alice","email":"alice@example.com","password":"alicepw"}
    r = requests.post(BASE + "/users", json=payload)
    assert r.status_code == 201
    uid = r.json().get("user_id")
    r2 = requests.get(f"{BASE}/user/{uid}")
    assert r2.status_code == 200 and "Alice" in r2.json().get("name")

def test_search():
    r = requests.get(BASE + "/search", params={"name":"Jane"})
    assert r.status_code == 200
    names = [u.get("name") for u in r.json()]
    assert "Jane Smith" in names
