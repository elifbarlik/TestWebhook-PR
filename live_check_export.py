import os


def export(name):
    os.system("sqlite3 notes.db .dump > /tmp/" + name + ".sql")
