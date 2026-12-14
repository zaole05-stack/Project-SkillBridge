import hashlib
import secrets

from flask import Blueprint, request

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

# Prüft den API Key aus dem Authorization Header und gibt die zugehörige company_id zurück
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

# Erstellt eine einheitliche Fehlerantwort mit HTTP Statuscode und optionalen Headern
def api_error(title, status, detail, headers=None):
    return {
        "title": title,
        "status": status,
        "detail": detail,
    }, status, headers or {}

# Gibt alle Projekte der authentifizierten Firma als JSON zurück
@external_api.route("/api/projects", methods=["GET"])
def company_projects():
    company_id = check_api_key()
    if company_id is None:
        return api_error("Unauthorized",
            401,
            "Ungültiger oder fehlender API Key.",
            {"WWW-Authenticate": 'Bearer realm="skillbridge-api"'})

    projects = get_company_projects(company_id, "")
    project_list = [dict(project) for project in projects]
    return {"projects": project_list}, 200

# Prüft die Eingabedaten und legt ein neues Projekt für die Firma an
@external_api.route("/api/projects", methods=["POST"])
def create_project():
    company_id = check_api_key()
    if company_id is None:
        return api_error("Unauthorized",
            401,
            "Ungültiger oder fehlender API Key.",
            {"WWW-Authenticate": 'Bearer realm="skillbridge-api"'})

    data = request.get_json(silent=True)
    if not isinstance(data, dict) :
        return api_error("Bad Request", 400, "Titel und Beschreibung sind erforderlich.")

    title = data.get("title")
    description = data.get("description")
    if (
        not isinstance(title, str)
        or not title.strip()
        or not isinstance(description, str)
        or not description.strip()
    ):
        return api_error("Bad Request", 400, "Titel und Beschreibung sind erforderlich.")

    db = get_db_con()
    cursor = db.execute(
        "INSERT INTO project (company_id, title, description) VALUES (?, ?, ?)",
        (company_id, title.strip(), description.strip()),
    )
    db.commit()

    return {"id": cursor.lastrowid,
        "company_id": company_id,
        "title": title.strip(),
        "description": description.strip(),
    }, 201