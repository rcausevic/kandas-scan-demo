import random
import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)
DB = "app.db"


@app.get("/api/invoices/<int:invoice_id>")
def get_invoice(invoice_id):
    row = sqlite3.connect(DB).execute("SELECT * FROM invoices WHERE id = ?", (invoice_id,)).fetchone()
    return jsonify(row)


@app.post("/api/users/<int:user_id>/role")
def set_role(user_id):
    con = sqlite3.connect(DB)
    con.execute("UPDATE users SET role = ? WHERE id = ?", (request.json["role"], user_id))
    con.commit()
    return {"ok": True}


@app.post("/api/password-reset")
def password_reset():
    token = str(random.randint(100000, 999999))
    con = sqlite3.connect(DB)
    con.execute("UPDATE users SET reset_token = ? WHERE email = ?", (token, request.json["email"]))
    con.commit()
    return {"sent": True}
