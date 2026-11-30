import os
from flask import Flask, render_template, redirect, url_for, session, request
import db
from fuzzy_search import fuzzy_search
<<<<<<< HEAD
import project_logic
=======
from werkzeug.security import check_password_hash, generate_password_hash
from dotenv import load_dotenv
from functools import wraps
>>>>>>> origin/feature/registration

#import der Api Blueprints aus den jeweiligen Dateien
from api.projects import projects_api  
from api.chat import chats_api
from api.profile import profile_api
#from api.session import session_token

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

#einbindung der Routen aus dem blueprint für Projekte
app.register_blueprint(projects_api, url_prefix='/api')
app.register_blueprint(chats_api, url_prefix='/api')
app.register_blueprint(profile_api, url_prefix='/api')
#app.register_blueprint(session_token, url_prefix='/api')

# legt Pfad und Dateinamen der SQLite-Datenbank im instance-Ordner fest
app.config.from_mapping(
    DATABASE = os.path.join(app.instance_path, 'skillbridge.sqlite')
)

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
        
        user_id = session.get("user_id")
        db_con = db.get_db_con()
        user = db_con.execute("SELECT id FROM user WHERE id = ?", (user_id,)).fetchone()
        if user is None:
            session.clear()
            return redirect(url_for("login"))
        
        return view(**kwargs)
    return wrapped_view

def profile_required(view):
    @wraps(view)
    def wrapped_view(**kwargs):
        user_id = session.get("user_id")
        db_con = db.get_db_con()
        role = db_con.execute("SELECT role FROM user WHERE id = ?", (user_id,)).fetchone()["role"]
        if not is_profile_complete(user_id, role):
            return redirect(url_for("set_profile"))
        return view(**kwargs)
    return wrapped_view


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

            return redirect(url_for("set_profile"))

    return render_template("register.html", error=error)


@app.route("/set_profile", methods=["GET", "POST"])
@login_required
def set_profile():
    user_id = session.get("user_id")
    db_con = db.get_db_con()
    role  = db_con.execute("SELECT role FROM user WHERE id = ?", (user_id,)).fetchone()["role"]
    if is_profile_complete(user_id, role):
        return redirect(url_for("dashboard"))
    # Städte laden (aus /search übernommen)
    rows = db_con.execute("SELECT DISTINCT stadt FROM location ORDER BY stadt").fetchall()
    cities = [row["stadt"] for row in rows]

    error = None
    
    if request.method == "POST":

        # Validierung der Formulardaten
        city = request.form.get("city", "").strip()
        
        if not city:
            error = "Bitte gib eine Stadt ein."
        elif city not in cities:
            error = "Die eingegebene Stadt ist nicht in der Liste enthalten. Bitte wähle eine Stadt aus der Liste aus."

        elif role == "freelancer":
            display_name = request.form.get("display_name", "").strip()
            job_title = request.form.get("job_title", "").strip()

            if not display_name:
                error = "Bitte gib einen Anzeigenamen ein."
            elif not job_title:
                error = "Bitte gib eine Berufsbezeichnung ein."

        elif role == "company":
            company_name = request.form.get("company_name", "").strip()
            industry = request.form.get("industry", "")
            
            if not company_name:
                error = "Bitte gib einen Unternehmensnamen ein."
            elif not industry:
                error = "Bitte wähle eine Branche aus."
            elif industry not in INDUSTRIES:
                error = "Die ausgewählte Branche ist nicht gültig. Bitte wähle eine Branche aus der Liste aus."

        # wenn validiert, in DB speichern
        if error is None:
            if role == "freelancer":
                db_con.execute(
                    "INSERT INTO freelancer (display_name, job_title, city, id) VALUES (?, ?, ?, ?)",
                    (display_name, job_title, city, user_id)
                )
            elif role == "company":
                db_con.execute(
                    "INSERT INTO company (company_name, industry, city, id) VALUES (?, ?, ?, ?)",
                    (company_name, industry, city, user_id)
                )
            db_con.commit()
            return redirect(url_for("dashboard"))

    return render_template("set_profile.html", role=role, cities=cities, industries=INDUSTRIES, error=error)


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
    return render_template("dashboard.html")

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
    if request.args.get("action") == "filter":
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