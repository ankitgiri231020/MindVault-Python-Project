from modules.database_module import get_connection


def add_event(event):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
    INSERT INTO events
    (title,description,event_date,start_time,end_time,location,created_at)
    VALUES(?,?,?,?,?,?,datetime('now'))
    """,(
        event.title,
        event.description,
        event.event_date,
        event.start_time,
        event.end_time,
        event.location
    ))

    conn.commit()
    conn.close()


def get_events():

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM events")

    events=cursor.fetchall()

    conn.close()

    return events