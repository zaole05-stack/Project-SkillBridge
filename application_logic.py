from db import get_db_con

def has_application(freelancer_id, project_id):
    return get_db_con().execute(
        """
        SELECT 1 FROM application
        WHERE freelancer_id = ? AND project_id = ?
        """,
        (freelancer_id, project_id),
    ).fetchone() is not None


def save_application(freelancer_id, project_id, cover_letter):
    db_con = get_db_con()
    cursor = db_con.execute(
        """
        INSERT INTO application (freelancer_id, project_id, cover_letter, cv_file)
        SELECT ?, id, ?, '' FROM project
        WHERE id = ? AND status = 'open'
        ON CONFLICT(freelancer_id, project_id) DO NOTHING
        """,
        (freelancer_id, cover_letter, project_id),
    )
    if cursor.rowcount == 0:
        conversation_cursor = db_con.execute(
            "SELECT company_id FROM project WHERE id = ?",
            (project_id,),
        )
        conversation = conversation_cursor.fetchone()

        conversation_cursor = db_con.execute(
            """
            INSERT INTO conversation (company_id, freelancer_id, project_id)
            VALUES (?, ?, ?)
            """,
            (conversation["company_id"], freelancer_id, project_id),
        )
        db_con.execute(
            """
            INSERT INTO conversation (company_id, freelancer_id, project_id)
            VALUES (?, ?, ?)
            """,
            
            (conversation["company_id"], freelancer_id, project_id),
        )
    db_con.commit()

def bewerbungen_zum_projekt(project_id):
    return get_db_con().execute(
        """
        SELECT application.id,
               application.cover_letter,
               application.status,
               application.created_at,
               freelancer.id AS freelancer_id,
               freelancer.display_name,
               freelancer.job_title
        FROM application
        JOIN freelancer ON freelancer.id = application.freelancer_id
        WHERE application.project_id = ?
        ORDER BY application.created_at DESC, application.id DESC
        """,
        (project_id,),
    ).fetchall()


def bewerbung_status_setzen(application_id, project_id, company_id, neuer_status):
    if neuer_status not in ("accepted", "rejected"):
        return False

    db_con = get_db_con()
    cursor = db_con.execute(
        """
        UPDATE application
        SET status = ?
        WHERE id = ?
          AND project_id = ?
          AND status = 'pending'
          AND project_id IN (SELECT id FROM project WHERE company_id = ?)
        """,
        (neuer_status, application_id, project_id, company_id),
    )
    db_con.commit()
    return cursor.rowcount == 1

 