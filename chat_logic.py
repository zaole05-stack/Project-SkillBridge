#hier entseht die chat logik, die für die chat view benötigt wird.

from db import get_db_con


def get_conversations(user_id, role, limit = None):
    db_con = get_db_con()
    if role == "company":
        sql = """
        SELECT conversation.id,
                   project.title AS project_title,
                   COALESCE(freelancer.display_name, 'Gelöschtes Profil') AS partner_name
            FROM conversation
            LEFT JOIN freelancer ON freelancer.id = conversation.freelancer_id
            LEFT JOIN project ON project.id = conversation.project_id
            WHERE conversation.company_id = ?
            ORDER BY conversation.id DESC
        """
    else:
        sql = """
       SELECT conversation.id,
                   project.title AS project_title,
                   COALESCE(company.company_name, 'Gelöschtes Unternehmen') AS partner_name
            FROM conversation
            LEFT JOIN company ON company.id = conversation.company_id
            LEFT JOIN project ON project.id = conversation.project_id
            WHERE conversation.freelancer_id = ?
            ORDER BY conversation.id DESC
        """
    if limit is not None:
        return db_con.execute(sql + " LIMIT ?", (user_id, limit)).fetchall()
    return db_con.execute(sql, (user_id,)).fetchall()

def get_conversation_by_id( conversation_id, user_id):
    return get_db_con().execute(
        """
        SELECT conversation.*,
               project.title AS project_title,
               COALESCE(company.company_name, 'Gelöschtes Unternehmen') AS company_name,
               COALESCE(freelancer.display_name, 'Gelöschtes Profil') AS freelancer_name
        FROM conversation
        LEFT JOIN company ON company.id = conversation.company_id
        LEFT JOIN freelancer ON freelancer.id = conversation.freelancer_id
        LEFT JOIN project ON project.id = conversation.project_id
        WHERE conversation.id = ?
          AND (conversation.company_id = ? OR conversation.freelancer_id = ?)
        """,
        (conversation_id, user_id, user_id)
    ).fetchone()

def get_messages(conversation_id):
    messages = get_db_con().execute(
        """SELECT message.*,
               COALESCE(freelancer.display_name, company.company_name, 'Gelöschtes Profil') AS sender_name
        FROM message
        LEFT JOIN freelancer ON freelancer.id = message.sender_id
        LEFT JOIN company ON company.id = message.sender_id
        WHERE message.conversation_id = ?
        ORDER BY message.id ASC""",
        (conversation_id,)
    ).fetchall()
    return messages

def post_message(conversation_id, sender_id, content):
    body = (content or "").strip()
    if not body:
        return False

    db_con = get_db_con()
    db_con.execute(
        "INSERT INTO message (conversation_id, sender_id, body) VALUES (?, ?, ?)",
        (conversation_id, sender_id, body),
    )
    db_con.commit()
    return True
  