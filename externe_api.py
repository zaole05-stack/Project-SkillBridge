import hashlib
import secrets

from flask import Blueprint

import db
from db import get_db_con
from project_logic import eigene_projekte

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

def get_company_id_from_api_key(api_key):
    db = get_db_con()
    key_hash = hash_key(api_key)
    result = db.execute(
        "SELECT company_id FROM api_key WHERE key_hash = ?", (key_hash,)
    ).fetchone()
    if result:
        return result[0]
    return None


def get_company_projects(api_key):
    company_id = get_company_id_from_api_key(api_key)
    if company_id is None:
        return None
    return eigene_projekte(company_id)

