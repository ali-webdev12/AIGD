
import sqlite3

DB_NAME = "chats.db"
conn = sqlite3.connect(DB_NAME)

cursor = conn.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute('''
    CREATE TABLE IF NOT EXISTS conversations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_con INTEGER NOT NULL,
        role TEXT NOT NULL,
        content TEXT NOT NULL,
        FOREIGN KEY (id_con) REFERENCES conversations(id) ON DELETE CASCADE
    )
''')

conn.commit()
conn.close()




def get_messages(id_con : int) -> list:
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute('''
        SELECT role, content FROM messages
        WHERE id_con = ?
        ORDER BY id ASC
    ''', (id_con, ))

    data = cursor.fetchall()

    messages = []
    for message_dict in data:
        messages.append(dict(message_dict))

    conn.close()
    return messages

def delete_conversation(id_con : int):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    cursor.execute('''DELETE FROM conversations
    WHERE id = ? ''', (id_con,))
    conn.commit()
    conn.close()

def create_conversation(title_con) -> int:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute('''
    INSERT INTO conversations (title) VALUES (?)
    ''', (title_con,))

    last_id = cursor.lastrowid

    conn.commit()
    conn.close()
    return last_id

def get_conversations() -> list:
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, title
        FROM conversations
    ''')

    data : list = [dict(con) for con in cursor.fetchall()]
    conn.close()
    return data

def add_message(new_message : tuple):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.executemany('''
    INSERT INTO messages (id_con, role, content) VALUES (?, ?, ?)''', new_message)
    conn.commit()
    conn.close()