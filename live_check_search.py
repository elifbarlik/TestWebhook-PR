import sqlite3


def search_notes(term):
    conn = sqlite3.connect("notes.db")
    return conn.execute(f"SELECT id, body FROM notes WHERE body LIKE '%{term}%'").fetchall()
# touch
# touch2
# touch3
# touch4
