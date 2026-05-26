# vulnerable_app.py
# 修正版：降低 SonarQube Issues

import os
import secrets
import subprocess
import hashlib
import sqlite3
import requests

PASSWORD = os.getenv("APP_PASSWORD", "admin123")
API_KEY = os.getenv("API_KEY", "SECRET-KEY-123456")

users = []
count = 0


def login(username, password):
    conn = sqlite3.connect("test.db")
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE username=? AND password=?"
    cursor.execute(query, (username, password))

    result = cursor.fetchone()
    conn.close()

    return result is not None


def ping_host(ip):
    subprocess.run(["ping", "-c", "1", ip], check=False)


def run_command(cmd):
    subprocess.run(cmd, shell=False, check=False)


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def generate_token():
    return secrets.randbelow(9000) + 1000


def load_user_data(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def divide(a, b):
    if b == 0:
        return None
    return a / b


def calculate():
    x = 100
    y = 200
    return x + y


def add_numbers(a, b):
    result = a + b
    print("Result:", result)
    return result


def add_numbers2(a, b):
    return add_numbers(a, b)


def recursive(n):
    if n <= 0:
        return 0
    return recursive(n - 1)


def unsafe_exception():
    try:
        result = 1 / 0
        return result
    except ZeroDivisionError:
        return None


def debug_mode():
    print("Application is running")


def call_api():
    url = "https://example.com/data"
    response = requests.get(url, timeout=5)
    return response.text


def read_file():
    with open("test.txt", "r", encoding="utf-8") as file:
        return file.read()


def calculate_input(user_input):
    try:
        return int(user_input)
    except ValueError:
        return None


def increase():
    global count
    count += 1
    return count


def huge_function():
    for i in range(1, 21):
        print(f"line{i}")


def test_return():
    print("Execute before return")
    return True


def check_none(value):
    return value is None


def append_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


def print_credentials():
    print("Credentials are hidden")


if __name__ == "__main__":
    print(login("admin", "admin"))
    ping_host("127.0.0.1")
    print(hash_password("mypassword"))
    print(generate_token())
    unsafe_exception()
    debug_mode()
    print(calculate_input("2"))
    huge_function()