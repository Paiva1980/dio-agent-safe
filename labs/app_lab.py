import sqlite3


def login(usuario: str, senha: str):
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (id INTEGER, username TEXT, password TEXT)")
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    return cur.execute(query, (usuario, senha)).fetchall()