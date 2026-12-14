import os
import sqlite3
from functools import wraps

from dotenv import load_dotenv
import chat_logic
from external_api import create_api_key, external_api 
from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

import db
import profile_logic
import project_logic
import application_logic
from fuzzy_search import fuzzy_search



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

#API Blueprint registrieren
app.register_blueprint(external_api)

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
        if not profile_logic.is_profile_complete(user_id, role):
            return redirect(url_for("set_profile"))
        return view(**kwargs)
    return wrapped_view

@app.errorhandler(413)
def request_too_large(error):
    return render_template(
        "error.html",
        error_code=413,
        error_title="Datei zu groß",
        error_message="Die übermittelten Daten sind zu groß. Bitte verwende eine kleinere Datei."
    ), 413

@app.errorhandler(404)
def page_not_found(error):
    return render_template(
        "error.html",
        error_code=404,
        error_title="Seite nicht gefunden",
        error_message="Die angeforderte Seite existiert nicht oder ist nicht mehr verfügbar."
    ), 404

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

            flash("Dein Account wurde erfolgreich erstellt!", "success")
            return redirect(url_for("set_profile"))

    return render_template("register.html", error=error)


@app.route("/profile/set", methods=["GET", "POST"])
@login_required
def set_profile():
    user_id = session["user_id"]
    role = session["role"]
    
    if profile_logic.is_profile_complete(user_id, role):
        return redirect(url_for("dashboard"))
    
    # Städte und Skills laden
    cities = profile_logic.get_cities()
    skills = profile_logic.get_skills()
    grouped_skills = profile_logic.group_skills(skills)

    error = None
    
    if request.method == "POST":

        # holen
        city, description, profile_image = profile_logic.get_common_fields(request.form, request.files)
        # prüfen
        error = profile_logic.validate_common_fields(city, description, cities)

        if error is None and role == "freelancer":
           
            # holen
            display_name, job_title, availability, weekly_capacity, hourly_rate, selected_skills = profile_logic.get_freelancer_fields(request.form)
            # prüfen
            error, weekly_capacity, hourly_rate_cents, selected_skills = profile_logic.validate_freelancer_fields(display_name, job_title, availability, weekly_capacity, hourly_rate, selected_skills, skills)

        elif error is None and role == "company":
            
            # holen
            company_name, industry, website = profile_logic.get_company_fields(request.form)
            # prüfen
            error = profile_logic.validate_company_fields(company_name, industry, website, INDUSTRIES)

        # Bild validieren
        validated_image = None

        if error is None:
            error, validated_image = profile_logic.validate_profile_image(profile_image)

        # Bild speichern
        image_path = None
        file_path = None

        if error is None:
            error, image_path, file_path = profile_logic.save_profile_image(validated_image, app.config["UPLOAD_FOLDER"])
            
        # wenn validiert, in DB speichern
        if error is None:
            try:
                if role == "freelancer":
                    profile_logic.insert_freelancer(user_id, display_name, job_title, city, description, availability, weekly_capacity, hourly_rate_cents, image_path, selected_skills)

                elif role == "company":
                    profile_logic.insert_company(user_id, company_name, industry, city, description, website, image_path)

            except sqlite3.Error:
                error = "Das Profil konnte nicht gespeichert werden."
                profile_logic.delete_profile_image(file_path)

            else:
                flash("Dein Profil wurde erfolgreich eingerichtet!", "success")
                return redirect(url_for("dashboard"))
            
    return render_template("set_profile.html", role=role, cities=cities, grouped_skills=grouped_skills, industries=INDUSTRIES, error=error, profile_data=None, selected_skill_ids=[], freelancer_skills=[])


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

        if profile_logic.is_profile_complete(user["id"], user["role"]):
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
        dashboard_projects = project_logic.get_company_projects(
            user_id, search_term="", status="open"
        )
    else:
        dashboard_projects = project_logic.get_applied_projects(
            user_id, limit=3
        )
    dashboard_chats = chat_logic.get_conversations(user_id, session["role"], limit=3)
    return render_template(
        "dashboard.html",
        is_company=is_company,
        dashboard_projects=dashboard_projects,
        dashboard_chats=dashboard_chats,
    )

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
        rows = con.execute("SELECT DISTINCT city FROM location").fetchall()
        cities = [row["city"] for row in rows]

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
    projects = None
    freelancer_results = None

    if not request.args or request.args.get("action") == "filter":
        if project_logic.is_company(session["user_id"]):
            freelancer_results = project_logic.filter_freelancers(
                city=city_input,
                skill_ids=selected_skill_ids,
            )
        else:
            projects = project_logic.filter_projects(
                city=city_input,
                skill_ids=selected_skill_ids,
            )

    return render_template(
        "search.html",
        city_input=city_input,
        city_results=city_results,
        skill_input=skill_input,
        skill_results=skill_results,
        selected_skills=selected_skills,
        projects=projects,
        freelancer_results=freelancer_results,  
    )

