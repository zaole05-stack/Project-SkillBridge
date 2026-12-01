import hashlib
import secrets

from flask import Blueprint

import db
from db import get_db_con

external_api = Blueprint("external_api", __name__)

def hash_key(key):
    hash_obj = hashlib.sha256()
    hash_obj.update(key.encode("utf8"))
    return hash_obj.hexdigest()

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

def get_api_key_date(company_id):
    db = get_db_con()
    api_key_entry = db.execute(
        "SELECT created_at FROM api_key WHERE company_id = ?",
        (company_id,),
    ).fetchone()
    if api_key_entry:
        return api_key_entry["created_at"]
    return None
db.close()