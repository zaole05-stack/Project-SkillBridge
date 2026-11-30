import hashlib
import secrets

from flask import Blueprint

from db import get_db_con

external_api = Blueprint("external_api", __name__)


def hash_api_key(raw_key):
    return hashlib.sha256(raw_key.encode("utf8")).hexdigest()


def create_company_api_key(company_id):
    db_con = get_db_con()
    raw_key = f"sb_live_{secrets.token_urlsafe(32)}"
    key_hash = hash_api_key(raw_key)

    db_con.execute("DELETE FROM api_key WHERE company_id = ?", (company_id,))
    db_con.execute(
        "INSERT INTO api_key (company_id, key_hash) VALUES (?, ?)",
        (company_id, key_hash),
    )
    db_con.commit()
    return raw_key


def get_api_key_created_at(company_id):
    db_con = get_db_con()
    row = db_con.execute(
        "SELECT created_at FROM api_key WHERE company_id = ?",
        (company_id,),
    ).fetchone()
    if row is None:
        return None
    return row["created_at"]