import sqlite3


DB = "agent.db"



# =====================
# CONNECT
# =====================

def connect():

    return sqlite3.connect(DB)



# =====================
# INIT DATABASE
# =====================

def init_db():

    conn = connect()
    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        role TEXT,
        text TEXT,
        created TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)



    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_memory(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        key TEXT,
        value TEXT

    )
    """)



    conn.commit()
    conn.close()





# =====================
# MESSAGES
# =====================

def save_message(
    user_id,
    role,
    text
):

    conn = connect()
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO messages
        (
        user_id,
        role,
        text
        )

        VALUES (?, ?, ?)
        """,
        (
            user_id,
            role,
            text
        )
    )


    conn.commit()
    conn.close()





def get_history(user_id):

    conn = connect()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT role, text
        FROM messages

        WHERE user_id=?

        ORDER BY id
        LIMIT 20
        """,
        (user_id,)
    )


    rows = cursor.fetchall()


    conn.close()


    history = []


    for role, text in rows:

        history.append(
            {
                "role": role,
                "content": text
            }
        )


    return history





# =====================
# USER MEMORY
# =====================

def save_user_memory(
    user_id,
    key,
    value
):

    conn = connect()
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO user_memory
        (
        user_id,
        key,
        value
        )

        VALUES (?, ?, ?)
        """,
        (
            user_id,
            key,
            value
        )
    )


    conn.commit()
    conn.close()





def get_user_memory(user_id):

    conn = connect()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT key, value
        FROM user_memory

        WHERE user_id=?
        """,
        (user_id,)
    )


    data = cursor.fetchall()


    conn.close()


    return data





# =====================
# CLEAR
# =====================

def clear_memory(user_id):

    conn = connect()
    cursor = conn.cursor()


    cursor.execute(
        """
        DELETE FROM messages
        WHERE user_id=?
        """,
        (user_id,)
    )


    cursor.execute(
        """
        DELETE FROM user_memory
        WHERE user_id=?
        """,
        (user_id,)
    )


    conn.commit()
    conn.close()





# =====================
# ADMIN
# =====================

def get_stats():

    conn = connect()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT COUNT(DISTINCT user_id)
        FROM messages
        """
    )

    users = cursor.fetchone()[0]



    cursor.execute(
        """
        SELECT COUNT(*)
        FROM messages
        """
    )

    messages = cursor.fetchone()[0]


    conn.close()


    return users, messages





def get_users():

    conn = connect()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT DISTINCT user_id
        FROM messages
        """
    )


    rows = cursor.fetchall()


    conn.close()


    return [
        row[0]
        for row in rows
    ]