@app.route("/projects")
@login_required
@profile_required
def projects():
    user_id = session["user_id"]
    is_company = project_logic.is_company(user_id)
    search_term = request.args.get("search_term", "").strip()

    ongoing_projects = []
    closed_projects = []
    current_projects = []
    applications = []
    completed_projects = []


    if is_company:
        for project in project_logic.get_company_projects(user_id, search_term):
            if project["status"] == "closed":
                closed_projects.append(project)
            else:
                ongoing_projects.append(project)
    else:
        for project in project_logic.get_freelancer_projects(user_id, search_term):
            if project["application_status"] == "accepted" and project["project_status"] == "closed":
                completed_projects.append(project)
            elif project["application_status"] == "accepted":
                current_projects.append(project)
            else:
                applications.append(project)

    return render_template(
        "projects.html",
        is_company=is_company,
        search_term=search_term,
        ongoing_projects=ongoing_projects,
        closed_projects=closed_projects,
        current_projects=current_projects,
        applications=applications,
        completed_projects=completed_projects,
    )


@app.route("/create_new_project", methods=["GET", "POST"])
@login_required
@profile_required
def project_new():
    user_id = session["user_id"]

    if not project_logic.is_company(user_id):
        return redirect(url_for("projects"))

    errors = []

    if request.method == "POST":
        skills = request.form.getlist("skills")
        project_id, errors = project_logic.create_project(
            user_id, request.form, skills
        )

        if project_id:
            return redirect(url_for("projects"))

    skill_groups = project_logic.get_skills_by_group()

    return render_template(
        "create_new_project.html",
        errors=errors,
        skill_groups=skill_groups,
    )


@app.route("/project_detail/<int:project_id>", methods=["GET", "POST"])
@login_required
@profile_required
def project_detail(project_id):
    user_id = session["user_id"]
    role = session["role"]
    is_freelancer = role == "freelancer"

    if request.method == "POST" and not is_freelancer:
        abort(403)

    project = project_logic.get_project_after_id(project_id)
    if project is None:
        abort(404)

    already_applied = is_freelancer and application_logic.has_application(
        user_id, project_id
    )

    cover_letter = ""
    error = None

    if request.method == "POST":
        if already_applied:
            return redirect(url_for("project_detail", project_id=project_id), code=303)

        if project["status"] != "open":
            abort(409, description="Dieses Projekt nimmt aktuell keine Bewerbungen an.")

        cover_letter = request.form.get("cover_letter", "").strip()

        if not cover_letter:
            error = "Schreib einen kurzen Bewerbungstext."
        elif len(cover_letter) > 1000:
            error = "Das Anschreiben darf höchstens 1.000 Zeichen lang sein."
        else:
            application_logic.save_application(user_id, project_id, cover_letter)
            return redirect(url_for("project_detail", project_id=project_id), code=303)

    # Nur das Unternehmen, dem das Projekt gehört, sieht die Bewerbungen
    is_project_owner = role == "company" and project["company_id"] == user_id

    applications = []

    if is_project_owner:
        applications = application_logic.get_project_applications(project_id)

    return render_template(
        "project_details.html",
        project=project,
        is_freelancer=is_freelancer,
        already_applied=already_applied,
        cover_letter=cover_letter,
        error=error,
        is_project_owner=is_project_owner,
        applications=applications,
    )

