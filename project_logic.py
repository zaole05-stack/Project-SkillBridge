# Hilfsfunktionen für Projekte (wird von api/projects.py genutzt)

from db import get_db_con


def euros_to_cents(amount):
    # Beträge als Cent speichern, um Rundungsfehler bei Floats zu vermeiden
    if amount == "" or amount is None:
        return None
    amount = amount.replace(",", ".")
    return round(float(amount) * 100)


def get_all_projects():
    db_con = get_db_con()
    projects = db_con.execute(
        """SELECT project.*, company.company_name FROM project
           JOIN company ON company.id = project.company_id
           ORDER BY project.created_at DESC"""
    ).fetchall()
    return projects


# Rückgabe: (projekt_id, []) bei Erfolg oder (None, [fehlerliste])
def create_project(company_id, form, skills):
    # Leere Strings zu None wandeln, damit DB-Constraints (z.B. bei Dates) nicht greifen
    title = form.get("title", "").strip()
    description = form.get("description", "").strip()
    start_date = form.get("start_date") or None
    end_date = form.get("end_date") or None
    city = form.get("city") or None
    compensation_type = form.get("compensation_type") or None

    if form.get("full_remote"):
        remote = 1
    else:
        remote = 0

    errors = []

    if title == "":
        errors.append("Bitte einen Titel eingeben.")
    if description == "":
        errors.append("Bitte eine Beschreibung eingeben.")
    if start_date and end_date and end_date < start_date:
        errors.append("Das Enddatum liegt vor dem Startdatum.")

    try:
        budget_min = euros_to_cents(form.get("budget_min"))
        budget_max = euros_to_cents(form.get("budget_max"))
    except ValueError:
        errors.append("Das Budget muss eine Zahl sein.")
        return None, errors

    if budget_min and budget_max and budget_max < budget_min:
        errors.append("Das maximale Budget ist kleiner als das minimale.")

    if errors:
        return None, errors

    db_con = get_db_con()
    company = db_con.execute("SELECT id FROM company WHERE id = ?", (company_id,)).fetchone()
    if company is None:
        return None, ["Nur Unternehmen können Projekte anlegen."]

    # status und created_at laufen über DB-Defaults
    cursor = db_con.execute(
        """INSERT INTO project (company_id, title, description, start_date, end_date, full_remote,
                               city, compensation_type, budget_min_cents, budget_max_cents)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (company_id, title, description, start_date, end_date, remote,
         city, compensation_type, budget_min, budget_max)
    )
    project_id = cursor.lastrowid

    for skill_id in skills:
        db_con.execute(
            "INSERT INTO project_skill (project_id, skill_id, is_required) VALUES (?, ?, 1)",
            (project_id, skill_id)
        )

    db_con.commit()
    return project_id, []


def delete_project(project_id, company_id):
    db_con = get_db_con()

    project = db_con.execute(
        "SELECT id FROM project WHERE id = ? AND company_id = ?",
        (project_id, company_id)
    ).fetchone()
    if project is None:
        return False

    # Bewerbungen manuell löschen (kein ON DELETE CASCADE hinterlegt, project_skill löscht sich automatisch)
    db_con.execute("DELETE FROM application WHERE project_id = ?", (project_id,))
    db_con.execute("DELETE FROM project WHERE id = ?", (project_id,))
    db_con.commit()
    return True


# Verwaltung (eigene Projekte)

def is_company(user_id):
    db_con = get_db_con()
    company = db_con.execute("SELECT id FROM company WHERE id = ?", (user_id,)).fetchone()
    if company is None:
        return False
    return True


def get_company_projects(company_id, search_term, *,status=None, limit=None):
    sql = """SELECT *
             FROM project
             WHERE company_id = ? AND title LIKE ?"""
    parameter = [company_id, "%" + search_term + "%"]

    if status is not None:
        sql += " AND status = ?"
        parameter.append(status)

    sql += " ORDER BY created_at DESC"

    if limit is not None:
        sql += " LIMIT ?"
        parameter.append(limit)
    
    db_con = get_db_con()
    return db_con.execute(sql, parameter).fetchall()

def get_freelancer_projects(freelancer_id, search_term):
    db_con = get_db_con()
    projects = db_con.execute(
        """SELECT project.id, project.title, project.status AS project_status,
                  company.company_name, application.status AS application_status
           FROM application
           JOIN project ON project.id = application.project_id
           JOIN company ON company.id = project.company_id
           WHERE application.freelancer_id = ? AND project.title LIKE ?
           ORDER BY application.created_at DESC""",
        (freelancer_id, "%" + search_term + "%")
    ).fetchall()
    return projects
def get_applied_projects(freelancer_id, *, limit):
    db_con = get_db_con()
    return db_con.execute(
        """SELECT project.title, project.city, project.full_remote,
                  company.company_name
           FROM application
           JOIN project ON project.id = application.project_id
           JOIN company ON company.id = project.company_id
           WHERE application.freelancer_id = ?
             AND application.status IN ('pending', 'accepted')
           ORDER BY application.created_at DESC, application.id DESC
           LIMIT ?""",
        (freelancer_id, limit),
    ).fetchall()

def close_project(project_id, company_id):
    db_con = get_db_con()
    db_con.execute(
        "UPDATE project SET status = 'closed' WHERE id = ? AND company_id = ?",
        (project_id, company_id)
    )
    db_con.commit()


def get_skills_by_group():
    db_con = get_db_con()
    rows = db_con.execute(
        """SELECT skill.id, skill.name, skill_group.name AS group_name FROM skill
           JOIN skill_group ON skill_group.id = skill.group_id
           ORDER BY skill_group.id, skill.name"""
    ).fetchall()

    # Gruppierung für die Checkboxen im Frontend: {gruppenname: [skills]}
    groups = {}
    for row in rows:
        if row["group_name"] not in groups:
            groups[row["group_name"]] = []
        groups[row["group_name"]].append(row)
    return groups


def filter_projects(city="", skill_ids=(), *, limit=None):
    conditions = ["project.status = 'open'"]
    parameters = []

    # Standort filtern, wenn eine Stadt eingegeben wurde.
    if city:
        conditions.append("TRIM(project.city) = ? COLLATE NOCASE")
        parameters.append(city)

    # Für jeden ausgewählten Skill prüfen, ob er dem Projekt zugeordnet ist.
    for skill_id in skill_ids:
        conditions.append(
            """EXISTS (
                SELECT 1
                FROM project_skill
                WHERE project_skill.project_id = project.id
                  AND project_skill.skill_id = ?
            )"""
        )
        parameters.append(skill_id)


    # AND kombiniert die Bedingungen. Das Projekt muss sie alle erfüllen.
    # JOIN ergänzt den Firmennamen. Die neuesten Projekte stehen zuerst.
    sql = f"""SELECT project.*, company.company_name
              FROM project
              JOIN company ON company.id = project.company_id
              WHERE {' AND '.join(conditions)}
              ORDER BY project.created_at DESC"""

    if limit is not None:
        sql += " LIMIT ?"
        parameters.append(limit)

    db_con = get_db_con()
    return db_con.execute(sql, parameters).fetchall()


def filter_freelancers(city="", skill_ids=()):
    conditions = []
    parameters = []
    city = (city or "").strip()

    if city:
        conditions.append("TRIM(f.city) = ? COLLATE NOCASE")
        parameters.append(city)

    for skill_id in skill_ids:
        conditions.append("""
            EXISTS (
                SELECT 1
                FROM freelancer_skill AS fs
                WHERE fs.freelancer_id = f.id
                  AND fs.skill_id = ?
            )
        """)
        parameters.append(skill_id)

    sql = """
        SELECT f.id, f.display_name, f.job_title, f.city
        FROM freelancer AS f
    """

    if conditions:
        sql += " WHERE " + " AND ".join(conditions)

    sql += " ORDER BY f.display_name COLLATE NOCASE, f.id"

    return get_db_con().execute(sql, parameters).fetchall()

def get_project_after_id(project_id):
    db_con = get_db_con ()
    return db_con.execute(
        """SELECT project.*, company.company_name
           FROM project
           JOIN company ON company.id = project.company_id
           WHERE project.id = ? AND project.status = 'open'""",
        (project_id,),
    ).fetchone()