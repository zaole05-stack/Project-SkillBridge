import hashlib
import secrets

from flask import Blueprint, jsonify, request

from db import get_db_con
from project_logic import get_company_projects

external_api = Blueprint("external_api", __name__)

# Wandelt einen Schlüssel in einen SHA256 Hash um
def hash_key(key):
    hash_obj = hashlib.sha256()
    hash_obj.update(key.encode("utf8"))
    return hash_obj.hexdigest()

# Erzeugt einen neuen API Key für eine Firma, ersetzt einen alten Eintrag
def create_api_key(company_id):
    db = get_db_con()
    api_key = secrets.token_hex(16)
    key_hash = hash_key(api_key)

    db.execute("DELETE FROM api_key WHERE company_id = ?", (company_id,))
    db.execute(
        "INSERT INTO api_key (company_id, key_hash) VALUES (?, ?)",
        (company_id, key_hash),
    )
    db.commit()
    return api_key


def check_api_key():
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return None

    api_key = auth_header.removeprefix("Bearer ").strip()
    key_hash = hash_key(api_key)

    db = get_db_con()
    result = db.execute(
        "SELECT company_id FROM api_key WHERE key_hash = ?", (key_hash,)
    ).fetchone()

    if result:
        return result[0]
    return None

@external_api.route("/api/projects", methods=["GET"])
def company_projects():
    company_id = check_api_key()
    if company_id is None:
        return jsonify({"error": "Ungueltiger API Key"}), 401

    projects = get_company_projects(company_id, "")
    project_list = [dict(project) for project in projects]
    return jsonify({"projects": project_list}), 200

@external_api.route("/api/projects", methods=["POST"])
def create_project():
    company_id = check_api_key()
    if company_id is None:
        return jsonify({"error": "Ungueltiger oder fehlender API Key"}), 401

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data.get("title") or not data.get("description"):
        return jsonify({"error": "Titel und Beschreibung sind erforderlich"}), 400

    db = get_db_con()
    cursor = db.execute(
        "INSERT INTO project (company_id, title, description) VALUES (?, ?, ?)",
        (company_id, data["title"].strip(), data["description"].strip()),
    )
    db.commit()

    return jsonify({"message": "Projekt erstellt", "project_id": cursor.lastrowid}), 201