@app.route("/project_detail/<int:project_id>/application/<int:application_id>",methods=["POST"],)
@login_required
@profile_required
def decide_application(project_id, application_id):
    # Nur Unternehmen dürfen über Bewerbungen entscheiden
    if session["role"] != "company":
        abort(403)

  
    decision = request.form.get("decision", "")
    if decision not in ("accepted", "rejected"):
        abort(400)

    changed = application_logic.update_application_status(
        application_id, project_id, session["user_id"], decision
    )
    if not changed:
        abort(404)

    if decision == "accepted":
        flash("Die Bewerbung wurde angenommen.", "success")
    else:
        flash("Die Bewerbung wurde abgelehnt.", "info")

    return redirect(url_for("project_detail", project_id=project_id), code=303)


@app.route("/settings", methods=["GET", "POST"])
@login_required
@profile_required
def settings():
    api_key = None
    user_id = session.get("user_id")
    is_company = session["role"] == "company"
    if request.method == "POST" and request.form.get("action") == "generate_api_key":
        if is_company:
            api_key = create_api_key(user_id)
            flash("Ein neuer API Key wurde erfolgreich generiert.", "success")
    elif request.method == "POST":
        theme = request.form.get("theme")

        if theme in {"light", "dark"}:
            session["theme"] = theme

        return redirect(url_for("settings"), code=303)

    return render_template(
        "settings.html",
        data_protection_url=url_for("data_protection"),
        legal_notice_url=url_for("legal_notice"),
        api_key=api_key,
        is_company=is_company,
    )
@app.route("/chat")
@app.route("/chat/<int:conversation_id>", methods=["GET", "POST"])
@login_required
@profile_required
def chat(conversation_id=None):
    user_id = session["user_id"]
    role = session["role"]
    conversations = chat_logic.get_conversations(user_id, role)

    if conversation_id is None:
        active_conversation = (
            chat_logic.get_conversation_by_id(conversations[0]["id"], user_id)
            if conversations
            else None
        )
    else:
        active_conversation = chat_logic.get_conversation_by_id(
            conversation_id, user_id
        )
        if active_conversation is None:
            abort(404)

    error = None
    message_text = ""

    if request.method == "POST":

        if (
            active_conversation["company_id"] is None
            or active_conversation["freelancer_id"] is None
        ):
            error = "Der Gesprächspartner existiert nicht mehr."
        else:
            message_text = request.form.get("body", "").strip()
            if not message_text:
                error = "Bitte gib eine Nachricht ein."
            elif len(message_text) > 2000:
                error = "Die Nachricht darf höchstens 2000 Zeichen lang sein."
            else:
                chat_logic.post_message(
                    active_conversation["id"], user_id, message_text
                )
                return redirect(
                    url_for("chat", conversation_id=active_conversation["id"]),
                    code=303,
                )

    messages = (
        chat_logic.get_messages(active_conversation["id"])
        if active_conversation
        else []
    )

    return render_template(
        "chat.html",
        conversations=conversations,
        active_conversation=active_conversation,
        messages=messages,
        error=error,
        message_text=message_text,
    )

@app.route("/data_protection")
def data_protection():
    return render_template("data_protection.html")


@app.route("/legal_notice")
def legal_notice():
    return render_template("legal_notice.html")

@app.route("/profile")
@app.route("/profile/<int:user_id>")
@login_required
@profile_required
def profile(user_id=None):
    
    if user_id is None:
        user_id = session["user_id"]

    is_own_profile = user_id == session["user_id"]
    
    role = profile_logic.get_user_role(user_id)

    if role is None:
        abort(404)

    profile_data = profile_logic.get_profile(user_id, role)

    if profile_data is None:
        abort(404)

    skills = []
    if role == "freelancer":
        skills = profile_logic.get_freelancer_skills(user_id)

    return render_template("profile.html", profile_data=profile_data, role=role,skills=skills,is_own_profile=is_own_profile)

