from modules.database_module import get_connection


def add_task(task):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
    INSERT INTO tasks
    (title,description,category,task_date,task_time,priority,status,created_at)
    VALUES(?,?,?,?,?,?,?,datetime('now'))
    """,(
        task.title,
        task.description,
        task.category,
        task.task_date,
        task.task_time,
        task.priority,
        task.status
    ))

    conn.commit()
    conn.close()


def get_tasks():

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM tasks")

    tasks=cursor.fetchall()

    conn.close()

    return tasks


def complete_task(task_id):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute(
        "UPDATE tasks SET status=? WHERE task_id=?",
        ("Completed",task_id)
    )

    conn.commit()

    conn.close()

    return cursor.rowcount>0