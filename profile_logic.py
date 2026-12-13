from db import get_db_con
from urllib.parse import urlparse
from decimal import Decimal, InvalidOperation
import os
from PIL import Image
from io import BytesIO
from uuid import uuid4
import logging


# Daten abrufen
def get_cities():
    # aus /search übernommen
    db_con = get_db_con()
    rows = db_con.execute("SELECT DISTINCT stadt FROM location ORDER BY stadt").fetchall()
    cities = [row["stadt"] for row in rows]
    return cities

def get_skills():
    db_con = get_db_con()
    skills = db_con.execute("""
            SELECT 
                skill.id,
                skill.name,
                skill_group.name AS group_name
            FROM skill
            JOIN skill_group ON skill.group_id = skill_group.id
            ORDER BY skill_group.name, skill.name
        """).fetchall()
    return skills

def group_skills(skills):
    grouped_skills = {}
    
    for skill in skills:
        group = skill["group_name"]
        
        if group not in grouped_skills:
            grouped_skills[group] = []
        
        grouped_skills[group].append(skill)
    
    return grouped_skills

def is_profile_complete(user_id, role):
    db_con = get_db_con()
    
    if role == "freelancer":
        profile = db_con.execute(
            "SELECT id FROM freelancer WHERE id = ?", (user_id,)
        ).fetchone()
    elif role == "company":
        profile = db_con.execute(
            "SELECT id FROM company WHERE id = ?", (user_id,)
        ).fetchone()
    else:
        return False
    
    return profile is not None

def get_profile(user_id, role):
    db_con = get_db_con()

    if role == "freelancer":
        return db_con.execute(
            "SELECT * FROM freelancer WHERE id = ?", (user_id,)
        ).fetchone()
    elif role == "company":
        return db_con.execute(
            "SELECT * FROM company WHERE id = ?", (user_id,)
        ).fetchone()

    return None

def get_freelancer_skills(user_id):
    db_con = get_db_con()

    return db_con.execute("""
        SELECT skill.id, skill.name, skill_group.name AS group_name
        FROM freelancer_skill
        JOIN skill ON freelancer_skill.skill_id = skill.id
        JOIN skill_group ON skill.group_id = skill_group.id
        WHERE freelancer_skill.freelancer_id = ?
        ORDER BY skill_group.name, skill.name
        """, (user_id,)).fetchall()

def get_user_role(user_id):
    db_con = get_db_con()
    
    user = db_con.execute(
        "SELECT role FROM user WHERE id = ?", (user_id,)
    ).fetchone()
    
    if user is not None:
        return user["role"]

    return None


#Formularverarbeitung
def get_common_fields(form, files):
    city = form.get("city", "").strip()
    description = form.get("description", "").strip() or None
    profile_image = files.get("profile_image")
    
    return city, description, profile_image

def get_freelancer_fields(form):
    display_name = form.get("display_name", "").strip()
    job_title = form.get("job_title", "").strip()
    availability = form.get("availability") or None
    weekly_capacity = form.get("weekly_capacity") or None
    hourly_rate = form.get("hourly_rate") or None
    selected_skills = form.getlist("skills")

    return display_name, job_title, availability, weekly_capacity, hourly_rate, selected_skills

def get_company_fields(form):
    company_name = form.get("company_name", "").strip()
    industry = form.get("industry") or None
    website = form.get("website", "").strip() or None

    return company_name, industry, website


# Validierung
def validate_common_fields(city, description, cities):
    if not city:
        return "Bitte gib eine Stadt ein."
    if city not in cities:
        return (
            "Die eingegebene Stadt ist nicht in der Liste enthalten. "
            "Bitte wähle eine Stadt aus der Liste aus."
        )
    if description and len(description) > 2000:
        return "Die Beschreibung darf maximal 2000 Zeichen enthalten."

    return None

def validate_company_fields(company_name, industry, website, industries):
    if not company_name:
        return "Bitte gib einen Unternehmensnamen ein."
    if not industry:
        return "Bitte wähle eine Branche aus."
    if industry not in industries:
        return (
            "Die ausgewählte Branche ist nicht gültig. "
            "Bitte wähle eine Branche aus der Liste aus."
        )
    if website is not None:
        try:
            parsed_url = urlparse(website)
            if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
                return "Bitte gib eine gültige Website ein."
        except ValueError:
            return "Bitte gib eine gültige Website ein."

    return None

def validate_freelancer_fields(display_name, job_title, availability, weekly_capacity, hourly_rate, selected_skills, skills):
    error = None

    if not display_name:
        error = "Bitte gib einen Anzeigenamen ein."
    elif not job_title:
        error = "Bitte gib eine Berufsbezeichnung ein."
    elif availability is not None and availability not in ("available", "limited", "unavailable"):
        error = "Bitte wähle eine gültige Verfügbarkeit aus."            
    elif weekly_capacity is not None:
        try:
            weekly_capacity = int(weekly_capacity)
            if not 0 <= weekly_capacity <= 168:
                error = "Die Wochenkapazität muss zwischen 0 und 168 Stunden liegen."
        except ValueError:
            error = "Bitte gib eine gültige Wochenkapazität ein."
    
    hourly_rate_cents = None
    
    if error is None and hourly_rate is not None:
        try:
            rate = Decimal(hourly_rate)

            if not rate.is_finite() or rate < 0:
                error = "Bitte gib einen gültigen Stundensatz ein."
            elif rate > Decimal("10000"):
                error = "Der Stundensatz darf maximal 10.000 € betragen."
            elif rate != rate.quantize(Decimal("0.01")):
                error = "Der Stundensatz darf maximal zwei Nachkommastellen haben."
            else:
                hourly_rate_cents = int(rate * 100)

        except InvalidOperation:
            error = "Bitte gib einen gültigen Stundensatz ein."
    
    if error is None:
        valid_skill_ids = {str(skill["id"]) for skill in skills} # Set der gültigen Skill-IDs
        
        if any(skill_id not in valid_skill_ids for skill_id in selected_skills):
            error = "Bitte wähle ausschließlich gültige Skills aus."
        else:
            unique_skills = []

            for skill_id in selected_skills: # Duplikate entfernen und in Integer umwandeln
                skill_id = int(skill_id)
                if skill_id not in unique_skills:
                    unique_skills.append(skill_id)
            
            selected_skills = unique_skills 

    return error, weekly_capacity, hourly_rate_cents, selected_skills


