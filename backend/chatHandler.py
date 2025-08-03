from database.db_config import get_connection

def fetch_chat_history():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT u.name, m.message, m.timestamp
        FROM messages m
        JOIN users u ON m.user_id = u.id
        ORDER BY m.timestamp ASC
    """)
    result = cursor.fetchall()
    conn.close()
    return result

def add_message(user_id, message):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO messages (user_id, message, timestamp) VALUES (%s, %s, NOW())", (user_id, message))
    conn.commit()
    conn.close()
