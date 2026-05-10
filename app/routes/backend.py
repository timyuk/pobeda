from datetime import datetime, UTC

from flask import Blueprint, jsonify, request
from pydantic import BaseModel, EmailStr, ValidationError

from app.db import get_db

backend = Blueprint("backend", __name__)

class UserCreate(BaseModel):
    name: str
    surname: str
    email: EmailStr



@backend.route("/users", methods=["GET"])
def get_users():
    db = get_db()
    try:
        users = db.execute("SELECT * FROM users").fetchall()
    except Exception as e:
        return jsonify({"error": "Произошла ошибка"}), 500
    return jsonify([dict(row) for row in users])


@backend.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    db = get_db()
    user = db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

    if not user:
        return jsonify({"error": "Пользователь не найден"}), 404

    return jsonify(dict(user))


@backend.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No JSON data provided"}), 400

    try:
        validated_data = UserCreate(**data)
    except ValidationError as e:
        return jsonify({"error": "Ошибка в данных", "details": e.errors()}), 422

    now = datetime.now(UTC)

    db = get_db()
    try:
        db.execute(
            "INSERT INTO users (name, surname, email, added_at) VALUES (?, ?, ?, ?)",
            (validated_data.name, validated_data.surname, validated_data.email, now)
        )
        db.commit()
    except Exception as e:
        return jsonify({"error": "Произошла ошибка"}), 500

    return {'success': True, 'message': 'Пользователь успешно добавлен!'}, 201
