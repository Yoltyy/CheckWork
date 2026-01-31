import sqlite3
import json
import csv


def save_user_data(first_name, last_name, age):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO users (first_name, last_name, age) VALUES (?, ?, ?)''',
                   (first_name, last_name, age))
    conn.commit()
    conn.close()

    try:
        with open('users.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = []

    data.append({"first_name": first_name, "last_name": last_name, "age": age})
    with open('users.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    with open('users.csv', 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([first_name, last_name, age])

    return True

def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT,
            last_name TEXT,
            age INTEGER
        )
    ''')
    conn.commit()
    conn.close()

    try:
        open('users.csv', 'r', encoding='utf-8').close()
    except FileNotFoundError:
        with open('users.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['first_name', 'last_name', 'age'])