@app.route("/profile/edit", methods=["GET", "POST"])
@login_required
@profile_required
def edit_profile():
    user_id = session["user_id"]
    role = session["role"]

    profile_data = profile_logic.get_profile(user_id, role)

    if profile_data is None:
        abort(404)

    cities = profile_logic.get_cities()
    skills = profile_logic.get_skills()
    grouped_skills = profile_logic.group_skills(skills)

    freelancer_skills = []
    selected_skill_ids = []

    if role == "freelancer":
        freelancer_skills = profile_logic.get_freelancer_skills(user_id)

        for skill in freelancer_skills:
            selected_skill_ids.append(skill["id"])

    error = None

    if request.method == "POST":

        # holen
        city, description, profile_image = profile_logic.get_common_fields(request.form, request.files)
        remove_image = request.form.get("remove_profile_image") == "1"
        # prüfen
        error = profile_logic.validate_common_fields(city, description, cities)

        if error is None and role == "freelancer":

            # holen
            display_name, job_title, availability, weekly_capacity, hourly_rate, selected_skills = profile_logic.get_freelancer_fields(request.form)
            # prüfen
            error, weekly_capacity, hourly_rate_cents, selected_skills = profile_logic.validate_freelancer_fields(display_name, job_title, availability, weekly_capacity, hourly_rate, selected_skills, skills)

        elif error is None and role == "company":

            # holen
            company_name, industry, website = profile_logic.get_company_fields(request.form)
            # prüfen
            error = profile_logic.validate_company_fields(company_name, industry, website, INDUSTRIES)

        # bisheriges Bild übernehmen
        if role == "freelancer":
            old_image_path = profile_data["profile_image"]
        elif role == "company":
            old_image_path = profile_data["logo"]

        image_path = old_image_path
        file_path = None
        validated_image = None

        # gleichzeitiges Entfernen und Ersetzen verhindern
        if error is None and remove_image and profile_image and profile_image.filename:
            error = "Bitte entferne oder ersetze das aktuelle Bild."

        # Bild validieren
        if error is None:
            error, validated_image = profile_logic.validate_profile_image(profile_image)

        # Bildpfad aktualisieren
        if error is None:
            if remove_image:
                image_path = None

            elif validated_image is not None:
                error, image_path, file_path = profile_logic.save_profile_image(validated_image, app.config["UPLOAD_FOLDER"])

        # wenn validiert, Änderung in DB speichern
        if error is None:
            try:
                if role == "freelancer":
                    profile_logic.update_freelancer(user_id, display_name, job_title, city, description, availability, weekly_capacity, hourly_rate_cents, image_path, selected_skills)

                elif role == "company":
                    profile_logic.update_company(user_id, company_name, industry, city, description, website, image_path)
            
            except sqlite3.Error:
                error = "Die Profiländerungen konnten nicht gespeichert werden."
                profile_logic.delete_profile_image(file_path)

            else:
                if old_image_path and old_image_path != image_path:
                    profile_logic.delete_old_profile_image(old_image_path, app.config["UPLOAD_FOLDER"])

                flash("Dein Profil wurde erfolgreich aktualisiert!", "success")
                return redirect(url_for("profile"))

    return render_template("edit_profile.html", profile_data=profile_data, role=role, cities=cities, grouped_skills=grouped_skills, industries=INDUSTRIES, selected_skill_ids=selected_skill_ids, freelancer_skills=freelancer_skills, error=error)


@app.route("/account/delete", methods=["POST"])
@login_required
@profile_required
def delete_account():
    user_id = session["user_id"]
    role = session["role"]

    password = request.form.get("password", "")

    db_con = db.get_db_con()

    user = db_con.execute(
        "SELECT password_hash FROM user WHERE id = ?",
        (user_id,)
    ).fetchone()

    if user is None or not check_password_hash(user["password_hash"], password):
        flash("Das eingegebene Passwort ist falsch.", "danger")
        return redirect(url_for("edit_profile"))

    profile_data = profile_logic.get_profile(user_id, role)
    if role == "freelancer":
        old_image_path = profile_data["profile_image"]
    else:
        old_image_path = profile_data["logo"]

    try:
        profile_logic.delete_account(user_id)

    except sqlite3.Error:
        app.logger.exception("Accountlöschung fehlgeschlagen.")
        flash("Dein Account konnte nicht gelöscht werden.", "danger")
        return redirect(url_for("edit_profile"))

    profile_logic.delete_old_profile_image(
        old_image_path,
        app.config["UPLOAD_FOLDER"]
    )

    session.clear()

    flash("Dein Account wurde erfolgreich gelöscht.", "success")

    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)