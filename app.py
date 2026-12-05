import os
from flask import Flask, render_template, redirect, url_for, session, request
import db
from fuzzy_search import fuzzy_search
from werkzeug.security import check_password_hash, generate_password_hash
from dotenv import load_dotenv
from functools import wraps
from decimal import Decimal, InvalidOperation
from urllib.parse import urlparse
from PIL import Image
from io import BytesIO
from uuid import uuid4
import sqlite3
import project_logic

INDUSTRIES = [
    "Bau & Immobilien",
    "Beratung & Dienstleistungen",
    "Bildung & Forschung",
    "Energie & Umwelt",
    "Finanzen & Versicherungen",
    "Gesundheitswesen",
    "Handel & E-Commerce",
    "Industrie & Produktion",
    "IT & Software",
    "Marketing & Werbung",
    "Medien & Design",
    "Tourismus & Gastronomie",
    "Transport & Logistik",
    "Sonstige"
]

load_dotenv() # für Session um den Secret Key aus der .env Datei zu laden

app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"] #setzt den Secret Key aus der .env Datei

# App-Konfiguration
app.config.from_mapping(
    DATABASE = os.path.join(app.instance_path, 'skillbridge.sqlite')
) # legt Pfad und Dateinamen der SQLite-Datenbank im instance-Ordner fest
app.config["UPLOAD_FOLDER"] = os.path.join(
app.static_folder,
    "uploads",
    "profile_images"
) # Pfad zum Speicherort der Profilbilder anlegen
app.config["MAX_CONTENT_LENGTH"] = 6 * 1024 * 1024 # Maximale HTTP-Request-Größe begrenzen

# erstellst die Funktion als CLI-Befehl (damit im Terminal der Befehl 'flask init-db' funktioniert)
app.cli.add_command(db.init_db)

# Flask ruft Funktion auf, sobald jeweiliger Anwendungskontext beendet wird
app.teardown_appcontext(db.close_db_con)

def is_profile_complete(user_id, role):
    db_con = db.get_db_con()
    if role == "freelancer":
        profile = db_con.execute(
            "SELECT id FROM freelancer WHERE id = ?",
            (user_id,)
        ).fetchone()
    elif role == "company":
        profile = db_con.execute(
            "SELECT id FROM company WHERE id = ?",
            (user_id,)
        ).fetchone()
    else:
        return False

    if profile is not None:
        return True
    else:
        return False

def login_required(view):
    @wraps(view)
    def wrapped_view(**kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))

        db_con = db.get_db_con()
        user_id = session["user_id"]
        user = db_con.execute(
            "SELECT id, role FROM user WHERE id = ?",
            (user_id,)
            ).fetchone()
        if user is None:
            session.clear()
            return redirect(url_for("login"))
        session["role"] = user["role"]
        
        return view(**kwargs)
    return wrapped_view

def profile_required(view):
    @wraps(view)
    def wrapped_view(**kwargs):
        user_id = session["user_id"]
        role = session["role"]
        if not is_profile_complete(user_id, role):
            return redirect(url_for("set_profile"))
        return view(**kwargs)
    return wrapped_view

@app.errorhandler(413)
def request_too_large(error):
    return "Die übermittelten Daten sind zu groß.", 413

@app.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    error = None

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
        role = request.form.get("role", "")
        
        if not email:
            error = "Bitte gib eine E-Mail-Adresse ein."
        elif len(password) < 8:
            error = "Das Passwort muss mindestens 8 Zeichen enthalten."
        elif password != confirm_password:
            error = "Die Passwörter stimmen nicht überein."
        elif role not in ("freelancer", "company"):
            error = "Bitte wähle eine gültige Rolle aus."

        if error is None:
            db_con = db.get_db_con()

            existing_user = db_con.execute(
                "SELECT id FROM user WHERE email = ?",
                (email,)
            ).fetchone()

            if existing_user is not None:
                error = "Diese E-Mail-Adresse ist bereits registriert."

        if error is None:
            password_hash = generate_password_hash(password)

            cursor = db_con.execute(
                "INSERT INTO user (email, password_hash, role) VALUES (?, ?, ?)",
                (email, password_hash, role)
            )
            db_con.commit()

            session.clear()
            session["user_id"] = cursor.lastrowid
            session["role"] = role

            return redirect(url_for("set_profile"))

    return render_template("register.html", error=error)


