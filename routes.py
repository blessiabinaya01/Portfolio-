import re
from flask import Blueprint, jsonify, request
from mysql.connector import Error
from .db import get_connection
from .projects import PROJECTS

api = Blueprint("api", __name__, url_prefix="/api")

@api.get("/health")
def health():
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()
        cursor.close()
        return jsonify(status="ok", database="connected", databaseType="MySQL")
    except Error:
        return jsonify(status="error", database="disconnected"), 503
    finally:
        if connection and connection.is_connected():
            connection.close()

@api.get("/projects")
def projects():
    return jsonify(PROJECTS)

@api.post("/contact")
def create_contact():
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    email = data.get("email")
    message = data.get("message")

    if not all(isinstance(value, str) and value.strip() for value in (name, email, message)):
        return jsonify(message="Name, email and message are required."), 400

    name, email, message = name.strip(), email.strip().lower(), message.strip()
    if len(name) > 80 or len(email) > 120 or len(message) > 2000:
        return jsonify(message="One or more fields exceed the allowed length."), 400
    if not re.fullmatch(r"[^\\s@]+@[^\\s@]+\\.[^\\s@]+", email):
        return jsonify(message="Please provide a valid email address."), 400

    connection = None
    cursor = None
    try:
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO contacts (name, email, message) VALUES (%s, %s, %s)",
            (name, email, message)
        )
        new_id = cursor.lastrowid
        connection.commit()
        return jsonify(message="Message received.", id=new_id), 201
    except Error:
        if connection:
            connection.rollback()
        return jsonify(message="Could not save your message. Please try again."), 500
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()

# Demo-only endpoint. Add authentication before deploying publicly.
@api.get("/contact")
def list_contacts():
    connection = None
    cursor = None
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, name, email, message, created_at "
            "FROM contacts ORDER BY created_at DESC LIMIT 100"
        )
        return jsonify(cursor.fetchall())
    except Error:
        return jsonify(message="Could not retrieve messages."), 500
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
