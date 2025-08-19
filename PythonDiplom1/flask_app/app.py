from os import write

from flask import Flask, jsonify, send_file
from sqlalchemy.orm import Session
from fastapi_app import models, database
import csv
import os

app = Flask(__name__)

@app.route("/stats")
def stats():
    db = database.SessionLocal()
    users_count = db.query(models.User).count()
    notes_count = db.query(models.Note).count()
    return jsonify({"users": users_count, "notes": notes_count})

@app.route("/export")
def export():
    db = database.SessionLocal()
    notes = db.query(models.Note).all()
    filename = "notes_export.csv"
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "title", "content", "owner_id"])
        for note in notes:
            writer.writerow([note.id, note.title, note.content, note.owner_id])
    return send_file(filename, as_attachment=True)

@app.route("/health")
def health():
    return jsonify({"status": "ok"})


