from modules.database_module import get_connection


def add_memory(memory):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
    INSERT INTO memories
    (title,content,category,created_at)
    VALUES(?,?,?,datetime('now'))
    """,(
        memory.title,
        memory.content,
        memory.category
    ))

    conn.commit()
    conn.close()


def get_memories():

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM memories")

    memories=cursor.fetchall()

    conn.close()

    return memories


def search_memory(keyword):

    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""
    SELECT * FROM memories
    WHERE title LIKE ?
    OR content LIKE ?
    OR category LIKE ?
    """,(
        "%"+keyword+"%",
        "%"+keyword+"%",
        "%"+keyword+"%"
    ))

    memories=cursor.fetchall()

    conn.close()

    return memories