# Bildverarbeitung
def validate_profile_image(profile_image):
    error = None
    validated_image = None
    
    if profile_image and profile_image.filename:
        try:
            image_data = profile_image.read(5 * 1024 * 1024 + 1)
            
            if len(image_data) > 5 * 1024 * 1024:
                error = "Das Bild darf maximal 5 MB groß sein."
            else:
                with Image.open(BytesIO(image_data)) as image:
                    if image.format not in ("JPEG", "PNG", "WEBP"):
                        error = "Bitte verwende ein zulässiges Bildformat."
                    elif image.width > 4096 or image.height > 4096:
                        error = "Die Bildauflösung ist zu hoch."
                    else:
                        image.load()
                        validated_image = image.copy()

        except (OSError, Image.DecompressionBombError):
            error = "Die hochgeladene Datei ist kein gültiges Bild."

    return error, validated_image

def save_profile_image(validated_image, upload_folder):
    error = None
    image_path = None
    file_path = None
    
    if validated_image is not None:
        try:
            os.makedirs(upload_folder, exist_ok=True)
            
            filename = f"{uuid4().hex}.webp"
            file_path = os.path.join(upload_folder, filename) # tatsächlicher Speicherort auf Server
            
            validated_image = validated_image.convert("RGBA")
            validated_image.save(file_path, format="WEBP", quality=85)
            
            image_path = f"uploads/profile_images/{filename}" # relativer Pfad, für SQLite
        
        except (OSError, ValueError):
            delete_profile_image(file_path)
            error = "Das Bild konnte nicht gespeichert werden."

    return error, image_path, file_path

def delete_profile_image(file_path):
    if file_path is not None:
        try:
            os.remove(file_path)
        except OSError:
            logging.getLogger(__name__).warning("Das Bild konnte nicht gelöscht werden.")

def delete_old_profile_image(old_image_path, upload_folder): # Relativen Bildpfad aus der DB prüfen, absoluten Dateipfad, zusammensetzen und an die bestehende Löschfunktion übergeben.
    if old_image_path:
        filename = os.path.basename(old_image_path)

        if old_image_path == f"uploads/profile_images/{filename}" and filename.endswith(".webp"):
            file_path = os.path.join(upload_folder, filename)
            delete_profile_image(file_path)


# Daten speichern
def insert_freelancer_skills(db_con, user_id, selected_skills): # bestehende DB-Verbindung übernehmen
    for skill_id in selected_skills:
        db_con.execute(
            "INSERT INTO freelancer_skill (freelancer_id, skill_id) VALUES (?, ?)",
            (user_id, skill_id)
        )

def insert_freelancer(user_id, display_name, job_title, city, description, availability, weekly_capacity, hourly_rate_cents, image_path, selected_skills): # eigenständige Transaktion
    db_con = get_db_con()

    with db_con: # commit() oder rollback() automatisch
        db_con.execute(
            """
            INSERT INTO freelancer 
                (id, display_name, job_title, city, description, availability, weekly_capacity, hourly_rate_cents, profile_image)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (user_id, display_name, job_title, city, description, availability, weekly_capacity, hourly_rate_cents, image_path)
        )
        
        insert_freelancer_skills(db_con, user_id, selected_skills)

def insert_company(user_id, company_name, industry, city, description, website, image_path):
    db_con = get_db_con()

    with db_con: # commit() oder rollback() automatisch
        db_con.execute(
            """
            INSERT INTO company 
                (id, company_name, industry, city, description, website, logo)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (user_id, company_name, industry, city, description, website, image_path)
        )

def update_freelancer(user_id, display_name, job_title, city, description, availability, weekly_capacity, hourly_rate_cents, image_path, selected_skills):
    db_con = get_db_con()

    with db_con:
        db_con.execute(
            """
            UPDATE freelancer
            SET display_name = ?,
                job_title = ?,
                city = ?,
                description = ?,
                availability = ?,
                weekly_capacity = ?,
                hourly_rate_cents = ?,
                profile_image = ?
            WHERE id = ?
            """,
            (display_name, job_title, city, description, availability, weekly_capacity, hourly_rate_cents, image_path, user_id)
        )

        db_con.execute(
            "DELETE FROM freelancer_skill WHERE freelancer_id = ?",
            (user_id,)
        )

        insert_freelancer_skills(db_con, user_id, selected_skills)

def update_company(user_id, company_name, industry, city, description, website, image_path):
        db_con = get_db_con()

        with db_con:
            db_con.execute(
                """
                UPDATE company
                SET company_name = ?,
                    industry = ?,
                    city = ?,
                    description = ?,
                    website = ?,
                    logo = ?
                WHERE id = ?
                """,
                (company_name, industry, city, description, website, image_path, user_id)
            )

def delete_account(user_id):
    db_con = get_db_con()

    with db_con:
        db_con.execute(
            "DELETE FROM user WHERE id = ?",
            (user_id,)
        )