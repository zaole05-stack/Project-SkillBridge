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
    db_con.execute(
        """
        INSERT INTO application (freelancer_id, project_id, cover_letter, cv_file)
        SELECT ?, id, ?, '' FROM project
        WHERE id = ? AND status = 'open'
        ON CONFLICT(freelancer_id, project_id) DO NOTHING
        """,
        (freelancer_id, cover_letter, project_id),
    )
    db_con.commit()
 