@app.route("/set_profile", methods=["GET", "POST"])
@login_required
def set_profile():
    user_id = session["user_id"]
    role = session["role"]
    db_con = db.get_db_con()
    
    if is_profile_complete(user_id, role):
        return redirect(url_for("dashboard"))
    
    # Städte laden (aus /search übernommen)
    rows = db_con.execute("SELECT DISTINCT stadt FROM location ORDER BY stadt").fetchall()
    cities = [row["stadt"] for row in rows]

    # Skills laden
    skills = db_con.execute("""
        SELECT 
            skill.id,
            skill.name,
            skill_group.name AS group_name
        FROM skill
        JOIN skill_group ON skill.group_id = skill_group.id
        ORDER BY skill_group.name, skill.name
    """).fetchall()
    grouped_skills = {}
    for skill in skills:
        group = skill["group_name"]
        if group not in grouped_skills:
            grouped_skills[group] = []
        grouped_skills[group].append(skill)

    error = None
    
    if request.method == "POST":

        # Validierung der Formulardaten

        # holen
        city = request.form.get("city", "").strip()
        description = request.form.get("description", "").strip() or None
        profile_image = request.files.get("profile_image")

        # prüfen
        if not city:
            error = "Bitte gib eine Stadt ein."
        elif city not in cities:
            error = "Die eingegebene Stadt ist nicht in der Liste enthalten. Bitte wähle eine Stadt aus der Liste aus."
        elif description and len(description) > 2000:
            error = "Die Beschreibung darf maximal 2000 Zeichen enthalten."

        elif role == "freelancer":
            # holen
            display_name = request.form.get("display_name", "").strip()
            job_title = request.form.get("job_title", "").strip()
            availability = request.form.get("availability") or None
            weekly_capacity = request.form.get("weekly_capacity") or None
            hourly_rate = request.form.get("hourly_rate") or None
            selected_skills = request.form.getlist("skills")

            # prüfen
            if not display_name:
                error = "Bitte gib einen Anzeigenamen ein."
            elif not job_title:
                error = "Bitte gib eine Berufsbezeichnung ein."
            elif availability is not None and availability not in (
                "available", "limited", "unavailable"
            ):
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
                    for skill_id in selected_skills:
                        skill_id = int(skill_id)
                        if skill_id not in unique_skills:
                            unique_skills.append(skill_id)
                    selected_skills = unique_skills # Duplikate entfernen und in Integer umwandeln
 
        elif role == "company":
            # holen
            company_name = request.form.get("company_name", "").strip()
            industry = request.form.get("industry", "")
            website = request.form.get("website", "").strip() or None

            # prüfen 
            if not company_name:
                error = "Bitte gib einen Unternehmensnamen ein."
            elif not industry:
                error = "Bitte wähle eine Branche aus."
            elif industry not in INDUSTRIES:
                error = "Die ausgewählte Branche ist nicht gültig. Bitte wähle eine Branche aus der Liste aus."
            elif website is not None:
                try:
                    parsed_url = urlparse(website)
                    if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
                        error = "Bitte gib eine gültige Website ein."
                except ValueError:
                    error = "Bitte gib eine gültige Website ein."

        validated_image = None
        if error is None and profile_image and profile_image.filename:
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
        image_path = None
        if error is None and validated_image is not None:
            try:
                os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
                filename = f"{uuid4().hex}.webp"
                file_path = os.path.join( #tatsächlicher Speicherort auf Server
                    app.config["UPLOAD_FOLDER"],
                    filename
                )
                validated_image = validated_image.convert("RGBA")
                validated_image.save(file_path, format="WEBP", quality=85)
                image_path = f"uploads/profile_images/{filename}" #relativer Pfad, für SQLite
            except (OSError, ValueError):
                error = "Das Bild konnte nicht gespeichert werden."
            
        # Wenn validiert, in DB speichern
        if error is None:
            try:
                if role == "freelancer":
                    db_con.execute("""
                            INSERT INTO freelancer (
                            id,
                            display_name,
                            job_title,
                            city,
                            description,
                            availability,
                            weekly_capacity,
                            hourly_rate_cents,
                            profile_image
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        user_id,
                        display_name,
                        job_title,
                        city,
                        description,
                        availability,
                        weekly_capacity,
                        hourly_rate_cents,
                        image_path
                    ))
                    for skill_id in selected_skills:
                        db_con.execute(
                            "INSERT INTO freelancer_skill (freelancer_id, skill_id) VALUES (?, ?)",
                            (user_id, skill_id)
                        )

                elif role == "company":
                    db_con.execute("""
                        INSERT INTO company (
                            id,
                            company_name,
                            industry,
                            city,
                            description,
                            website,
                            logo
                        ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """, (
                        user_id,
                        company_name,
                        industry,
                        city,
                        description,
                        website,
                        image_path
                    ))

                db_con.commit()

            except sqlite3.Error:
                db_con.rollback()
                error = "Das Profil konnte nicht gespeichert werden."
                if image_path is not None:
                    try:
                        os.remove(file_path)
                    except OSError:
                        app.logger.warning("Bilddatei konnte nicht gelöscht werden.")
            else:
                return redirect(url_for("dashboard"))

    return render_template("set_profile.html", role=role, cities=cities, grouped_skills=grouped_skills, industries=INDUSTRIES, error=error)


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        db_con = db.get_db_con()

        user = db_con.execute(
            "SELECT * FROM user WHERE email = ?",
            (email,)
        ).fetchone()

        if user is None or not check_password_hash(user["password_hash"], password):
            error = "E-Mail oder Passwort ist falsch."
            return render_template("login.html", error=error)

        session.clear()
        session["user_id"] = user["id"]
        session["role"] = user["role"]

        if is_profile_complete(user["id"], user["role"]):
            return redirect(url_for("dashboard"))
        else:       
            return redirect(url_for("set_profile"))
        
    return render_template("login.html", error=error)


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required
@profile_required
def dashboard():

    user_id = session["user_id"]
    is_company = session["role"] == "company"

    if is_company:
        dashboard_projects = project_logic.eigene_projekte(
            session["user_id"], suche="", status=open, limit=3
        )
    else:
        dashboard_projekte = project_logic.projekte_aus_bewerbungen(
            user_id, limit=3
        )
    
    return render_template(
        "dashboard.html",
        is_company=is_company,
        dashboard_projekte=dashboard_projects,)

@app.route("/search")
@login_required
@profile_required
def search():
    city_input = request.args.get("city", "").strip()
    city_choice = request.args.get("city_choice", "").strip()

    skill_input = request.args.get("skill", "").strip()
    skill_choice = request.args.get("skill_choice", "").strip()
    requested_skill_ids = request.args.getlist("skill_ids", type=int)
    remove_skill_id = request.args.get("remove_skill_id", type=int)

    city_results = []
    selected_skill_ids = []
    selected_skills = []
    skill_results = []
    max_skills = 3

    # Stadt suchen oder den angeklickten Vorschlag übernehmen.
    if city_input or city_choice:
        con = db.get_db_con()
        rows = con.execute("SELECT DISTINCT stadt FROM location").fetchall()
        cities = [row["stadt"] for row in rows]

        if city_choice and city_choice in cities:
            city_input = city_choice

        if city_input and city_input not in cities:
            city_results = fuzzy_search(city_input, cities)

    # Skills suchen und die bisherige Auswahl verarbeiten.
    if skill_input or skill_choice or requested_skill_ids:
        con = db.get_db_con()
        skill_rows = con.execute(
            "SELECT id, name FROM skill ORDER BY name"
        ).fetchall()

        skills_by_id = {}
        chosen_skill_id = None

        for row in skill_rows:
            skill_id = row["id"]
            skills_by_id[skill_id] = row

            if row["name"] == skill_choice:
                chosen_skill_id = skill_id

        # Gültige IDs übernehmen und den entfernten Skill überspringen.
        for skill_id in requested_skill_ids:
            if (
                skill_id in skills_by_id
                and skill_id != remove_skill_id
                and skill_id not in selected_skill_ids
            ):
                selected_skill_ids.append(skill_id)

                if len(selected_skill_ids) == max_skills:
                    break

        # Den angeklickten Skill hinzufügen, wenn noch Platz frei ist.
        if (
            chosen_skill_id is not None
            and chosen_skill_id not in selected_skill_ids
            and len(selected_skill_ids) < max_skills
        ):
            selected_skill_ids.append(chosen_skill_id)
            skill_input = ""

        # Die aktuellen Skill-Zeilen für die Anzeige in Jinja sammeln.
        selected_skills = [
            skills_by_id[skill_id] for skill_id in selected_skill_ids
        ]

        if skill_input and len(selected_skill_ids) < max_skills:
            available_skills = [
                row["name"]
                for row in skill_rows
                if row["id"] not in selected_skill_ids
            ]
            skill_results = fuzzy_search(skill_input, available_skills)

    # Projekte erst beim Klick auf „Filtern“ abfragen.
    projekte = None
    freelancer_treffer = None

    if request.args.get("action") == "filter":
        if project_logic.ist_unternehmen(session["user_id"]):
            freelancer_treffer = project_logic.filter_freelancers(
                stadt=city_input,
                skill_ids=selected_skill_ids,
            )
        else:
            projekte = project_logic.filter_projects(
                stadt=city_input,
                skill_ids=selected_skill_ids,
            )

    return render_template(
        "search.html",
        city_input=city_input,
        city_results=city_results,
        skill_input=skill_input,
        skill_results=skill_results,
        selected_skills=selected_skills,
        projekte=projekte,
        freelancer_treffer=freelancer_treffer,  # NEU
    )

@app.route("/projects")
@login_required
@profile_required
def projects():
    user_id = session["user_id"]
    ist_firma = project_logic.ist_unternehmen(user_id)
    suche = request.args.get("suche", "").strip()

    laufende = []
    alte = []

    if ist_firma:
        for projekt in project_logic.eigene_projekte(user_id, suche):
            if projekt["status"] == "closed":
                alte.append(projekt)
            else:
                laufende.append(projekt)

    return render_template(
        "projects.html",
        ist_firma=ist_firma,
        suche=suche,
        laufende=laufende,
        alte=alte,
    )


@app.route("/create_new_project", methods=["GET", "POST"])
@login_required
@profile_required
def project_new():
    user_id = session["user_id"]

    if not project_logic.ist_unternehmen(user_id):
        return redirect(url_for("projects"))

    fehler = []

    if request.method == "POST":
        skills = request.form.getlist("skills")
        projekt_id, fehler = project_logic.projekt_anlegen(
            user_id, request.form, skills
        )

        if projekt_id:
            return redirect(url_for("projects"))

    skill_gruppen = project_logic.skills_nach_gruppe()

    return render_template(
        "create_new_project.html",
        fehler=fehler,
        skill_gruppen=skill_gruppen,
    )

@app.route("/chat")
@login_required
@profile_required
def chat():
    return render_template("chat.html")

@app.route("/settings", methods=["GET", "POST"])
@login_required
@profile_required
def settings():
    if request.method == "POST":
        theme = request.form.get("theme")

        if theme in {"light", "dark"}:
            session["theme"] = theme

        return redirect(url_for("settings"), code=303)

    return render_template("settings.html")

@app.route("/profile")
@login_required
@profile_required
def profile():
    return render_template("profile.html")




if __name__ == "__main__":
    app.run(debug=True)