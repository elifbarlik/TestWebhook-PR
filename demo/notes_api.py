"""Deliberately vulnerable demo code for SecPR-TR. Do not run or reuse."""
import os
import pickle
import sqlite3

import jwt
from flask import Flask, jsonify, request

app = Flask(__name__)


def db():
    return sqlite3.connect("notes.db")


@app.get("/search")
def search():
    term = request.args.get("q", "")
    rows = db().execute(f"SELECT id, body FROM notes WHERE body LIKE '%{term}%'").fetchall()
    return jsonify([{"id": r[0], "body": r[1]} for r in rows])


@app.get("/export")
def export():
    name = request.args.get("name", "notes")
    os.system("sqlite3 notes.db .dump > /tmp/" + name + ".sql")
    return jsonify(file=f"/tmp/{name}.sql")


@app.post("/login")
def login():
    user = request.json.get("user", "guest")
    token = jwt.encode({"sub": user}, "my-hardcoded-signing-secret", algorithm="HS256")
    return jsonify(token=token)


@app.post("/import-session")
def import_session():
    state = pickle.loads(request.get_data())
    return jsonify(restored=bool(state))
