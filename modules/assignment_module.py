from modules.database_module import get_connection


def add_assignment(assignment):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
    INSERT INTO assignments
    (subject,title,description,due_date,total_questions,
    completed_questions,status,created_at)
    VALUES(?,?,?,?,?,?,?,datetime('now'))
    """,(
        assignment.subject,
        assignment.title,
        assignment.description,
        assignment.due_date,
        assignment.total_questions,
        assignment.completed_questions,
        assignment.status
    ))

    conn.commit()
    conn.close()


def get_assignments():

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM assignments")

    assignments=cursor.fetchall()

    conn.close()

    return assignments


def update_assignment_progress(assignment_id,completed_questions):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
    SELECT total_questions
    FROM assignments
    WHERE assignment_id=?
    """,(assignment_id,))

    result=cursor.fetchone()

    if not result:

        conn.close()
        return False

    total_questions=result[0]

    if completed_questions==0:

        status="Pending"

    elif completed_questions<total_questions:

        status="In Progress"

    else:

        status="Completed"

    cursor.execute("""
    UPDATE assignments
    SET completed_questions=?,
        status=?
    WHERE assignment_id=?
    """,(
        completed_questions,
        status,
        assignment_id
    ))

    conn.commit()
    conn.close()

    return True